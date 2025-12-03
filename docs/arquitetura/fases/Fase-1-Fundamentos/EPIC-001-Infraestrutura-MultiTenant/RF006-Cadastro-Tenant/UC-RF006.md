# Casos de Uso - RF006

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF006 - Cadastro de Tenant
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Listar Tenants | Super Admin visualiza lista de cartorios cadastrados |
| UC02 | Criar Tenant | Super Admin cadastra novo cartorio na plataforma |
| UC03 | Visualizar Tenant | Super Admin visualiza detalhes de um cartorio |
| UC04 | Editar Tenant | Super Admin atualiza dados do cartorio |
| UC05 | Ativar Tenant | Admin do cartorio ativa conta via link do email |
| UC06 | Reenviar Email Ativacao | Super Admin reenvia email de ativacao |

---

## UC01 - Listar Tenants

### Descricao
Super Admin visualiza lista paginada de todos os cartorios cadastrados na plataforma, com filtros e busca.

### Atores
- Super Admin

### Pre-condicoes
- Usuario logado como Super Admin
- Permissao de visualizacao de tenants

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa menu "Cartorios" | - |
| 2 | - | Carrega lista paginada de tenants |
| 3 | - | Exibe lista com colunas: CNS, Razao Social, CNPJ, Plano, Status, Data Cadastro |
| 4 | Pode filtrar por status/plano | Aplica filtros e atualiza lista |
| 5 | Pode buscar por CNS/CNPJ/Nome | Sistema filtra resultados |

### Campos da Listagem

| Campo | Descricao |
|-------|-----------|
| CNS | Codigo Nacional da Serventia |
| Razao Social | Nome oficial do cartorio |
| CNPJ | CNPJ formatado (XX.XXX.XXX/XXXX-XX) |
| Plano | Basic, Professional, Enterprise |
| Status | Pendente, Ativo, Suspenso, Cancelado |
| Data Cadastro | Data de criacao do tenant |

### Filtros Disponiveis

| Filtro | Tipo | Opcoes |
|--------|------|--------|
| Status | Select | Todos, Pendente, Ativo, Suspenso, Cancelado |
| Plano | Select | Todos, Basic, Professional, Enterprise |
| Busca | Texto | CNS, CNPJ ou Razao Social |

### Fluxos Alternativos

**FA01 - Lista Vazia**
- **Condicao:** Nao existem tenants cadastrados
- **Acao:** Sistema exibe mensagem "Nenhum cartorio cadastrado"

**FA02 - Exportar Lista**
- **Condicao:** Super Admin clica em "Exportar"
- **Acao:** Sistema gera arquivo CSV com dados filtrados

### Excecoes

**EX01 - Erro de Conexao**
- **Condicao:** Falha na comunicacao com servidor
- **Acao:** Sistema exibe mensagem de erro e botao "Tentar novamente"

### Pos-condicoes
- Lista exibida com dados atualizados

### Regras de Negocio Aplicaveis
- Apenas Super Admin pode acessar esta funcionalidade

---

## UC02 - Criar Tenant

### Descricao
Super Admin cadastra novo cartorio (Tenant) na plataforma SaaS.

### Atores
- Super Admin

### Pre-condicoes
- Usuario logado como Super Admin
- Permissao de criacao de tenants

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Clica em "Novo Cartorio" | - |
| 2 | - | Exibe formulario de cadastro |
| 3 | Preenche CNPJ | - |
| 4 | - | Valida CNPJ em tempo real |
| 5 | Preenche demais campos obrigatorios | - |
| 6 | Seleciona plano | - |
| 7 | - | Exibe limites do plano selecionado |
| 8 | Clica em "Salvar" | - |
| 9 | - | Valida todos os campos |
| 10 | - | Verifica unicidade do CNS |
| 11 | - | Cria tenant com status PENDING |
| 12 | - | Aplica limites conforme plano |
| 13 | - | Envia email de ativacao |
| 14 | - | Exibe mensagem de sucesso |
| 15 | - | Redireciona para lista de tenants |

### Campos do Formulario

