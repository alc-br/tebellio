# Casos de Uso - RF051

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF051 - Consulta de Logs
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Consultar Logs de Auditoria | Admin busca logs com filtros |
| UC02 | Visualizar Detalhe do Log | Admin visualiza log especifico |
| UC03 | Exportar Logs | Admin exporta logs em CSV/JSON |
| UC04 | Consultar Historico de Entidade | Admin ve historico de alteracoes |
| UC05 | Salvar Filtro de Consulta | Admin salva filtros frequentes |

---

## UC01 - Consultar Logs de Auditoria

### Descricao
Administrador consulta logs de auditoria utilizando filtros combinados.

### Atores
- Administrador do Cartorio
- Super Admin

### Pre-condicoes
- Usuario logado com permissao de auditoria
- Logs disponiveis no sistema

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa "Auditoria > Logs" | - |
| 2 | - | Exibe tela de consulta com filtros |
| 3 | - | Carrega logs das ultimas 24 horas (default) |
| 4 | Define filtros desejados | - |
| 5 | Clica em "Pesquisar" | - |
| 6 | - | Executa consulta com filtros |
| 7 | - | Exibe resultados paginados |
| 8 | Navega entre paginas | Sistema carrega proxima pagina |

### Filtros Disponiveis

| Filtro | Tipo | Descricao |
|--------|------|-----------|
| Periodo | Date Range | Data/hora inicio e fim |
| Usuario | Select/Autocomplete | Filtrar por usuario |
| Acao | Multi-select | CREATE, READ, UPDATE, DELETE, LOGIN, etc |
| Recurso | Select | Tipo de entidade (livro, ato, usuario, etc) |
| ID Recurso | Texto | ID especifico do recurso |
| Status | Select | SUCCESS, ERROR, DENIED |
| IP | Texto | IP de origem |
| Sessao | Texto | ID da sessao |
| Severidade | Select | INFO, WARNING, ERROR, CRITICAL |

### Campos da Listagem

| Campo | Descricao |
|-------|-----------|
| Data/Hora | Timestamp do evento |
| Usuario | Nome do usuario |
| Acao | Tipo de acao |
| Recurso | Tipo e ID do recurso |
| Status | Sucesso/Erro |
| IP | Endereco IP |
| Detalhes | Link para detalhe |

### Ordenacao

| Campo | Direcao Default |
|-------|-----------------|
| Data/Hora | Decrescente (mais recente primeiro) |
| Usuario | Alfabetica |
| Acao | Alfabetica |

### Fluxos Alternativos

**FA01 - Busca Rapida**
- **Condicao:** Usuario digita na busca global
- **Acao:** Sistema busca em todos os campos texto

**FA02 - Filtro por Competencia**
- **Condicao:** Admin tem acesso a multiplas competencias
- **Acao:** Sistema exibe filtro adicional de competencia

**FA03 - Logs Arquivados**
- **Condicao:** Consulta periodo anterior a hot storage
- **Acao:** Sistema informa que resultado pode demorar, consulta cold storage

### Excecoes

**EX01 - Periodo Muito Amplo**
- **Condicao:** Periodo > 90 dias
- **Acao:** Sistema alerta sobre performance e sugere exportacao

**EX02 - Muitos Resultados**
- **Condicao:** Query retorna > 10.000 registros
- **Acao:** Sistema limita exibicao e sugere refinar filtros

**EX03 - Sem Resultados**
- **Condicao:** Filtros nao retornam dados
- **Acao:** Sistema exibe "Nenhum log encontrado" com sugestoes

### Pos-condicoes
- Resultados exibidos
- Consulta registrada no log de auditoria

### Regras de Negocio Aplicaveis
- RN-051.1: Apenas admins podem consultar logs
- RN-051.2: Consultas sao auditadas

---

## UC02 - Visualizar Detalhe do Log

### Descricao
Administrador visualiza todos os detalhes de um registro de auditoria especifico.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario com permissao de auditoria
- Log existe no sistema

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Clica em log na listagem | - |
| 2 | - | Carrega detalhes completos |
| 3 | - | Exibe painel de detalhes |

### Informacoes Exibidas

#### Cabecalho

| Campo | Descricao |
|-------|-----------|
| ID | UUID do log |
| Timestamp | Data/hora completa (UTC e local) |
| Severidade | Badge colorido |
| Status | SUCCESS/ERROR/DENIED |

#### Usuario e Sessao

| Campo | Descricao |
|-------|-----------|
| Usuario | Nome e email |
| Perfil | Perfil do usuario |
| Sessao | ID da sessao |
| IP | Endereco IP com geolocalizacao |
| Dispositivo | User-agent parseado |

#### Acao e Recurso

