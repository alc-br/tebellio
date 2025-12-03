# Casos de Uso - RF050

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF050 - Trilha de Auditoria Completa
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Registrar Evento de Auditoria | Sistema registra acao do usuario |
| UC02 | Registrar Acesso ao Sistema | Sistema registra login/logout |
| UC03 | Registrar Alteracao de Dados | Sistema registra modificacoes em entidades |
| UC04 | Garantir Imutabilidade | Sistema protege logs contra alteracao |
| UC05 | Aplicar Retencao | Sistema gerencia ciclo de vida dos logs |

---

## UC01 - Registrar Evento de Auditoria

### Descricao
Sistema registra automaticamente todas as acoes realizadas pelos usuarios de forma imutavel.

### Atores
- Sistema (automatico)
- Usuario Autenticado (origem da acao)

### Pre-condicoes
- Sistema de auditoria ativo
- Usuario realizando acao no sistema

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario executa acao no sistema | - |
| 2 | - | Intercepta acao antes da execucao |
| 3 | - | Captura contexto: usuario, tenant, IP, timestamp |
| 4 | - | Executa acao solicitada |
| 5 | - | Captura resultado (sucesso/erro) |
| 6 | - | Formata registro de auditoria |
| 7 | - | Calcula hash de integridade |
| 8 | - | Persiste log de forma assincrona |
| 9 | - | Retorna resultado ao usuario |

### Estrutura do Registro de Auditoria

| Campo | Tipo | Descricao |
|-------|------|-----------|
| id | UUID | Identificador unico do log |
| timestamp | TIMESTAMP | Data/hora UTC do evento |
| tenant_id | UUID | Tenant onde ocorreu |
| user_id | UUID | Usuario que executou |
| session_id | UUID | Sessao do usuario |
| action | VARCHAR | Acao executada (CRUD) |
| resource_type | VARCHAR | Tipo do recurso (livro, ato, etc) |
| resource_id | UUID | ID do recurso afetado |
| old_values | JSONB | Valores antes da alteracao |
| new_values | JSONB | Valores apos alteracao |
| ip_address | INET | IP de origem |
| user_agent | TEXT | Browser/cliente |
| request_id | UUID | ID da requisicao |
| duration_ms | INTEGER | Tempo de execucao |
| status | VARCHAR | SUCCESS, ERROR, DENIED |
| error_message | TEXT | Mensagem de erro (se houver) |
| hash | VARCHAR | Hash de integridade |
| previous_hash | VARCHAR | Hash do registro anterior |

### Tipos de Acoes Auditadas

| Categoria | Acoes |
|-----------|-------|
| CRUD | CREATE, READ, UPDATE, DELETE |
| Auth | LOGIN, LOGOUT, TOKEN_REFRESH, PASSWORD_CHANGE |
| Admin | CONFIG_CHANGE, USER_MGMT, PERMISSION_CHANGE |
| Security | ACCESS_DENIED, CROSS_TENANT, SUSPICIOUS |
| System | BACKUP, RESTORE, MIGRATION |

### Fluxos Alternativos

**FA01 - Acao em Lote**
- **Condicao:** Usuario executa operacao em multiplos registros
- **Acao:** Sistema cria um log pai e logs filhos para cada registro

**FA02 - Evento de Sistema**
- **Condicao:** Acao automatica (job, trigger)
- **Acao:** user_id = SYSTEM, sessao = NULL

### Excecoes

**EX01 - Falha na Persistencia**
- **Condicao:** Erro ao salvar log
- **Acao:** Sistema enfileira para retry, nao bloqueia acao principal

**EX02 - Dados Sensiveis**
- **Condicao:** Log conteria dados sensiveis (senha, etc)
- **Acao:** Sistema mascara campos sensiveis antes de persistir

### Pos-condicoes
- Evento registrado de forma imutavel
- Hash de integridade calculado
- Log disponivel para consulta

