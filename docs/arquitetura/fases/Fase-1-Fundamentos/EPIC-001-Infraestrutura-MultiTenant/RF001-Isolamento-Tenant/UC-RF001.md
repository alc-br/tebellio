# Casos de Uso - RF001

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF001 - Isolamento de Tenant
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Autenticar Usuario | Usuario realiza login e recebe token JWT com TenantID |
| UC02 | Acessar Recurso Protegido | Sistema valida token e aplica filtro de tenant |
| UC03 | Bloquear Acesso Cross-Tenant | Sistema detecta e bloqueia tentativa de acesso indevido |
| UC04 | Acessar Endpoint Publico | Sistema permite acesso sem autenticacao |
| UC05 | Registrar Log de Seguranca | Sistema registra tentativas suspeitas |

---

## UC01 - Autenticar Usuario

### Descricao
Usuario realiza autenticacao no sistema e recebe token JWT contendo o TenantID associado ao seu cartorio.

### Atores
- Usuario do Sistema
- Sistema de Autenticacao

### Pre-condicoes
- Usuario cadastrado no sistema
- Tenant ativo no sistema
- Credenciais validas (email/senha)

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa endpoint /auth/login | - |
| 2 | Envia credenciais (email, senha) | - |
| 3 | - | Valida credenciais no banco de dados |
| 4 | - | Verifica status do Tenant (ativo) |
| 5 | - | Gera token JWT com claims: user_id, tenant_id, roles |
| 6 | - | Retorna token JWT e refresh token |
| 7 | Armazena token para requisicoes futuras | - |

### Fluxos Alternativos

**FA01 - Lembrar Credenciais**
- **Condicao:** Usuario marca opcao "Lembrar-me"
- **Acao:** Sistema gera token com validade estendida (7 dias)

**FA02 - Refresh Token**
- **Condicao:** Token expirado, usuario possui refresh token valido
- **Acao:** Sistema gera novo access token sem necessidade de login

### Excecoes

**EX01 - Credenciais Invalidas**
- **Condicao:** Email ou senha incorretos
- **Acao:** Sistema retorna erro 401 "Credenciais invalidas"

**EX02 - Usuario Inativo**
- **Condicao:** Usuario desativado no sistema
- **Acao:** Sistema retorna erro 403 "Usuario inativo"

**EX03 - Tenant Suspenso**
- **Condicao:** Tenant do usuario esta suspenso
- **Acao:** Sistema retorna erro 403 "Cartorio suspenso. Entre em contato com o suporte."

**EX04 - Usuario Sem Tenant**
- **Condicao:** Usuario nao possui tenant_id associado
- **Acao:** Sistema retorna erro 403 "Usuario sem cartorio vinculado"

### Pos-condicoes
- Token JWT gerado com tenant_id no payload
- Sessao iniciada para o usuario
- Log de acesso registrado

### Regras de Negocio Aplicaveis
- RN-001.1: Token DEVE conter tenant_id obrigatoriamente
- RN-001.3: Endpoint /auth/login e publico (whitelist)

---

## UC02 - Acessar Recurso Protegido

### Descricao
Sistema valida token JWT em cada requisicao e aplica automaticamente filtro de tenant_id em todas as queries ao banco de dados.

### Atores
- Usuario Autenticado
- Middleware de Isolamento

### Pre-condicoes
- Usuario possui token JWT valido
- Token contem claim tenant_id
- Endpoint nao esta na whitelist de endpoints publicos

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Envia requisicao com header Authorization | - |
| 2 | - | Middleware intercepta requisicao |
| 3 | - | Extrai token do header "Bearer {token}" |
| 4 | - | Decodifica e valida assinatura JWT |
| 5 | - | Extrai tenant_id do payload |
| 6 | - | Injeta tenant_id no contexto da requisicao |
| 7 | - | Executa query com filtro WHERE tenant_id = {id} |
| 8 | - | Retorna apenas dados do tenant do usuario |

### Fluxos Alternativos

**FA01 - Requisicao de Listagem**
- **Condicao:** Usuario solicita lista de recursos
- **Acao:** Sistema aplica filtro tenant_id + paginacao

**FA02 - Requisicao de Detalhe**
- **Condicao:** Usuario solicita recurso especifico por ID
- **Acao:** Sistema valida se recurso pertence ao tenant antes de retornar

