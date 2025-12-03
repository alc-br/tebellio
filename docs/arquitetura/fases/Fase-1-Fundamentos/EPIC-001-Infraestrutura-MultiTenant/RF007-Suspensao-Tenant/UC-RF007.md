# Casos de Uso - RF007

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF007 - Suspensao de Tenant
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Suspender Tenant | Super Admin suspende cartorio por inadimplencia ou violacao |
| UC02 | Reativar Tenant | Super Admin reativa cartorio suspenso |
| UC03 | Bloquear Acesso Usuario | Sistema bloqueia login de usuario de tenant suspenso |
| UC04 | Permitir API Leitura | Sistema permite consultas GET durante suspensao |
| UC05 | Bloquear Operacoes Escrita | Sistema bloqueia POST/PUT/DELETE durante suspensao |
| UC06 | Arquivar Tenant | Job automatico arquiva tenants suspensos ha mais de 90 dias |

---

## UC01 - Suspender Tenant

### Descricao
Super Admin suspende um cartorio por motivos administrativos como inadimplencia ou violacao de termos de uso.

### Atores
- Super Admin

### Pre-condicoes
- Usuario logado como Super Admin
- Tenant existe no sistema
- Tenant com status ACTIVE ou PENDING
- Permissao de suspensao de tenants

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa visualizacao do tenant | - |
| 2 | Clica em "Suspender Tenant" | - |
| 3 | - | Exibe dialogo de confirmacao |
| 4 | Seleciona motivo da suspensao | - |
| 5 | Adiciona observacoes (opcional) | - |
| 6 | Confirma suspensao | - |
| 7 | - | Valida motivo obrigatorio |
| 8 | - | Altera status para SUSPENDED |
| 9 | - | Registra data/hora da suspensao |
| 10 | - | Invalida todas as sessoes ativas |
| 11 | - | Envia email de notificacao |
| 12 | - | Registra log de auditoria |
| 13 | - | Exibe mensagem de sucesso |

### Campos do Dialogo

| Campo | Tipo | Obrigatorio | Opcoes/Validacao |
|-------|------|-------------|------------------|
| Motivo | Select | Sim | Inadimplencia, Violacao de Termos, Solicitacao do Cliente, Investigacao de Seguranca, Manutencao, Outro |
| Observacoes | Textarea | Nao | Max 500 caracteres |
| Confirmar | Checkbox | Sim | "Confirmo que desejo suspender este cartorio" |

### Motivos de Suspensao

| Motivo | Descricao |
|--------|-----------|
| Inadimplencia | Pagamento em atraso |
| Violacao de Termos | Uso indevido da plataforma |
| Solicitacao do Cliente | Pedido do proprio cartorio |
| Investigacao de Seguranca | Suspeita de acesso indevido |
| Manutencao | Intervencao tecnica programada |
| Outro | Motivo nao listado (requer observacao) |

### Fluxos Alternativos

**FA01 - Cancelar**
- **Condicao:** Super Admin cancela no dialogo
- **Acao:** Sistema fecha dialogo sem alteracoes

**FA02 - Motivo "Outro" Selecionado**
- **Condicao:** Super Admin seleciona "Outro"
- **Acao:** Campo Observacoes torna-se obrigatorio

### Excecoes

**EX01 - Tenant Ja Suspenso**
- **Condicao:** Tenant ja esta com status SUSPENDED
- **Acao:** Sistema exibe "Tenant ja esta suspenso"

**EX02 - Tenant Cancelado**
- **Condicao:** Tenant com status CANCELLED
- **Acao:** Sistema exibe "Tenant cancelado nao pode ser suspenso"

**EX03 - Falha no Envio de Email**
- **Condicao:** Servico de email indisponivel
- **Acao:** Suspensao realizada, alerta gerado para reenvio manual

### Pos-condicoes
- Tenant com status SUSPENDED
- Todas as sessoes ativas invalidadas
- Email de notificacao enviado ao Admin do Cartorio
- Log de auditoria registrado com motivo e responsavel