### Regras de Negocio Aplicaveis
- RN-050.1: Toda acao deve ser registrada
- RN-050.2: Logs sao imutaveis

---

## UC02 - Registrar Acesso ao Sistema

### Descricao
Sistema registra todos os eventos de autenticacao: login, logout, falhas, tokens.

### Atores
- Sistema de Autenticacao
- Usuario (tentando autenticar)

### Pre-condicoes
- Sistema de autenticacao ativo

### Fluxo Principal - Login

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario tenta login | - |
| 2 | - | Captura IP, user_agent, timestamp |
| 3 | - | Valida credenciais |
| 4 | - | Registra evento LOGIN |
| 5 | - | Inclui: tenant, metodo auth, dispositivo |
| 6 | - | Se sucesso: gera sessao |
| 7 | - | Persiste log |

### Fluxo Principal - Logout

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario faz logout | - |
| 2 | - | Captura sessao atual |
| 3 | - | Registra evento LOGOUT |
| 4 | - | Calcula duracao da sessao |
| 5 | - | Invalida tokens |
| 6 | - | Persiste log |

### Eventos de Acesso Registrados

| Evento | Descricao | Dados Adicionais |
|--------|-----------|------------------|
| LOGIN_SUCCESS | Login bem sucedido | tenant, metodo, dispositivo |
| LOGIN_FAILED | Falha no login | motivo (senha, usuario, etc) |
| LOGOUT | Logout explicito | duracao_sessao |
| SESSION_EXPIRED | Sessao expirou | tempo_inativo |
| TOKEN_REFRESH | Token renovado | - |
| PASSWORD_RESET | Senha resetada | - |
| MFA_CHALLENGE | Desafio MFA enviado | tipo_mfa |
| MFA_SUCCESS | MFA validado | - |
| MFA_FAILED | MFA falhou | tentativas |

### Deteccao de Padroes

| Padrao | Trigger | Acao |
|--------|---------|------|
| Forca Bruta | 5+ falhas em 5 min | Alerta + bloqueio temporario |
| Localizacao Anomala | Login de IP incomum | Alerta ao admin |
| Dispositivo Novo | Primeiro acesso do dispositivo | Notifica usuario |
| Horario Incomum | Login fora do horario padrao | Log com flag |

### Fluxos Alternativos

**FA01 - Login via API**
- **Condicao:** Autenticacao via API token
- **Acao:** Registra como API_AUTH com identificacao do sistema

**FA02 - Sessao Forçada**
- **Condicao:** Admin invalida sessao de outro usuario
- **Acao:** Registra FORCED_LOGOUT com referencia ao admin

### Excecoes

**EX01 - Usuario Inexistente**
- **Condicao:** Tentativa com email nao cadastrado
- **Acao:** Registra LOGIN_FAILED sem revelar que usuario nao existe

### Pos-condicoes
- Evento de acesso registrado
- Metricas de acesso atualizadas

### Regras de Negocio Aplicaveis
- RN-050.1: Todos os acessos registrados
- RN-050.3: Logs de acesso retidos por 5 anos

---

## UC03 - Registrar Alteracao de Dados

### Descricao
Sistema registra todas as alteracoes em entidades do sistema, mantendo historico completo.

### Atores
- Sistema (automatico)
- Usuario (origem da alteracao)

### Pre-condicoes
- Entidade com auditoria habilitada
- Usuario com permissao para alterar

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario altera dados de entidade | - |
| 2 | - | Captura estado atual (before) |
| 3 | - | Aplica alteracoes |
| 4 | - | Captura novo estado (after) |
| 5 | - | Calcula diff entre estados |
| 6 | - | Identifica campos alterados |
| 7 | - | Registra log com old_values e new_values |
| 8 | - | Persiste alteracao e log em transacao |

### Estrutura do Diff

