# Casos de Uso - RF002

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF002 - Gestao de Competencias
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Listar Competencias | Admin visualiza competencias do cartorio |
| UC02 | Criar Competencia | Admin adiciona nova competencia ao cartorio |
| UC03 | Editar Competencia | Admin modifica configuracoes da competencia |
| UC04 | Ativar/Desativar Competencia | Admin altera status da competencia |
| UC05 | Configurar Competencia | Admin define parametros especificos |
| UC06 | Selecionar Competencia Ativa | Usuario alterna entre competencias |

---

## UC01 - Listar Competencias

### Descricao
Administrador visualiza lista de competencias configuradas no cartorio com seus status e configuracoes.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario logado com permissao de gestao de competencias
- Tenant ativo

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa menu "Configuracoes > Competencias" | - |
| 2 | - | Carrega competencias do tenant |
| 3 | - | Exibe lista com status e indicadores |

### Tipos de Competencias

| Codigo | Nome | Descricao |
|--------|------|-----------|
| NOTAS | Tabelionato de Notas | Escrituras, procuracoes, reconhecimentos |
| CIVIL | Registro Civil | Nascimentos, casamentos, obitos |
| RTD | Registro de Titulos e Documentos | Contratos, documentos diversos |
| PROTESTO | Protesto de Titulos | Titulos de credito, duplicatas |
| IMOVEIS | Registro de Imoveis | Matriculas, averbacoes, registros |

### Campos da Listagem

| Campo | Descricao |
|-------|-----------|
| Icone | Icone representativo da competencia |
| Nome | Nome da competencia |
| Codigo | Codigo identificador |
| Status | Ativo/Inativo |
| Livros | Quantidade de livros cadastrados |
| Ultimo Ato | Data do ultimo ato lavrado |
| Configurada | Indicador se configuracao esta completa |

### Indicadores Visuais

| Indicador | Condicao | Visual |
|-----------|----------|--------|
| Configurada | Todas as config obrigatorias preenchidas | Check verde |
| Pendente | Faltam configuracoes | Alerta amarelo |
| Ativa | Status ativo | Badge verde |
| Inativa | Status inativo | Badge cinza |

### Fluxos Alternativos

**FA01 - Sem Competencias**
- **Condicao:** Tenant recem-criado sem competencias
- **Acao:** Sistema exibe wizard de configuracao inicial

### Excecoes

**EX01 - Sem Permissao**
- **Condicao:** Usuario sem permissao de gestao
- **Acao:** Sistema redireciona com mensagem

### Pos-condicoes
- Lista exibida com dados atuais

### Regras de Negocio Aplicaveis
- RN-002.1: Competencias sao isoladas por tenant

---

## UC02 - Criar Competencia

### Descricao
Administrador adiciona nova competencia ao cartorio, selecionando tipo e configuracoes iniciais.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario logado com permissao de gestao de competencias
- Tenant ativo
- Tipo de competencia ainda nao existe no tenant

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Clica em "Adicionar Competencia" | - |
| 2 | - | Exibe tipos disponiveis (nao cadastrados) |
| 3 | Seleciona tipo de competencia | - |
| 4 | - | Exibe formulario de configuracao |
| 5 | Preenche configuracoes obrigatorias | - |
| 6 | Clica em "Salvar" | - |
| 7 | - | Valida dados |
| 8 | - | Cria competencia com status ATIVO |
| 9 | - | Exibe mensagem de sucesso |
| 10 | - | Redireciona para configuracao detalhada |

### Campos do Formulario (Variam por Tipo)

#### Campos Comuns

| Campo | Tipo | Obrigatorio | Validacao |
|-------|------|-------------|-----------|
| Tipo | Select | Sim | Tipos nao cadastrados |
| Nome Personalizado | Texto | Nao | Max 100 caracteres |
| Codigo Interno | Texto | Nao | Max 20 caracteres |
| Responsavel | Select | Sim | Usuarios do tenant |
| Observacoes | Textarea | Nao | Max 500 caracteres |

#### Campos Especificos - NOTAS

| Campo | Tipo | Obrigatorio |
|-------|------|-------------|
| Numero do Tabelionato | Texto | Sim |
| Comarca | Texto | Sim |
| Circunscricao | Texto | Nao |

#### Campos Especificos - CIVIL

| Campo | Tipo | Obrigatorio |
|-------|------|-------------|
| Numero RCPN | Texto | Sim |
| Circunscricao | Texto | Sim |
| Subdistrito | Texto | Nao |

#### Campos Especificos - IMOVEIS

| Campo | Tipo | Obrigatorio |
|-------|------|-------------|
| Numero do RI | Texto | Sim |
| Circunscricao | Texto | Sim |
| Comarca | Texto | Sim |

### Fluxos Alternativos

**FA01 - Cancelar**
- **Condicao:** Admin clica em "Cancelar"
- **Acao:** Sistema retorna a lista sem criar