| Campo | Descricao |
|-------|-----------|
| Acao | Tipo da acao |
| Recurso | Tipo e ID |
| Link | Link para o recurso (se existir) |

#### Dados Alterados

| Campo | Descricao |
|-------|-----------|
| Antes | JSON com valores anteriores |
| Depois | JSON com novos valores |
| Diff | Visualizacao side-by-side das diferencas |

#### Metadados

| Campo | Descricao |
|-------|-----------|
| Request ID | ID da requisicao HTTP |
| Duracao | Tempo de execucao em ms |
| Hash | Hash de integridade |
| Assinatura | Status da assinatura digital |

### Visualizacao de Diff

```diff
{
  "nome":
-   "Livro de Notas 1"
+   "Livro de Notas 001"
  ,
  "status":
-   "ABERTO"
+   "ENCERRADO"
  ,
  "folhas_usadas":
-   150
+   200
}
```

### Fluxos Alternativos

**FA01 - Ver Log Anterior/Posterior**
- **Condicao:** Admin clica em navegacao
- **Acao:** Sistema carrega log adjacente na sequencia

**FA02 - Ver Historico do Recurso**
- **Condicao:** Admin clica em "Ver Historico"
- **Acao:** Sistema redireciona para UC04 filtrado

**FA03 - Copiar Log**
- **Condicao:** Admin clica em "Copiar"
- **Acao:** Sistema copia JSON completo para clipboard

### Excecoes

**EX01 - Log Arquivado**
- **Condicao:** Log em cold storage
- **Acao:** Sistema inicia restauracao e notifica quando disponivel

**EX02 - Hash Invalido**
- **Condicao:** Verificacao de integridade falha
- **Acao:** Sistema exibe alerta de possivel adulteracao

### Pos-condicoes
- Log visualizado
- Acesso registrado

### Regras de Negocio Aplicaveis
- RN-051.3: Visualizacao de detalhes auditada

---

## UC03 - Exportar Logs

### Descricao
Administrador exporta logs de auditoria em formato CSV ou JSON.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario com permissao de auditoria
- Consulta realizada com resultados

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Realiza consulta de logs (UC01) | - |
| 2 | Clica em "Exportar" | - |
| 3 | - | Exibe dialogo de exportacao |
| 4 | Seleciona formato (CSV/JSON) | - |
| 5 | Seleciona campos a exportar | - |
| 6 | Clica em "Exportar" | - |
| 7 | - | Gera arquivo em background |
| 8 | - | Notifica quando pronto |
| 9 | Admin faz download | - |

### Campos do Dialogo

| Campo | Tipo | Opcoes |
|-------|------|--------|
| Formato | Radio | CSV, JSON, JSON Lines |
| Campos | Multi-select | Selecao dos campos a incluir |
| Dados Alterados | Checkbox | Incluir old_values/new_values |
| Compactar | Checkbox | Gerar arquivo ZIP |

### Formatos de Exportacao

#### CSV
```csv
id,timestamp,usuario,acao,recurso,status
uuid1,2025-11-30T10:00:00,joao@email.com,UPDATE,livro,SUCCESS
uuid2,2025-11-30T10:05:00,maria@email.com,CREATE,ato,SUCCESS
```

#### JSON
```json
{
  "export_date": "2025-11-30T12:00:00Z",
  "filters": {...},
  "total_records": 150,
  "logs": [
    {
      "id": "uuid1",
      "timestamp": "2025-11-30T10:00:00Z",
      "user": "joao@email.com",
      "action": "UPDATE",
      "resource": "livro",
      "status": "SUCCESS",
      "changes": {...}
    }
  ]
}
```

### Limites de Exportacao

| Limite | Valor | Acao |
|--------|-------|------|
| Registros | 100.000 | Gera em background |
| Tamanho | 500 MB | Divide em partes |
| Tempo | 30 minutos | Notifica por email |

### Fluxos Alternativos

**FA01 - Exportacao Agendada**
- **Condicao:** Admin configura exportacao periodica
- **Acao:** Sistema executa exportacao e envia por email

**FA02 - Exportacao Grande**
- **Condicao:** > 10.000 registros
- **Acao:** Sistema gera em background, envia email quando pronto

### Excecoes

**EX01 - Limite Excedido**
- **Condicao:** Exportacao > 100.000 registros
- **Acao:** Sistema solicita refinamento de filtros

**EX02 - Falha na Geracao**
- **Condicao:** Erro durante exportacao
- **Acao:** Sistema notifica e sugere tentar novamente

### Pos-condicoes
- Arquivo gerado
- Exportacao registrada no log de auditoria

### Regras de Negocio Aplicaveis
- RN-051.4: Exportacoes sao auditadas

---

## UC04 - Consultar Historico de Entidade