**FA03 - Requisicao de Criacao**
- **Condicao:** Usuario cria novo recurso
- **Acao:** Sistema injeta tenant_id automaticamente no INSERT

**FA04 - Requisicao de Atualizacao**
- **Condicao:** Usuario atualiza recurso existente
- **Acao:** Sistema valida tenant_id do recurso antes de permitir UPDATE

### Excecoes

**EX01 - Token Ausente**
- **Condicao:** Header Authorization nao enviado
- **Acao:** Sistema retorna erro 401 "Token ausente"

**EX02 - Token Expirado**
- **Condicao:** Token JWT expirou
- **Acao:** Sistema retorna erro 401 "Token expirado"

**EX03 - Token Invalido**
- **Condicao:** Assinatura do token invalida ou token malformado
- **Acao:** Sistema retorna erro 401 "Token invalido"

**EX04 - TenantID Ausente no Token**
- **Condicao:** Token nao possui claim tenant_id
- **Acao:** Sistema retorna erro 403 "TenantID ausente no token"

### Pos-condicoes
- Requisicao processada com filtro de tenant
- Dados retornados pertencem exclusivamente ao tenant do usuario

### Regras de Negocio Aplicaveis
- RN-001.1: Toda query DEVE incluir filtro por TenantID
- RN-001.2: Sistema valida TenantID do recurso contra TenantID do token

---

## UC03 - Bloquear Acesso Cross-Tenant

### Descricao
Sistema detecta e bloqueia tentativas de acesso a dados de outro tenant, registrando log de seguranca critico.

### Atores
- Usuario Autenticado
- Middleware de Isolamento
- Sistema de Auditoria

### Pre-condicoes
- Usuario autenticado com token valido
- Usuario tenta acessar recurso de outro tenant

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Envia requisicao para recurso especifico | - |
| 2 | - | Middleware extrai tenant_id do token |
| 3 | - | Sistema busca recurso pelo ID informado |
| 4 | - | Sistema compara tenant_id do recurso com tenant_id do token |
| 5 | - | Detecta divergencia (tenant diferente) |
| 6 | - | Bloqueia requisicao imediatamente |
| 7 | - | Registra log de seguranca nivel CRITICO |
| 8 | - | Retorna erro 403 Forbidden |

### Informacoes do Log de Seguranca

| Campo | Descricao |
|-------|-----------|
| timestamp | Data/hora da tentativa |
| user_id | ID do usuario que tentou acesso |
| tenant_id_token | Tenant do token (origem) |
| tenant_id_recurso | Tenant do recurso (destino) |
| recurso_tipo | Tipo do recurso (ex: "livro", "ato") |
| recurso_id | ID do recurso tentado |
| ip_address | IP de origem da requisicao |
| user_agent | Browser/cliente usado |
| severidade | CRITICO |

### Fluxos Alternativos

**FA01 - Multiplas Tentativas**
- **Condicao:** Usuario faz 3+ tentativas cross-tenant em 1 hora
- **Acao:** Sistema pode bloquear sessao temporariamente (15 min)

**FA02 - Tentativa via SQL Injection**
- **Condicao:** Detectada tentativa de bypass via SQL injection
- **Acao:** Sistema bloqueia, registra log e alerta administrador

### Excecoes

**EX01 - Recurso Nao Encontrado**
- **Condicao:** ID informado nao existe em nenhum tenant
- **Acao:** Sistema retorna erro 404 "Recurso nao encontrado"

### Pos-condicoes
- Acesso bloqueado
- Log de seguranca registrado
- Dados do outro tenant protegidos

### Regras de Negocio Aplicaveis
- RN-001.2: Tentativa cross-tenant gera log critico e bloqueio

---

## UC04 - Acessar Endpoint Publico

### Descricao
Sistema permite acesso a endpoints publicos sem necessidade de autenticacao (whitelist).

### Atores
- Usuario Anonimo
- Middleware de Isolamento

### Pre-condicoes
- Endpoint esta na whitelist de endpoints publicos

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa endpoint publico (ex: /auth/login) | - |
| 2 | - | Middleware verifica se endpoint esta na whitelist |
| 3 | - | Endpoint encontrado na whitelist |
| 4 | - | Middleware permite passagem sem validar token |
| 5 | - | Controller processa requisicao |
| 6 | - | Retorna resposta ao usuario |