**FA02 - Todas Competencias Cadastradas**
- **Condicao:** Tenant ja possui todas as 5 competencias
- **Acao:** Botao "Adicionar" desabilitado, tooltip explica

### Excecoes

**EX01 - Competencia Ja Existe**
- **Condicao:** Tipo selecionado ja cadastrado (race condition)
- **Acao:** Sistema exibe "Esta competencia ja existe no cartorio"

**EX02 - Dados Invalidos**
- **Condicao:** Campos obrigatorios nao preenchidos
- **Acao:** Sistema destaca campos com erro

### Pos-condicoes
- Competencia criada e ativa
- Responsavel notificado por email
- Log de auditoria registrado

### Regras de Negocio Aplicaveis
- RN-002.1: Cada tipo de competencia unico por tenant
- RN-002.2: Configuracoes obrigatorias por tipo

---

## UC03 - Editar Competencia

### Descricao
Administrador modifica configuracoes de uma competencia existente.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario logado com permissao de gestao de competencias
- Competencia existe no tenant

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Seleciona competencia na lista | - |
| 2 | Clica em "Editar" | - |
| 3 | - | Carrega dados da competencia |
| 4 | - | Exibe formulario preenchido |
| 5 | Modifica campos desejados | - |
| 6 | Clica em "Salvar" | - |
| 7 | - | Valida dados |
| 8 | - | Atualiza competencia |
| 9 | - | Exibe mensagem de sucesso |

### Campos Editaveis

| Campo | Editavel | Observacao |
|-------|----------|------------|
| Tipo | Nao | Tipo e fixo apos criacao |
| Nome Personalizado | Sim | - |
| Codigo Interno | Sim | - |
| Responsavel | Sim | - |
| Campos Especificos | Sim | Numero, Comarca, etc. |
| Observacoes | Sim | - |

### Fluxos Alternativos

**FA01 - Cancelar**
- **Condicao:** Admin clica em "Cancelar"
- **Acao:** Sistema descarta alteracoes

### Excecoes

**EX01 - Competencia Nao Encontrada**
- **Condicao:** Competencia excluida por outro usuario
- **Acao:** Sistema exibe erro e atualiza lista

### Pos-condicoes
- Competencia atualizada
- Log de auditoria registrado

### Regras de Negocio Aplicaveis
- RN-002.2: Validacoes especificas por tipo

---

## UC04 - Ativar/Desativar Competencia

### Descricao
Administrador altera status de uma competencia, podendo desativa-la temporariamente.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario logado com permissao de gestao de competencias
- Competencia existe no tenant
- Tenant possui ao menos uma competencia ativa alem desta

### Fluxo Principal - Desativar

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Seleciona competencia ativa | - |
| 2 | Clica em "Desativar" | - |
| 3 | - | Exibe confirmacao com impacto |
| 4 | - | Lista usuarios que perderao acesso |
| 5 | Confirma desativacao | - |
| 6 | - | Altera status para INATIVO |
| 7 | - | Remove acesso de usuarios |
| 8 | - | Exibe mensagem de sucesso |

### Fluxo Principal - Ativar

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Seleciona competencia inativa | - |
| 2 | Clica em "Ativar" | - |
| 3 | - | Verifica configuracoes completas |
| 4 | - | Altera status para ATIVO |
| 5 | - | Exibe mensagem de sucesso |

### Impacto da Desativacao

| Item | Comportamento |
|------|---------------|
| Novos atos | Bloqueados |
| Consulta de atos existentes | Permitida |
| Usuarios | Perdem acesso a competencia |
| Livros | Ficam inacessiveis |
| Relatorios | Excluem competencia inativa |

### Fluxos Alternativos

**FA01 - Cancelar**
- **Condicao:** Admin cancela confirmacao
- **Acao:** Sistema mantem status atual

### Excecoes

**EX01 - Ultima Competencia**
- **Condicao:** Tentativa de desativar unica competencia ativa
- **Acao:** Sistema exibe "Cartorio deve ter ao menos uma competencia ativa"

**EX02 - Configuracao Incompleta**
- **Condicao:** Tentativa de ativar competencia nao configurada
- **Acao:** Sistema exibe "Complete a configuracao antes de ativar"

### Pos-condicoes
- Status alterado
- Acessos atualizados
- Log de auditoria registrado

### Regras de Negocio Aplicaveis
- RN-002.3: Pelo menos uma competencia ativa

---

## UC05 - Configurar Competencia

### Descricao
Administrador define parametros especificos da competencia como numeracao, series e modelos.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario logado com permissao de gestao de competencias
- Competencia existe e esta ativa

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Seleciona competencia | - |
| 2 | Clica em "Configurar" | - |
| 3 | - | Exibe tela de configuracao com abas |
| 4 | Navega entre abas | Sistema exibe conteudo de cada aba |
| 5 | Configura parametros | - |
| 6 | Clica em "Salvar" | - |
| 7 | - | Valida e salva configuracoes |