### Descricao
Administrador consulta todo o historico de alteracoes de uma entidade especifica.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario com permissao de auditoria
- Entidade existe ou existiu no sistema

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa entidade (livro, ato, etc) | - |
| 2 | Clica em "Historico" | - |
| 3 | - | Busca logs da entidade |
| 4 | - | Exibe timeline de alteracoes |
| 5 | Navega pela timeline | Sistema exibe detalhes |

### Visualizacao Timeline

```
[HOJE - 10:30] UPDATE por joao@email.com
    status: ABERTO -> ENCERRADO
    folhas_usadas: 150 -> 200

[ONTEM - 15:45] UPDATE por maria@email.com
    nome: "Livro de Notas 1" -> "Livro de Notas 001"

[2025-11-01 - 09:00] CREATE por admin@email.com
    Livro criado com valores iniciais
```

### Informacoes por Versao

| Campo | Descricao |
|-------|-----------|
| Data/Hora | Quando ocorreu |
| Usuario | Quem alterou |
| Acao | Tipo de alteracao |
| Campos | Campos modificados |
| Valores | Antes e depois |

### Funcionalidades

| Funcao | Descricao |
|--------|-----------|
| Comparar Versoes | Selecionar duas versoes e ver diff |
| Restaurar Versao | Reverter para versao anterior (se permitido) |
| Exportar Historico | Gerar PDF do historico completo |

### Fluxos Alternativos

**FA01 - Comparar Versoes**
- **Condicao:** Admin seleciona duas versoes
- **Acao:** Sistema exibe diff visual lado a lado

**FA02 - Entidade Excluida**
- **Condicao:** Entidade foi deletada
- **Acao:** Sistema exibe historico ate a exclusao

**FA03 - Historico Parcial**
- **Condicao:** Parte do historico em cold storage
- **Acao:** Sistema informa e oferece restauracao

### Excecoes

**EX01 - Sem Historico**
- **Condicao:** Entidade sem alteracoes registradas
- **Acao:** Sistema exibe apenas evento de criacao

### Pos-condicoes
- Historico visualizado
- Consulta registrada

### Regras de Negocio Aplicaveis
- RN-051.3: Visualizacoes auditadas

---

## UC05 - Salvar Filtro de Consulta

### Descricao
Administrador salva combinacoes de filtros frequentes para reutilizacao.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario com permissao de auditoria

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Configura filtros desejados | - |
| 2 | Clica em "Salvar Filtro" | - |
| 3 | - | Exibe dialogo de salvamento |
| 4 | Informa nome do filtro | - |
| 5 | Marca se e compartilhado | - |
| 6 | Clica em "Salvar" | - |
| 7 | - | Salva filtro |
| 8 | - | Filtro aparece na lista de favoritos |

### Campos do Dialogo

| Campo | Tipo | Obrigatorio |
|-------|------|-------------|
| Nome | Texto | Sim |
| Descricao | Texto | Nao |
| Compartilhado | Checkbox | Nao |
| Cor | Color Picker | Nao |

### Gerenciamento de Filtros

| Acao | Descricao |
|------|-----------|
| Aplicar | Carrega filtros salvos |
| Editar | Modifica filtro existente |
| Excluir | Remove filtro salvo |
| Compartilhar | Torna disponivel para outros admins |
| Duplicar | Cria copia do filtro |

### Filtros Sugeridos pelo Sistema

| Filtro | Descricao |
|--------|-----------|
| Erros Hoje | Logs com status ERROR das ultimas 24h |
| Acessos Negados | Logs de ACCESS_DENIED |
| Alteracoes Criticas | Updates em configuracoes |
| Logins Suspeitos | Logins de IPs incomuns |

### Fluxos Alternativos

**FA01 - Filtro Compartilhado**
- **Condicao:** Admin marca como compartilhado
- **Acao:** Filtro fica disponivel para outros admins do tenant

**FA02 - Filtro Padrao**
- **Condicao:** Admin define como filtro padrao
- **Acao:** Filtro aplicado automaticamente ao abrir tela

### Excecoes

**EX01 - Nome Duplicado**
- **Condicao:** Ja existe filtro com mesmo nome
- **Acao:** Sistema solicita nome diferente

### Pos-condicoes
- Filtro salvo
- Disponivel para uso futuro

### Regras de Negocio Aplicaveis
- Nenhuma especifica

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-051.1, RN-051.2 | - | CN01-CN20 |
| UC02 | RN-051.3 | UC01 | CN21-CN30 |
| UC03 | RN-051.4 | UC01 | CN31-CN40 |
| UC04 | RN-051.3 | - | CN41-CN50 |
| UC05 | - | UC01 | CN51-CN55 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