### Regras de Negocio Aplicaveis
- RN-007.3: Dados preservados por 90 dias

---

## UC02 - Reativar Tenant

### Descricao
Super Admin reativa um cartorio que estava suspenso, restaurando acesso completo.

### Atores
- Super Admin

### Pre-condicoes
- Usuario logado como Super Admin
- Tenant com status SUSPENDED
- Tenant dentro do periodo de 90 dias de preservacao
- Permissao de reativacao de tenants

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa visualizacao do tenant suspenso | - |
| 2 | Clica em "Reativar Tenant" | - |
| 3 | - | Exibe dialogo de confirmacao |
| 4 | - | Exibe informacoes: dias suspenso, motivo original |
| 5 | Adiciona observacao de reativacao (opcional) | - |
| 6 | Confirma reativacao | - |
| 7 | - | Altera status para ACTIVE |
| 8 | - | Limpa dados de suspensao |
| 9 | - | Envia email de reativacao |
| 10 | - | Registra log de auditoria |
| 11 | - | Exibe mensagem de sucesso |

### Informacoes Exibidas no Dialogo

| Info | Descricao |
|------|-----------|
| Data Suspensao | Quando foi suspenso |
| Dias Suspenso | Quantos dias esta suspenso |
| Motivo Original | Por que foi suspenso |
| Suspenso Por | Quem realizou a suspensao |
| Dias Restantes | Dias ate arquivamento automatico |

### Fluxos Alternativos

**FA01 - Cancelar**
- **Condicao:** Super Admin cancela no dialogo
- **Acao:** Sistema fecha dialogo sem alteracoes

### Excecoes

**EX01 - Tenant Nao Suspenso**
- **Condicao:** Tenant nao esta com status SUSPENDED
- **Acao:** Sistema exibe "Apenas tenants suspensos podem ser reativados"

**EX02 - Tenant Arquivado**
- **Condicao:** Tenant com status CANCELLED (arquivado)
- **Acao:** Sistema exibe "Tenant arquivado. Dados movidos para cold storage."

**EX03 - Falha no Envio de Email**
- **Condicao:** Servico de email indisponivel
- **Acao:** Reativacao realizada, alerta gerado para reenvio manual

### Pos-condicoes
- Tenant com status ACTIVE
- Usuarios podem fazer login novamente
- APIs de escrita liberadas
- Email de reativacao enviado
- Log de auditoria registrado

### Regras de Negocio Aplicaveis
- Nenhuma especifica

---

## UC03 - Bloquear Acesso Usuario

### Descricao
Sistema bloqueia tentativa de login de usuario pertencente a tenant suspenso.

### Atores
- Usuario do Sistema
- Sistema de Autenticacao

### Pre-condicoes
- Usuario tenta fazer login
- Tenant do usuario com status SUSPENDED

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa tela de login | - |
| 2 | Informa credenciais (email/senha) | - |
| 3 | Clica em "Entrar" | - |
| 4 | - | Valida credenciais |
| 5 | - | Credenciais validas |
| 6 | - | Verifica status do Tenant |
| 7 | - | Detecta status SUSPENDED |
| 8 | - | Bloqueia login |
| 9 | - | Exibe mensagem informativa |
| 10 | - | Registra tentativa no log |

### Mensagem de Bloqueio

```
Acesso Bloqueado

Seu cartorio esta temporariamente suspenso.
Para mais informacoes, entre em contato com o suporte.

Email: suporte@gednotarial.com.br
Telefone: (XX) XXXX-XXXX
```

### Fluxos Alternativos

**FA01 - Credenciais Invalidas**
- **Condicao:** Email ou senha incorretos
- **Acao:** Sistema exibe erro generico "Credenciais invalidas" (nao revela suspensao)

### Excecoes

Nenhuma

### Pos-condicoes
- Login nao realizado
- Log de tentativa registrado
- Usuario informado da situacao

### Regras de Negocio Aplicaveis
- RN-007.1: Bloqueio de login para tenants suspensos