```json
{
  "action": "UPDATE",
  "resource_type": "livro",
  "resource_id": "uuid-do-livro",
  "changes": [
    {
      "field": "nome",
      "old_value": "Livro de Notas 1",
      "new_value": "Livro de Notas 001"
    },
    {
      "field": "status",
      "old_value": "ABERTO",
      "new_value": "ENCERRADO"
    }
  ]
}
```

### Entidades Auditadas

| Entidade | Nivel | Campos Excluidos |
|----------|-------|------------------|
| Tenant | COMPLETO | - |
| User | COMPLETO | password_hash |
| Livro | COMPLETO | - |
| Ato | COMPLETO | - |
| Documento | COMPLETO | content_binary |
| Configuracao | COMPLETO | - |
| Perfil | COMPLETO | - |

### Tipos de Alteracao

| Tipo | Descricao | Dados Capturados |
|------|-----------|------------------|
| CREATE | Novo registro | new_values completo |
| UPDATE | Alteracao | old_values + new_values |
| DELETE | Exclusao | old_values completo |
| RESTORE | Restauracao | new_values + motivo |

### Fluxos Alternativos

**FA01 - Soft Delete**
- **Condicao:** Exclusao logica (ativo=false)
- **Acao:** Registra como UPDATE com campo status

**FA02 - Alteracao em Lote**
- **Condicao:** UPDATE afeta multiplos registros
- **Acao:** Log individual para cada registro afetado

**FA03 - Dados Sensiveis**
- **Condicao:** Campo marcado como sensivel
- **Acao:** Mascara valor (ex: "***alterado***")

### Excecoes

**EX01 - Sem Alteracoes**
- **Condicao:** UPDATE sem mudanca efetiva
- **Acao:** Nao gera log de auditoria

### Pos-condicoes
- Historico completo da entidade disponivel
- Diff detalhado registrado

### Regras de Negocio Aplicaveis
- RN-050.1: Todas as alteracoes registradas
- RN-050.4: Historico preservado por 5 anos

---

## UC04 - Garantir Imutabilidade

### Descricao
Sistema implementa mecanismos para garantir que logs nao possam ser alterados ou excluidos.

### Atores
- Sistema (automatico)
- DBA (tentativa de alteracao)

### Pre-condicoes
- Sistema de auditoria configurado

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Novo log e criado |
| 2 | - | Calcula hash SHA-256 do conteudo |
| 3 | - | Inclui hash do registro anterior (chain) |
| 4 | - | Assina registro com chave do sistema |
| 5 | - | Persiste em tabela com triggers de protecao |
| 6 | - | Replica para storage secundario |

### Mecanismos de Protecao

| Mecanismo | Descricao |
|-----------|-----------|
| Hash Chain | Cada log referencia hash do anterior |
| Assinatura Digital | Registro assinado com chave privada |
| Trigger UPDATE | Bloqueia UPDATE na tabela de logs |
| Trigger DELETE | Bloqueia DELETE na tabela de logs |
| Append-Only | Tabela configurada como append-only |
| Replicacao | Copia para storage imutavel (S3 Glacier) |

### Estrutura de Hash Chain

```
Log N-1:
  hash = SHA256(conteudo_N-1)

Log N:
  previous_hash = hash_N-1
  hash = SHA256(conteudo_N + previous_hash)

Log N+1:
  previous_hash = hash_N
  hash = SHA256(conteudo_N+1 + previous_hash)
```

### Verificacao de Integridade

| Verificacao | Frequencia | Acao em Falha |
|-------------|------------|---------------|
| Hash Individual | A cada leitura | Alerta CRITICO |
| Hash Chain | Diaria (job) | Alerta + investigacao |
| Assinatura | Mensal | Alerta + auditoria externa |
| Contagem | Diaria | Alerta se divergencia |

### Fluxos Alternativos

**FA01 - Verificacao sob Demanda**
- **Condicao:** Admin solicita verificacao
- **Acao:** Sistema executa verificacao completa e gera relatorio

### Excecoes