| Campo | Tipo | Obrigatorio | Validacao |
|-------|------|-------------|-----------|
| CNPJ | Texto/Mask | Sim | 14 digitos, algoritmo Receita Federal |
| Razao Social | Texto | Sim | Max 200 caracteres |
| Nome Fantasia | Texto | Nao | Max 200 caracteres |
| CNS | Texto | Sim | Max 20 caracteres, unico |
| Email | Email | Sim | Formato email valido |
| Telefone | Texto/Mask | Nao | Formato telefone |
| CEP | Texto/Mask | Sim | 8 digitos |
| Logradouro | Texto | Sim | Max 200 caracteres |
| Numero | Texto | Sim | Max 10 caracteres |
| Complemento | Texto | Nao | Max 100 caracteres |
| Bairro | Texto | Sim | Max 100 caracteres |
| Cidade | Texto | Sim | Max 100 caracteres |
| UF | Select | Sim | Lista de estados |
| Plano | Select | Sim | Basic, Professional, Enterprise |
| Observacoes | Textarea | Nao | Max 1000 caracteres |

### Limites por Plano (Exibidos ao Selecionar)

| Plano | Storage | Usuarios |
|-------|---------|----------|
| Basic | 100 GB | 5 |
| Professional | 500 GB | 20 |
| Enterprise | Ilimitado | Ilimitado |

### Fluxos Alternativos

**FA01 - Cancelar**
- **Condicao:** Super Admin clica em "Cancelar"
- **Acao:** Sistema descarta dados e retorna a lista

**FA02 - Consulta CNPJ na Receita**
- **Condicao:** Super Admin clica em "Consultar CNPJ"
- **Acao:** Sistema busca dados na Receita Federal e preenche automaticamente

**FA03 - Busca CEP**
- **Condicao:** Super Admin preenche CEP
- **Acao:** Sistema busca endereco via API ViaCEP e preenche campos

### Excecoes

**EX01 - CNPJ Invalido**
- **Condicao:** CNPJ nao passa na validacao
- **Acao:** Sistema exibe erro "CNPJ invalido" no campo

**EX02 - CNS Duplicado**
- **Condicao:** Ja existe tenant com mesmo CNS
- **Acao:** Sistema exibe erro "CNS ja cadastrado na plataforma"

**EX03 - CNPJ Duplicado**
- **Condicao:** Ja existe tenant com mesmo CNPJ
- **Acao:** Sistema exibe erro "CNPJ ja cadastrado na plataforma"

**EX04 - Email Invalido**
- **Condicao:** Email com formato incorreto
- **Acao:** Sistema exibe erro "Email invalido"

**EX05 - Falha no Envio de Email**
- **Condicao:** Servico de email indisponivel
- **Acao:** Tenant criado, alerta gerado, Super Admin notificado para reenviar

### Pos-condicoes
- Tenant criado com status PENDING
- Limites aplicados conforme plano
- Email de ativacao enviado
- Log de auditoria registrado

### Regras de Negocio Aplicaveis
- RN-006.1: CNPJ validado pelo algoritmo oficial
- RN-006.2: CNS deve ser unico
- RN-006.3: Email enviado em ate 1 minuto
- RN-006.4: Limites aplicados por plano

---

## UC03 - Visualizar Tenant

### Descricao
Super Admin visualiza todos os detalhes de um cartorio cadastrado.

### Atores
- Super Admin

### Pre-condicoes
- Usuario logado como Super Admin
- Tenant existe no sistema

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Clica no tenant na lista | - |
| 2 | - | Carrega dados completos do tenant |
| 3 | - | Exibe tela de detalhes (somente leitura) |

### Informacoes Exibidas

| Secao | Campos |
|-------|--------|
| Identificacao | CNS, CNPJ, Razao Social, Nome Fantasia |
| Contato | Email, Telefone |
| Endereco | Logradouro, Numero, Complemento, Bairro, Cidade, UF, CEP |
| Plano | Plano atual, Limite Storage, Limite Usuarios |
| Uso | Storage utilizado, Usuarios ativos |
| Status | Status atual, Data ultima alteracao |
| Auditoria | Data criacao, Criado por, Data alteracao, Alterado por |
| Observacoes | Texto livre |