---

## UC04 - Permitir API Leitura

### Descricao
Sistema permite que integracoes (ERPs) continuem consultando dados via APIs GET durante suspensao.

### Atores
- Sistema Externo (ERP/Integracao)
- Middleware de Isolamento

### Pre-condicoes
- Tenant com status SUSPENDED
- Requisicao via API com metodo GET
- Token de API valido

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Envia requisicao GET para API | - |
| 2 | - | Middleware valida token |
| 3 | - | Extrai tenant_id do token |
| 4 | - | Verifica status do Tenant |
| 5 | - | Detecta status SUSPENDED |
| 6 | - | Verifica metodo HTTP (GET) |
| 7 | - | Permite passagem da requisicao |
| 8 | - | Processa query com filtro de tenant |
| 9 | - | Retorna dados solicitados |

### Endpoints Permitidos (GET)

| Endpoint | Descricao |
|----------|-----------|
| /api/v1/livros | Lista livros |
| /api/v1/livros/{id} | Detalhe do livro |
| /api/v1/atos | Lista atos |
| /api/v1/atos/{id} | Detalhe do ato |
| /api/v1/documentos/{id} | Metadados do documento |
| /api/v1/documentos/{id}/download | Download do documento |

### Fluxos Alternativos

**FA01 - Download de Documento**
- **Condicao:** Requisicao GET para download
- **Acao:** Sistema permite download normalmente

### Excecoes

**EX01 - Token Invalido**
- **Condicao:** Token de API expirado ou invalido
- **Acao:** Sistema retorna 401 Unauthorized

**EX02 - Tenant Cancelado**
- **Condicao:** Tenant com status CANCELLED
- **Acao:** Sistema retorna 403 "Tenant cancelado"

### Pos-condicoes
- Dados retornados para integracao
- Integracao continua funcionando

### Regras de Negocio Aplicaveis
- RN-007.1: APIs de leitura ativas durante suspensao

---

## UC05 - Bloquear Operacoes Escrita

### Descricao
Sistema bloqueia operacoes de escrita (POST, PUT, DELETE, Upload) para tenants suspensos.

### Atores
- Sistema Externo (ERP/Integracao)
- Usuario (via interface, se conseguir acesso)
- Middleware de Isolamento

### Pre-condicoes
- Tenant com status SUSPENDED
- Requisicao com metodo POST, PUT ou DELETE

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Envia requisicao POST/PUT/DELETE | - |
| 2 | - | Middleware valida token |
| 3 | - | Extrai tenant_id do token |
| 4 | - | Verifica status do Tenant |
| 5 | - | Detecta status SUSPENDED |
| 6 | - | Verifica metodo HTTP (nao e GET) |
| 7 | - | Bloqueia requisicao |
| 8 | - | Retorna erro 403 Forbidden |
| 9 | - | Registra tentativa no log |

### Resposta de Erro

```json
{
  "status": 403,
  "error": "Forbidden",
  "message": "Tenant suspenso. Operacoes de escrita bloqueadas.",
  "code": "TENANT_SUSPENDED",
  "support": "suporte@gednotarial.com.br"
}
```

### Operacoes Bloqueadas

| Operacao | Metodo | Endpoint Exemplo |
|----------|--------|------------------|
| Criar Livro | POST | /api/v1/livros |
| Atualizar Livro | PUT | /api/v1/livros/{id} |
| Excluir Livro | DELETE | /api/v1/livros/{id} |
| Upload Documento | POST | /api/v1/documentos/upload |
| Criar Ato | POST | /api/v1/atos |
| Atualizar Ato | PUT | /api/v1/atos/{id} |

### Fluxos Alternativos

Nenhum

### Excecoes

**EX01 - Token Invalido**
- **Condicao:** Token expirado ou invalido
- **Acao:** Sistema retorna 401 (antes de verificar suspensao)

### Pos-condicoes
- Operacao nao realizada
- Dados nao alterados
- Log de tentativa registrado