### Abas de Configuracao

#### Aba: Geral

| Campo | Tipo | Descricao |
|-------|------|-----------|
| Nome Exibicao | Texto | Nome para exibir na interface |
| Responsavel | Select | Usuario responsavel |
| Email Notificacoes | Email | Email para alertas |
| Cor do Tema | Color Picker | Cor para identificacao visual |

#### Aba: Numeracao

| Campo | Tipo | Descricao |
|-------|------|-----------|
| Formato | Select | Manual, Sequencial, Por Livro |
| Proximo Numero | Numero | Proximo numero a ser usado |
| Prefixo | Texto | Prefixo do numero |
| Sufixo | Texto | Sufixo do numero |
| Zerar Anualmente | Checkbox | Reinicia numeracao no ano |

#### Aba: Series (Livros)

| Campo | Tipo | Descricao |
|-------|------|-----------|
| Series Padrao | Lista | Series pre-configuradas |
| Permitir Novas | Checkbox | Usuario pode criar series |
| Formato Nome | Texto | Padrao de nome da serie |

#### Aba: Modelos

| Campo | Tipo | Descricao |
|-------|------|-----------|
| Modelos de Ato | Lista | Templates para lavratura |
| Modelo Padrao | Select | Modelo default |

#### Aba: Integracao

| Campo | Tipo | Descricao |
|-------|------|-----------|
| API Habilitada | Checkbox | Permite acesso via API |
| Webhook URL | URL | Endpoint para eventos |
| Chave API | Texto (readonly) | Chave de integracao |

### Fluxos Alternativos

**FA01 - Importar Configuracao**
- **Condicao:** Admin clica em "Importar"
- **Acao:** Sistema permite importar config de outro tenant/template

**FA02 - Restaurar Padrao**
- **Condicao:** Admin clica em "Restaurar Padrao"
- **Acao:** Sistema reseta para valores default

### Excecoes

**EX01 - Validacao de Numeracao**
- **Condicao:** Proximo numero menor que ultimo usado
- **Acao:** Sistema exibe erro "Numero invalido, menor que ultimo utilizado"

### Pos-condicoes
- Configuracoes salvas
- Competencia pronta para uso (se completa)
- Log de auditoria registrado

### Regras de Negocio Aplicaveis
- RN-002.2: Configuracoes especificas por tipo

---

## UC06 - Selecionar Competencia Ativa

### Descricao
Usuario alterna entre competencias para trabalhar em contexto especifico.

### Atores
- Usuario Autenticado

### Pre-condicoes
- Usuario logado com acesso a multiplas competencias
- Pelo menos uma competencia ativa

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Clica no seletor de competencia (header) | - |
| 2 | - | Exibe dropdown com competencias disponiveis |
| 3 | Seleciona competencia desejada | - |
| 4 | - | Atualiza contexto da sessao |
| 5 | - | Recarrega dashboard da competencia |
| 6 | - | Atualiza menu lateral conforme permissoes |

### Exibicao do Seletor

```
[Icone NOTAS] Tabelionato de Notas  [v]
                    |
                    +-- [Icone NOTAS] Tabelionato de Notas
                    +-- [Icone CIVIL] Registro Civil
                    +-- [Icone RTD] Registro de TD
```

### Comportamento do Contexto

| Elemento | Comportamento |
|----------|---------------|
| Dashboard | Exibe metricas da competencia selecionada |
| Menu | Filtra opcoes conforme permissoes na competencia |
| Listagens | Filtram automaticamente pela competencia |
| Criacao | Novos registros vinculados a competencia |
| Busca | Escopo da busca na competencia |

### Fluxos Alternativos

**FA01 - Visao Consolidada**
- **Condicao:** Usuario clica em "Todas as Competencias"
- **Acao:** Dashboard exibe visao consolidada (se usuario tem permissao)

**FA02 - Competencia Unica**
- **Condicao:** Usuario tem acesso a apenas uma competencia
- **Acao:** Seletor nao e exibido, competencia fixa

### Excecoes

**EX01 - Sem Acesso**
- **Condicao:** Usuario perdeu acesso a competencia selecionada
- **Acao:** Sistema redireciona para primeira competencia disponivel

**EX02 - Competencia Desativada**
- **Condicao:** Competencia foi desativada durante sessao
- **Acao:** Sistema notifica e redireciona

### Pos-condicoes
- Contexto de trabalho alterado
- Interface atualizada para competencia

### Regras de Negocio Aplicaveis
- RN-003.1: Usuario ve apenas competencias com permissao

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-002.1 | - | CN01-CN05 |
| UC02 | RN-002.1, RN-002.2 | - | CN06-CN15 |
| UC03 | RN-002.2 | UC02 | CN16-CN22 |
| UC04 | RN-002.3 | UC02 | CN23-CN30 |
| UC05 | RN-002.2 | UC02 | CN31-CN45 |
| UC06 | RN-003.1 | UC02, UC05 | CN46-CN55 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