### Indicadores Visuais

| Indicador | Condicao | Visual |
|-----------|----------|--------|
| Storage | > 80% utilizado | Alerta amarelo |
| Storage | > 95% utilizado | Alerta vermelho |
| Usuarios | >= limite | Alerta amarelo |
| Status | PENDING | Badge amarelo |
| Status | ACTIVE | Badge verde |
| Status | SUSPENDED | Badge vermelho |
| Status | CANCELLED | Badge cinza |

### Fluxos Alternativos

**FA01 - Editar**
- **Condicao:** Super Admin clica em "Editar"
- **Acao:** Sistema redireciona para UC04

**FA02 - Reenviar Email**
- **Condicao:** Status PENDING, Super Admin clica em "Reenviar Email"
- **Acao:** Sistema executa UC06

**FA03 - Ver Usuarios**
- **Condicao:** Super Admin clica em "Ver Usuarios"
- **Acao:** Sistema exibe lista de usuarios do tenant

### Excecoes

**EX01 - Tenant Nao Encontrado**
- **Condicao:** Tenant foi excluido
- **Acao:** Sistema exibe mensagem e redireciona para lista

### Pos-condicoes
- Nenhuma alteracao no sistema

### Regras de Negocio Aplicaveis
- Nenhuma

---

## UC04 - Editar Tenant

### Descricao
Super Admin atualiza dados de um cartorio cadastrado.

### Atores
- Super Admin

### Pre-condicoes
- Usuario logado como Super Admin
- Tenant existe no sistema
- Permissao de edicao de tenants

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Clica em "Editar" na visualizacao | - |
| 2 | - | Carrega formulario com dados atuais |
| 3 | Altera campos desejados | - |
| 4 | Clica em "Salvar" | - |
| 5 | - | Valida dados alterados |
| 6 | - | Atualiza tenant no banco |
| 7 | - | Exibe mensagem de sucesso |
| 8 | - | Redireciona para visualizacao |

### Campos Editaveis

| Campo | Editavel | Observacao |
|-------|----------|------------|
| CNPJ | Nao | Campo bloqueado apos criacao |
| CNS | Nao | Campo bloqueado apos criacao |
| Razao Social | Sim | - |
| Nome Fantasia | Sim | - |
| Email | Sim | Requer nova validacao |
| Telefone | Sim | - |
| Endereco | Sim | Todos os campos |
| Plano | Sim | Requer confirmacao se downgrade |
| Observacoes | Sim | - |

### Fluxos Alternativos

**FA01 - Cancelar**
- **Condicao:** Super Admin clica em "Cancelar"
- **Acao:** Sistema descarta alteracoes e retorna a visualizacao

**FA02 - Downgrade de Plano**
- **Condicao:** Novo plano tem limites menores que uso atual
- **Acao:** Sistema exibe alerta "Uso atual excede limites do novo plano. Reducao necessaria antes do downgrade."

**FA03 - Upgrade de Plano**
- **Condicao:** Novo plano tem limites maiores
- **Acao:** Sistema aplica novos limites imediatamente

### Excecoes

**EX01 - Email Invalido**
- **Condicao:** Novo email com formato incorreto
- **Acao:** Sistema exibe erro de validacao

**EX02 - Conflito de Edicao**
- **Condicao:** Dados alterados por outro usuario
- **Acao:** Sistema exibe alerta de conflito

### Pos-condicoes
- Dados do tenant atualizados
- Log de auditoria registrado com campos alterados

### Regras de Negocio Aplicaveis
- RN-006.4: Limites por plano

---

## UC05 - Ativar Tenant

### Descricao
Admin do cartorio ativa conta apos receber email de boas-vindas.

### Atores
- Admin do Cartorio (primeiro usuario)