**EX01 - Tentativa de Alteracao**
- **Condicao:** Tentativa de UPDATE/DELETE
- **Acao:** Trigger bloqueia, registra tentativa em log separado

**EX02 - Corrupcao Detectada**
- **Condicao:** Hash nao confere
- **Acao:** Alerta CRITICO, sistema notifica responsaveis

### Pos-condicoes
- Logs imutaveis e verificaveis
- Chain de integridade mantido

### Regras de Negocio Aplicaveis
- RN-050.2: Logs devem ser imutaveis

---

## UC05 - Aplicar Retencao

### Descricao
Sistema gerencia o ciclo de vida dos logs de auditoria, garantindo retencao minima de 5 anos.

### Atores
- Sistema (job agendado)
- Administrador (configuracao)

### Pre-condicoes
- Politica de retencao configurada
- Job de retencao ativo

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Job de retencao inicia (diario, 03:00) |
| 2 | - | Identifica logs alem do periodo de retencao |
| 3 | - | Verifica se log pode ser arquivado |
| 4 | - | Move para cold storage (compactado) |
| 5 | - | Mantem referencia no indice |
| 6 | - | Gera relatorio de arquivamento |

### Politica de Retencao Padrao

| Tipo de Log | Hot Storage | Cold Storage | Total |
|-------------|-------------|--------------|-------|
| Acesso | 1 ano | 4 anos | 5 anos |
| CRUD | 2 anos | 3 anos | 5 anos |
| Seguranca | 2 anos | 5 anos | 7 anos |
| Financeiro | 2 anos | 8 anos | 10 anos |
| Legal | Permanente | - | Permanente |

### Ciclo de Vida

```
[CRIACAO] -> [HOT STORAGE] -> [WARM STORAGE] -> [COLD STORAGE] -> [ARQUIVO MORTO]
    |            |                 |                  |                |
    v            v                 v                  v                v
  Imediato    1-2 anos          2-3 anos           3-5 anos         5+ anos
              (SSD)             (HDD)              (S3 IA)         (Glacier)
```

### Configuracao de Retencao

| Campo | Tipo | Descricao |
|-------|------|-----------|
| log_type | VARCHAR | Tipo do log |
| hot_days | INTEGER | Dias em hot storage |
| warm_days | INTEGER | Dias em warm storage |
| cold_days | INTEGER | Dias em cold storage |
| archive_days | INTEGER | Dias em arquivo (0=permanente) |
| compress | BOOLEAN | Compactar ao mover |
| encrypt | BOOLEAN | Criptografar em repouso |

### Fluxos Alternativos

**FA01 - Retencao Legal**
- **Condicao:** Log marcado com flag legal_hold
- **Acao:** Sistema ignora politica de retencao, mantem indefinidamente

**FA02 - Restauracao de Cold Storage**
- **Condicao:** Usuario solicita log arquivado
- **Acao:** Sistema restaura de cold storage (pode levar horas)

### Excecoes

**EX01 - Falha no Arquivamento**
- **Condicao:** Erro ao mover para cold storage
- **Acao:** Log permanece em hot, alerta gerado

**EX02 - Storage Cheio**
- **Condicao:** Cold storage sem espaco
- **Acao:** Alerta critico, arquivamento pausado

### Pos-condicoes
- Logs arquivados conforme politica
- Espaco em hot storage liberado
- Relatorio de retencao gerado

### Regras de Negocio Aplicaveis
- RN-050.3: Retencao minima de 5 anos
- RN-050.4: Logs financeiros retidos por 10 anos

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-050.1, RN-050.2 | - | CN01-CN15 |
| UC02 | RN-050.1, RN-050.3 | - | CN16-CN30 |
| UC03 | RN-050.1, RN-050.4 | - | CN31-CN45 |
| UC04 | RN-050.2 | UC01 | CN46-CN55 |
| UC05 | RN-050.3, RN-050.4 | UC01 | CN56-CN65 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