### Endpoints Publicos (Whitelist)

| Endpoint | Metodo | Descricao |
|----------|--------|-----------|
| /auth/login | POST | Autenticacao de usuario |
| /auth/token | POST | Refresh de token |
| /auth/forgot-password | POST | Recuperacao de senha |
| /health | GET | Health check da aplicacao |
| /docs | GET | Documentacao da API (apenas dev) |

### Fluxos Alternativos

**FA01 - Endpoint com Autenticacao Opcional**
- **Condicao:** Endpoint permite acesso anonimo e autenticado
- **Acao:** Se token presente, extrai tenant_id; se ausente, prossegue anonimo

### Excecoes

**EX01 - Endpoint Nao na Whitelist**
- **Condicao:** Endpoint nao e publico e nao ha token
- **Acao:** Sistema retorna erro 401 "Autenticacao necessaria"

### Pos-condicoes
- Requisicao processada sem filtro de tenant
- Nenhum dado sensivel exposto

### Regras de Negocio Aplicaveis
- RN-001.3: Apenas endpoints na whitelist funcionam sem autenticacao

---

## UC05 - Registrar Log de Seguranca

### Descricao
Sistema registra automaticamente eventos de seguranca relacionados ao isolamento de tenant.

### Atores
- Sistema de Auditoria
- Middleware de Isolamento

### Pre-condicoes
- Evento de seguranca detectado pelo middleware
- Sistema de logs configurado e ativo

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Middleware detecta evento de seguranca |
| 2 | - | Coleta informacoes do contexto |
| 3 | - | Classifica severidade do evento |
| 4 | - | Formata registro de log |
| 5 | - | Persiste log no banco de dados |
| 6 | - | Se critico, envia alerta ao administrador |

### Tipos de Eventos Registrados

| Evento | Severidade | Descricao |
|--------|------------|-----------|
| CROSS_TENANT_ACCESS | CRITICO | Tentativa de acesso a dados de outro tenant |
| TOKEN_MANIPULATION | CRITICO | Token JWT adulterado |
| SQL_INJECTION_ATTEMPT | CRITICO | Tentativa de SQL injection |
| TOKEN_EXPIRED | INFO | Token expirado (normal) |
| TOKEN_INVALID | ALERTA | Token invalido ou malformado |
| MISSING_TENANT_ID | ALERTA | Token sem tenant_id |

### Estrutura do Log

| Campo | Tipo | Descricao |
|-------|------|-----------|
| id | UUID | Identificador unico do log |
| timestamp | TIMESTAMP | Data/hora do evento |
| event_type | VARCHAR | Tipo do evento |
| severity | VARCHAR | INFO, ALERTA, CRITICO |
| user_id | UUID | Usuario envolvido (se houver) |
| tenant_id | UUID | Tenant envolvido |
| ip_address | VARCHAR | IP de origem |
| user_agent | TEXT | Cliente/browser |
| endpoint | VARCHAR | Endpoint acessado |
| request_data | JSON | Dados da requisicao (sanitizados) |
| details | TEXT | Detalhes adicionais |

### Fluxos Alternativos

**FA01 - Alerta para Administrador**
- **Condicao:** Evento com severidade CRITICO
- **Acao:** Sistema envia email/notificacao ao administrador

**FA02 - Log Assincrono**
- **Condicao:** Alta carga de requisicoes
- **Acao:** Sistema enfileira logs para processamento assincrono

### Excecoes

**EX01 - Falha no Sistema de Logs**
- **Condicao:** Banco de logs indisponivel
- **Acao:** Sistema registra em arquivo local e tenta novamente

### Pos-condicoes
- Evento registrado no banco de dados
- Alertas enviados se aplicavel
- Dados disponiveis para auditoria

### Regras de Negocio Aplicaveis
- RN-001.2: Log critico em tentativa cross-tenant

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-001.1, RN-001.3 | - | CN01-CN05 |
| UC02 | RN-001.1, RN-001.2 | UC01 | CN06-CN15 |
| UC03 | RN-001.2 | UC01, UC02 | CN16-CN25 |
| UC04 | RN-001.3 | - | CN26-CN30 |
| UC05 | RN-001.2 | UC02, UC03 | CN31-CN35 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