### Pre-condicoes
- Tenant com status PENDING
- Link de ativacao valido (nao expirado)

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Clica no link do email | - |
| 2 | - | Valida token de ativacao |
| 3 | - | Exibe formulario de criacao de senha |
| 4 | Preenche nova senha | - |
| 5 | Confirma senha | - |
| 6 | Aceita termos de uso | - |
| 7 | Clica em "Ativar Conta" | - |
| 8 | - | Valida forca da senha |
| 9 | - | Cria usuario Admin do Tenant |
| 10 | - | Altera status do Tenant para ACTIVE |
| 11 | - | Exibe mensagem de sucesso |
| 12 | - | Redireciona para login |

### Campos do Formulario

| Campo | Tipo | Obrigatorio | Validacao |
|-------|------|-------------|-----------|
| Senha | Password | Sim | Min 8 caracteres, 1 maiuscula, 1 numero, 1 especial |
| Confirmar Senha | Password | Sim | Igual ao campo Senha |
| Aceitar Termos | Checkbox | Sim | Deve estar marcado |

### Fluxos Alternativos

**FA01 - Ver Termos**
- **Condicao:** Usuario clica em "Ver Termos de Uso"
- **Acao:** Sistema abre modal com termos completos

### Excecoes

**EX01 - Link Expirado**
- **Condicao:** Token de ativacao expirou (> 48h)
- **Acao:** Sistema exibe "Link expirado. Solicite reenvio ao suporte."

**EX02 - Tenant Ja Ativo**
- **Condicao:** Tenant ja foi ativado anteriormente
- **Acao:** Sistema exibe "Conta ja ativada. Faca login."

**EX03 - Senha Fraca**
- **Condicao:** Senha nao atende requisitos
- **Acao:** Sistema exibe requisitos nao atendidos

**EX04 - Senhas Nao Conferem**
- **Condicao:** Confirmacao diferente da senha
- **Acao:** Sistema exibe "As senhas nao conferem"

### Pos-condicoes
- Usuario Admin criado para o Tenant
- Tenant com status ACTIVE
- Usuario pode fazer login

### Regras de Negocio Aplicaveis
- Link de ativacao valido por 48 horas

---

## UC06 - Reenviar Email Ativacao

### Descricao
Super Admin reenvia email de ativacao para tenant pendente.

### Atores
- Super Admin

### Pre-condicoes
- Usuario logado como Super Admin
- Tenant com status PENDING

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Na visualizacao do tenant, clica "Reenviar Email" | - |
| 2 | - | Exibe confirmacao "Reenviar email para [email]?" |
| 3 | Confirma reenvio | - |
| 4 | - | Gera novo token de ativacao |
| 5 | - | Invalida token anterior |
| 6 | - | Envia novo email |
| 7 | - | Exibe mensagem "Email reenviado com sucesso" |

### Fluxos Alternativos

**FA01 - Alterar Email**
- **Condicao:** Super Admin clica em "Alterar Email"
- **Acao:** Sistema permite informar novo email antes do reenvio

**FA02 - Cancelar**
- **Condicao:** Super Admin cancela confirmacao
- **Acao:** Sistema retorna a visualizacao sem acao

### Excecoes

**EX01 - Tenant Ja Ativo**
- **Condicao:** Tenant foi ativado entre abrir tela e confirmar
- **Acao:** Sistema exibe "Tenant ja foi ativado"

**EX02 - Falha no Envio**
- **Condicao:** Servico de email indisponivel
- **Acao:** Sistema exibe erro e sugere tentar novamente

### Pos-condicoes
- Novo token de ativacao gerado
- Token anterior invalidado
- Email reenviado
- Log registrado

### Regras de Negocio Aplicaveis
- RN-006.3: Email enviado em ate 1 minuto

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | - | - | CN01-CN05 |
| UC02 | RN-006.1, RN-006.2, RN-006.3, RN-006.4 | UC01 | CN06-CN20 |
| UC03 | - | UC02 | CN21-CN25 |
| UC04 | RN-006.4 | UC02 | CN26-CN35 |
| UC05 | - | UC02 | CN36-CN45 |
| UC06 | RN-006.3 | UC02 | CN46-CN50 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