### Regras de Negocio Aplicaveis
- RN-007.1: POST/PUT/DELETE retornam 403
- RN-007.2: Upload bloqueado

---

## UC06 - Arquivar Tenant

### Descricao
Job automatico arquiva tenants suspensos ha mais de 90 dias, movendo dados para cold storage.

### Atores
- Job Agendado (Scheduler)
- Sistema de Storage

### Pre-condicoes
- Job agendado para execucao diaria
- Existem tenants com status SUSPENDED ha mais de 90 dias

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Job inicia execucao (diaria, 02:00) |
| 2 | - | Busca tenants SUSPENDED ha > 90 dias |
| 3 | - | Para cada tenant encontrado: |
| 4 | - | Notifica Super Admin sobre arquivamento |
| 5 | - | Espera 7 dias (periodo de contestacao) |
| 6 | - | Move dados para cold storage |
| 7 | - | Altera status para CANCELLED |
| 8 | - | Registra log de arquivamento |
| 9 | - | Envia relatorio ao Super Admin |

### Etapas do Arquivamento

| Etapa | Descricao | Prazo |
|-------|-----------|-------|
| Identificacao | Job identifica tenants elegiveis | Dia 90 |
| Notificacao | Email ao Super Admin | Dia 90 |
| Contestacao | Periodo para impedir arquivamento | Dia 90-97 |
| Arquivamento | Dados movidos para cold storage | Dia 97 |
| Finalizacao | Status alterado para CANCELLED | Dia 97 |

### Dados Movidos para Cold Storage

| Dado | Destino |
|------|---------|
| Documentos | Bucket S3/Azure cold tier |
| Imagens | Bucket S3/Azure cold tier |
| Metadados | Tabela de arquivo |
| Logs | Mantidos para auditoria |

### Fluxos Alternativos

**FA01 - Contestacao do Arquivamento**
- **Condicao:** Super Admin clica em "Impedir Arquivamento" no email
- **Acao:** Timer resetado, tenant permanece SUSPENDED

**FA02 - Reativacao Durante Contestacao**
- **Condicao:** Super Admin reativa tenant antes do arquivamento
- **Acao:** Processo de arquivamento cancelado

**FA03 - Nenhum Tenant Elegivel**
- **Condicao:** Nao existem tenants para arquivar
- **Acao:** Job finaliza sem acoes

### Excecoes

**EX01 - Falha no Cold Storage**
- **Condicao:** Erro ao mover dados
- **Acao:** Job registra erro, tenta novamente no proximo dia

**EX02 - Falha na Notificacao**
- **Condicao:** Email nao enviado
- **Acao:** Arquivamento adiado, alerta gerado

### Pos-condicoes
- Dados em cold storage (recuperaveis sob demanda)
- Tenant com status CANCELLED
- Log de arquivamento registrado
- Relatorio enviado ao Super Admin

### Regras de Negocio Aplicaveis
- RN-007.3: Dados preservados por 90 dias

---

## Diagrama de Estados do Tenant

```
                                ┌─────────────┐
                                │   PENDING   │
                                └──────┬──────┘
                                       │ Ativacao
                                       ▼
┌─────────────┐  Suspensao     ┌─────────────┐
│  SUSPENDED  │◄───────────────│   ACTIVE    │
└──────┬──────┘                └─────────────┘
       │                              ▲
       │ Reativacao                   │
       └──────────────────────────────┘
       │
       │ 90 dias + 7 dias contestacao
       ▼
┌─────────────┐
│  CANCELLED  │  (Arquivado - Cold Storage)
└─────────────┘
```

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-007.3 | - | CN01-CN10 |
| UC02 | - | UC01 | CN11-CN18 |
| UC03 | RN-007.1 | UC01 | CN19-CN25 |
| UC04 | RN-007.1 | UC01 | CN26-CN32 |
| UC05 | RN-007.1, RN-007.2 | UC01 | CN33-CN40 |
| UC06 | RN-007.3 | UC01 | CN41-CN50 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
