# Cenarios de Teste - RF###

**Versao:** 1.0
**Data:** YYYY-MM-DD
**RF Relacionado:** [RF### - Nome do Requisito]
**UC Relacionado:** UC-RF###

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Caminho Feliz) | X | CN01-CN09 |
| Negativos (Validacoes) | X | CN10-CN19 |
| Borda (Limites) | X | CN20-CN29 |
| Seguranca | X | CN30-CN39 |
| Integracao | X | CN40-CN49 |
| Performance | X | CN50-CN59 |
| **TOTAL** | **XX** | - |

---

## Cenarios Positivos (Caminho Feliz)

### CN01 - Criar [entidade] com dados validos

| Campo | Valor |
|-------|-------|
| **ID** | CN01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario logado com permissao de criacao
- **Dados de Entrada:** [Campo1]="Valor valido", [Campo2]="valor@email.com"
- **Acao:** Submeter formulario de criacao
- **Resultado Esperado:**
  - Registro criado com sucesso
  - Mensagem "Registro criado com sucesso" exibida
  - Redirecionamento para listagem
  - Registro aparece na listagem

---

### CN02 - Listar [entidades] existentes

| Campo | Valor |
|-------|-------|
| **ID** | CN02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Existem 10 registros cadastrados no tenant
- **Dados de Entrada:** N/A
- **Acao:** Acessar tela de listagem
- **Resultado Esperado:**
  - Lista exibida com 10 registros
  - Paginacao funcionando
  - Colunas corretas exibidas

---

### CN03 - Editar [entidade] existente

| Campo | Valor |
|-------|-------|
| **ID** | CN03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Registro existe no sistema
- **Dados de Entrada:** [Campo1]="Novo valor"
- **Acao:** Alterar campo e salvar
- **Resultado Esperado:**
  - Registro atualizado
  - Mensagem de sucesso exibida
  - Dados alterados refletidos na visualizacao

---

### CN04 - Visualizar detalhes de [entidade]

| Campo | Valor |
|-------|-------|
| **ID** | CN04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Media |

- **Pre-condicao:** Registro existe no sistema
- **Dados de Entrada:** ID do registro
- **Acao:** Clicar para visualizar detalhes
- **Resultado Esperado:**
  - Tela de detalhes exibida
  - Todos os campos visiveis (somente leitura)
  - Informacoes de auditoria visiveis

---

### CN05 - Inativar [entidade]

| Campo | Valor |
|-------|-------|
| **ID** | CN05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Alta |

- **Pre-condicao:** Registro ativo existe no sistema
- **Dados de Entrada:** ID do registro
- **Acao:** Confirmar inativacao
- **Resultado Esperado:**
  - Registro marcado como inativo
  - Registro nao aparece na listagem padrao
  - Mensagem de sucesso exibida

---

## Cenarios Negativos (Validacoes)

### CN10 - Criar sem campos obrigatorios

| Campo | Valor |
|-------|-------|
| **ID** | CN10 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario logado com permissao
- **Dados de Entrada:** [Campo1]="" (vazio)
- **Acao:** Tentar submeter formulario
- **Resultado Esperado:**
  - Formulario NAO submetido
  - Mensagem de erro "[Campo1] e obrigatorio"
  - Campo destacado em vermelho

---

### CN11 - Criar com email invalido

| Campo | Valor |
|-------|-------|
| **ID** | CN11 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario logado com permissao
- **Dados de Entrada:** Email="email_invalido"
- **Acao:** Tentar submeter formulario
- **Resultado Esperado:**
  - Formulario NAO submetido
  - Mensagem de erro "Email invalido"

---

### CN12 - Criar registro duplicado

| Campo | Valor |
|-------|-------|
| **ID** | CN12 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Ja existe registro com [campo_unico]="Valor Existente"
- **Dados de Entrada:** [campo_unico]="Valor Existente"
- **Acao:** Tentar criar novo registro
- **Resultado Esperado:**
  - Registro NAO criado
  - Mensagem "Ja existe [entidade] com este [campo]"

---

### CN13 - Editar para valor duplicado

| Campo | Valor |
|-------|-------|
| **ID** | CN13 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Existem 2 registros, um com [campo]="A" e outro com [campo]="B"
- **Dados de Entrada:** Editar registro B para [campo]="A"
- **Acao:** Tentar salvar
- **Resultado Esperado:**
  - Edicao NAO salva
  - Mensagem de erro de duplicidade

---

### CN14 - Inativar registro com dependencias

| Campo | Valor |
|-------|-------|
| **ID** | CN14 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Alta |

- **Pre-condicao:** Registro possui [dependencias] vinculadas ativas
- **Dados de Entrada:** ID do registro
- **Acao:** Tentar inativar
- **Resultado Esperado:**
  - Inativacao NAO realizada
  - Mensagem "Nao e possivel inativar. Existem [X] [dependencias] vinculadas"

---

## Cenarios de Borda (Limites)

### CN20 - Campo com tamanho maximo permitido

| Campo | Valor |
|-------|-------|
| **ID** | CN20 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario logado
- **Dados de Entrada:** [Campo1] com 200 caracteres (limite maximo)
- **Acao:** Submeter formulario
- **Resultado Esperado:**
  - Registro criado com sucesso
  - Valor armazenado integralmente

---

### CN21 - Campo excedendo tamanho maximo

| Campo | Valor |
|-------|-------|
| **ID** | CN21 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario logado
- **Dados de Entrada:** [Campo1] com 201 caracteres
- **Acao:** Tentar submeter formulario
- **Resultado Esperado:**
  - Formulario NAO submetido
  - Mensagem "[Campo1] nao pode exceder 200 caracteres"

---

### CN22 - Valor numerico no limite minimo

| Campo | Valor |
|-------|-------|
| **ID** | CN22 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Usuario logado
- **Dados de Entrada:** [Campo_numerico]=0 (limite minimo)
- **Acao:** Submeter formulario
- **Resultado Esperado:**
  - Registro criado com sucesso

---

### CN23 - Valor numerico abaixo do limite

| Campo | Valor |
|-------|-------|
| **ID** | CN23 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Usuario logado
- **Dados de Entrada:** [Campo_numerico]=-1
- **Acao:** Tentar submeter formulario
- **Resultado Esperado:**
  - Formulario NAO submetido
  - Mensagem "Valor deve ser maior ou igual a 0"

---

## Cenarios de Seguranca

### CN30 - Acesso sem autenticacao

| Campo | Valor |
|-------|-------|
| **ID** | CN30 |
| **Categoria** | Seguranca |
| **UC Relacionado** | Todos |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario NAO esta logado
- **Dados de Entrada:** URL direta da funcionalidade
- **Acao:** Tentar acessar URL diretamente
- **Resultado Esperado:**
  - Redirecionamento para tela de login
  - HTTP 401 na API

---

### CN31 - Acesso sem permissao de criacao

| Campo | Valor |
|-------|-------|
| **ID** | CN31 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario logado SEM permissao de criacao
- **Dados de Entrada:** Tentativa de criar registro
- **Acao:** Tentar acessar tela de criacao
- **Resultado Esperado:**
  - Botao "Novo" NAO visivel OU
  - Mensagem "Acesso negado" OU
  - HTTP 403 na API

---

### CN32 - Acesso a dados de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN32 |
| **Categoria** | Seguranca |
| **UC Relacionado** | Todos |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A logado
- **Dados de Entrada:** ID de registro do Tenant B
- **Acao:** Tentar acessar/editar/excluir registro
- **Resultado Esperado:**
  - Registro NAO acessivel
  - HTTP 404 (nao encontrado) ou HTTP 403 (proibido)
  - NUNCA retornar dados do outro tenant

---

### CN33 - Tentativa de SQL Injection

| Campo | Valor |
|-------|-------|
| **ID** | CN33 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01, UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario logado
- **Dados de Entrada:** [Campo1]="'; DROP TABLE users; --"
- **Acao:** Submeter formulario ou busca
- **Resultado Esperado:**
  - Valor tratado como texto literal
  - Nenhuma alteracao indevida no banco
  - Sistema continua funcionando

---

### CN34 - Tentativa de XSS

| Campo | Valor |
|-------|-------|
| **ID** | CN34 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario logado
- **Dados de Entrada:** [Campo1]="<script>alert('XSS')</script>"
- **Acao:** Criar registro e visualizar na listagem
- **Resultado Esperado:**
  - Script NAO executado
  - Valor exibido como texto (escaped)

---

## Cenarios de Integracao

### CN40 - Criacao dispara evento/webhook

| Campo | Valor |
|-------|-------|
| **ID** | CN40 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Webhook configurado para evento de criacao
- **Dados de Entrada:** Dados validos para criacao
- **Acao:** Criar registro
- **Resultado Esperado:**
  - Registro criado
  - Evento "[entidade].created" emitido
  - Webhook recebe notificacao

---

### CN41 - Integracao com servico externo [Nome]

| Campo | Valor |
|-------|-------|
| **ID** | CN41 |
| **Categoria** | Integracao |
| **UC Relacionado** | [UC##] |
| **Prioridade** | [Alta/Media/Baixa] |

- **Pre-condicao:** [Pre-condicoes da integracao]
- **Dados de Entrada:** [Dados necessarios]
- **Acao:** [Acao que dispara integracao]
- **Resultado Esperado:**
  - [Resultado esperado da integracao]

---

## Cenarios de Performance (Opcional)

### CN50 - Listagem com grande volume de dados

| Campo | Valor |
|-------|-------|
| **ID** | CN50 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** 10.000+ registros no tenant
- **Dados de Entrada:** N/A
- **Acao:** Carregar listagem
- **Resultado Esperado:**
  - Pagina carrega em menos de 3 segundos
  - Paginacao funciona corretamente
  - Sem timeout

---

### CN51 - Busca em grande volume

| Campo | Valor |
|-------|-------|
| **ID** | CN51 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** 10.000+ registros no tenant
- **Dados de Entrada:** Termo de busca
- **Acao:** Executar busca
- **Resultado Esperado:**
  - Resultados retornados em menos de 2 segundos
  - Resultados corretos

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | YYYY-MM-DD | [Nome] | Versao inicial |
