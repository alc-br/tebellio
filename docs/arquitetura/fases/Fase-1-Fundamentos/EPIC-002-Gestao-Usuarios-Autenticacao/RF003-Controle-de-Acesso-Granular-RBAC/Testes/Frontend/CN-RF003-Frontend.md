# Cenarios de Teste Frontend - RF003

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF003 - Controle de Acesso Granular (RBAC)
**UC Relacionado:** UC-RF003
**Tipo:** Frontend (Componentes/UI)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Estados Visuais) | 12 | CN-FE-01 a CN-FE-12 |
| Negativos (Erros de UI) | 8 | CN-FE-13 a CN-FE-20 |
| Borda (Comportamento Limite) | 5 | CN-FE-21 a CN-FE-25 |
| Acessibilidade | 3 | CN-FE-26 a CN-FE-28 |
| Performance Visual | 2 | CN-FE-29, CN-FE-30 |
| **TOTAL** | **30** | - |

---

## Principio de Separacao

> **Frontend testa a INTERFACE e comportamento visual.**
> As validacoes de regra de negocio e seguranca sao testadas no Backend.
> Aqui testamos: como a tela REAGE as respostas da API (mockadas).

---

## UC01, UC02, UC03, UC04 - Tela de Gestao de Perfis

### Cenarios Positivos (Estados Visuais)

#### CN-FE-01 - Exibicao inicial da listagem de perfis

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario admin acessou tela de perfis
- **Dados de Entrada:** N/A
- **Acao:** Renderizar componente RolesListPage
- **Resultado Esperado:**
  - Titulo "Gestao de Perfis" visivel
  - Botao "Novo Perfil" habilitado
  - Campo de busca visivel
  - Tabela com colunas: Nome, Descricao, Usuarios, Sistema, Status, Acoes
  - Loading skeleton enquanto carrega dados
  - Apos carregar: lista com 7 perfis (5 padrao + 2 custom)

---

#### CN-FE-02 - Exibicao de badges de perfil de sistema

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Lista de perfis carregada
- **Dados de Entrada:** Mock com is_system=true
- **Acao:** Renderizar perfis
- **Resultado Esperado:**
  - Perfil "Administrador" possui badge "Sistema" em azul
  - Perfil "Escrevente" possui badge "Sistema"
  - Perfis customizados NAO possuem badge
  - Badge possui tooltip "Perfil padrao do sistema"

---

#### CN-FE-03 - Filtro de busca de perfis

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 - FA01 |
| **Prioridade** | Media |

- **Pre-condicao:** Lista de perfis exibida
- **Dados de Entrada:** Digitacao "Escrevente" no campo de busca
- **Acao:** Digitar e aguardar debounce (300ms)
- **Resultado Esperado:**
  - Lista filtrada exibe apenas perfis com "Escrevente"
  - Contador "1 perfil encontrado" atualizado
  - Botao "Limpar filtro" aparece
  - Loading durante busca

---

#### CN-FE-04 - Modal de criacao de perfil

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario clicou em "Novo Perfil"
- **Dados de Entrada:** Click no botao
- **Acao:** Abrir modal
- **Resultado Esperado:**
  - Modal "Novo Perfil" aparece
  - Campo "Nome" vazio e com foco
  - Campo "Descricao" vazio
  - Secao "Permissoes" com checkboxes agrupados por modulo
  - Todos os checkboxes desmarcados
  - Botao "Salvar" desabilitado (validacao)
  - Botao "Cancelar" habilitado

---

#### CN-FE-05 - Agrupamento de permissoes por modulo

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Modal de criacao aberto
- **Dados de Entrada:** Lista de permissoes mockada
- **Acao:** Renderizar permissoes
- **Resultado Esperado:**
  - Permissoes agrupadas em accordions por modulo
  - Modulos: Livros, Atos, Documentos, Usuarios, Configuracoes
  - Cada modulo possui checkbox "Selecionar todos"
  - Permissoes identadas dentro de cada modulo
  - Checkbox com label descritivo
  - Ao selecionar "Selecionar todos", marca todas do modulo

---

#### CN-FE-06 - Validacao em tempo real do formulario

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Modal de criacao aberto
- **Dados de Entrada:** Digitacao no campo nome
- **Acao:** Preencher formulario
- **Resultado Esperado:**
  - Nome vazio: borda vermelha, mensagem "Campo obrigatorio"
  - Nome com 3+ caracteres: borda verde
  - Nenhuma permissao: mensagem "Selecione ao menos uma permissao"
  - Ao menos 1 permissao: mensagem desaparece
  - Botao "Salvar" habilitado quando tudo valido

---

#### CN-FE-07 - Estado de loading ao salvar perfil

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-07 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Formulario preenchido corretamente
- **Dados de Entrada:** Click em "Salvar"
- **Acao:** Submeter formulario
- **Resultado Esperado:**
  - Botao "Salvar" fica desabilitado
  - Spinner aparece no botao
  - Texto muda para "Salvando..."
  - Campos do formulario desabilitados
  - Modal nao pode ser fechado

---

#### CN-FE-08 - Feedback de sucesso apos criacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-08 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** API mockada retorna 201 Created
- **Dados de Entrada:** Response mock com novo perfil
- **Acao:** Processar resposta de sucesso
- **Resultado Esperado:**
  - Toast verde "Perfil criado com sucesso!"
  - Modal fecha automaticamente
  - Lista de perfis atualizada (novo perfil aparece)
  - Novo perfil destacado com animacao fade-in

---

#### CN-FE-09 - Modal de edicao de perfil

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-09 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario clicou em "Editar" em um perfil
- **Dados de Entrada:** Mock com dados do perfil
- **Acao:** Abrir modal de edicao
- **Resultado Esperado:**
  - Modal "Editar Perfil: [Nome]" aparece
  - Campos preenchidos com dados atuais
  - Permissoes atuais marcadas
  - Se perfil tem usuarios: alerta amarelo exibido
  - Alerta: "Este perfil possui 3 usuarios. Alteracoes serao aplicadas imediatamente."

---

#### CN-FE-10 - Bloqueio de edicao de perfil de sistema

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-10 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario clicou em "Editar" no perfil "Administrador"
- **Dados de Entrada:** Mock com is_system=true
- **Acao:** Tentar abrir modal
- **Resultado Esperado:**
  - Modal NAO abre
  - Toast amarelo aparece
  - Mensagem "Perfil de sistema nao pode ser alterado"
  - OU botao "Editar" desabilitado com tooltip explicativo

---

#### CN-FE-11 - Confirmacao de exclusao de perfil

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-11 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario clicou em "Excluir" em perfil sem usuarios
- **Dados de Entrada:** Click no botao
- **Acao:** Abrir dialogo de confirmacao
- **Resultado Esperado:**
  - Modal de confirmacao aparece
  - Titulo "Excluir Perfil?"
  - Mensagem "Tem certeza que deseja excluir o perfil [Nome]? Esta acao nao pode ser desfeita."
  - Botao "Cancelar" em cinza
  - Botao "Excluir" em vermelho
  - Focus no botao "Cancelar" (seguranca)

---

#### CN-FE-12 - Indicadores visuais de quantidade de usuarios

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-12 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Lista de perfis carregada
- **Dados de Entrada:** Mock com usuarios_count
- **Acao:** Renderizar coluna "Usuarios"
- **Resultado Esperado:**
  - Perfil com 0 usuarios: badge cinza "0"
  - Perfil com 1-5 usuarios: badge verde com numero
  - Perfil com 6+ usuarios: badge azul com numero
  - Badge clicavel abre tooltip com lista de usuarios

---

### Cenarios Negativos (Erros de UI)

#### CN-FE-13 - Exibicao de erro ao carregar perfis

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-13 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** API mockada retorna 500
- **Dados de Entrada:** Erro na API
- **Acao:** Processar erro
- **Resultado Esperado:**
  - Lista vazia com mensagem de erro
  - Icone de erro visivel
  - Mensagem "Erro ao carregar perfis"
  - Botao "Tentar novamente" habilitado
  - Ao clicar, faz nova requisicao

---

#### CN-FE-14 - Erro ao criar perfil com nome duplicado

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-14 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** API mockada retorna 409 Conflict
- **Dados de Entrada:** Response com erro de duplicacao
- **Acao:** Processar erro
- **Resultado Esperado:**
  - Modal permanece aberto
  - Botao "Salvar" volta a ficar habilitado
  - Campo "Nome" com borda vermelha
  - Mensagem de erro embaixo do campo: "Ja existe perfil com este nome"
  - Toast vermelho opcional

---

#### CN-FE-15 - Erro ao salvar perfil sem permissoes

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-15 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Formulario preenchido sem selecionar permissoes
- **Dados de Entrada:** Tentativa de submissao
- **Acao:** Click em "Salvar"
- **Resultado Esperado:**
  - Validacao client-side impede submissao
  - Mensagem "Selecione ao menos uma permissao" em vermelho
  - Secao de permissoes destacada
  - Scroll automatico para a secao
  - Botao "Salvar" permanece desabilitado

---

#### CN-FE-16 - Erro ao tentar excluir perfil em uso

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-16 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 - EX02 |
| **Prioridade** | Alta |

- **Pre-condicao:** API mockada retorna 409 (perfil em uso)
- **Dados de Entrada:** Response com usuarios_count=3
- **Acao:** Processar erro
- **Resultado Esperado:**
  - Modal de confirmacao fecha
  - Toast vermelho aparece
  - Mensagem "Perfil possui 3 usuarios vinculados"
  - Link "Ver usuarios" que abre modal com lista
  - Perfil permanece na lista

---

#### CN-FE-17 - Sem permissao para acessar tela

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-17 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario sem permissao acessa /roles
- **Dados de Entrada:** API retorna 403
- **Acao:** Processar erro
- **Resultado Esperado:**
  - Tela vazia com mensagem de erro
  - Icone de cadeado
  - Mensagem "Voce nao tem permissao para acessar esta pagina"
  - Botao "Voltar ao Dashboard"
  - NAO exibe estrutura da pagina

---

#### CN-FE-18 - Estado vazio quando nao ha perfis customizados

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-18 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Tenant novo com apenas perfis padrao
- **Dados de Entrada:** Mock com 5 perfis (todos is_system=true)
- **Acao:** Renderizar lista
- **Resultado Esperado:**
  - Lista exibe os 5 perfis padrao
  - Mensagem informativa "Voce ainda nao criou perfis customizados"
  - Botao "Criar Primeiro Perfil" destacado
  - Perfis padrao exibidos normalmente

---

#### CN-FE-19 - Timeout de requisicao

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-19 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Requisicao demora mais de 30 segundos
- **Dados de Entrada:** Timeout simulado
- **Acao:** Processar timeout
- **Resultado Esperado:**
  - Loading cancelado
  - Mensagem "A requisicao demorou muito"
  - Botao "Tentar novamente"
  - Timeout configuravel (30s)

---

#### CN-FE-20 - Erro de validacao de permissao invalida

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-20 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** API retorna 400 (permissao invalida)
- **Dados de Entrada:** Response com erro de validacao
- **Acao:** Processar erro
- **Resultado Esperado:**
  - Modal permanece aberto
  - Toast vermelho com mensagem da API
  - Permissao invalida desmarcada
  - Formulario volta ao estado editavel

---

## UC05 - Tela de Atribuicao de Perfis

### Cenarios Positivos

#### CN-FE-21 - Secao de perfis no cadastro de usuario

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-21 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Critica |

- **Pre-condicao:** Admin editando usuario
- **Dados de Entrada:** Mock com competencias do tenant
- **Acao:** Renderizar secao "Perfis e Competencias"
- **Resultado Esperado:**
  - Secao "Perfis e Competencias" visivel
  - Lista de competencias: NOTAS, CIVIL, RTD, PROTESTO, IMOVEIS
  - Para cada competencia: dropdown de perfis
  - Dropdown com opcao "Sem acesso"
  - Botao "Aplicar em todas" visivel
  - Indicador visual de qual competencia tem perfil

---

#### CN-FE-22 - Selecao de perfis diferentes por competencia

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-22 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Alta |

- **Pre-condicao:** Secao de perfis renderizada
- **Dados de Entrada:** Selecao de perfis
- **Acao:** Selecionar perfis diferentes
- **Resultado Esperado:**
  - NOTAS: Escrevente selecionado
  - CIVIL: Atendente selecionado
  - RTD: Consulta selecionado
  - Competencias sem perfil: "Sem acesso" em cinza
  - Badge verde nas competencias com perfil
  - Resumo "Acesso a 3 de 5 competencias"

---

#### CN-FE-23 - Funcao "Aplicar em todas" competencias

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-23 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 - FA01 |
| **Prioridade** | Media |

- **Pre-condicao:** Perfil selecionado em NOTAS
- **Dados de Entrada:** Click em "Aplicar em todas"
- **Acao:** Replicar perfil
- **Resultado Esperado:**
  - Todas as competencias recebem o mesmo perfil
  - Dropdowns atualizados visualmente
  - Badges verdes em todas
  - Resumo "Acesso a 5 de 5 competencias"
  - Botao muda para "Limpar todos"

---

### Cenarios Negativos

#### CN-FE-24 - Validacao de pelo menos uma competencia

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-24 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC05 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Tentativa de salvar sem nenhuma competencia
- **Dados de Entrada:** Todas as competencias em "Sem acesso"
- **Acao:** Click em "Salvar"
- **Resultado Esperado:**
  - Validacao client-side impede submissao
  - Mensagem "Usuario deve ter perfil em pelo menos uma competencia"
  - Secao de perfis destacada em vermelho
  - Scroll para a secao
  - Botao "Salvar" desabilitado

---

#### CN-FE-25 - Bloqueio de auto-rebaixamento

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-25 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC05 - EX02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Admin editando o proprio perfil
- **Dados de Entrada:** Tentativa de remover perfil Admin
- **Acao:** Tentar mudar perfil
- **Resultado Esperado:**
  - Dropdown de perfil Admin desabilitado
  - Tooltip "Voce nao pode alterar seu proprio perfil"
  - Icone de cadeado no dropdown
  - Outros campos editaveis normalmente

---

## UC07 - Visualizar Minhas Permissoes

### Cenarios Positivos

#### CN-FE-26 - Tela de visualizacao de permissoes

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-26 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC07 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario acessou "Meu Perfil > Permissoes"
- **Dados de Entrada:** Mock com permissoes por competencia
- **Acao:** Renderizar tela
- **Resultado Esperado:**
  - Titulo "Minhas Permissoes"
  - Competencias em accordions
  - Para cada competencia: nome do perfil
  - Lista de permissoes com checkboxes (read-only)
  - Permissoes concedidas: check verde
  - Permissoes negadas: X vermelho
  - Botao "Exportar PDF" (opcional)

---

## Acessibilidade

#### CN-FE-27 - Navegacao por teclado

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-27 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC01, UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Tela de perfis carregada
- **Dados de Entrada:** Navegacao por Tab
- **Acao:** Navegar com teclado
- **Resultado Esperado:**
  - Tab percorre todos os elementos interativos
  - Focus visivel em todos os elementos
  - Enter abre modal/submete formulario
  - Escape fecha modais
  - Setas navegam em dropdowns
  - Ordem de navegacao logica

---

#### CN-FE-28 - Leitores de tela (ARIA)

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-28 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC01, UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Leitor de tela ativo
- **Dados de Entrada:** N/A
- **Acao:** Navegar com leitor de tela
- **Resultado Esperado:**
  - Titulo da pagina anunciado
  - Botoes com aria-label descritivo
  - Tabela com headers associados
  - Modais com aria-labelledby
  - Estados de loading anunciados
  - Mensagens de erro anunciadas (aria-live)

---

## Performance Visual

#### CN-FE-29 - Paginacao de grande volume de perfis

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-29 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Tenant com 100+ perfis
- **Dados de Entrada:** Mock com 100 perfis
- **Acao:** Renderizar lista
- **Resultado Esperado:**
  - Apenas 20 perfis por pagina
  - Controles de paginacao visiveis
  - Mudanca de pagina sem lag
  - Total de perfis exibido
  - Scroll suave

---

#### CN-FE-30 - Virtualizacao de lista de permissoes

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-30 |
| **Categoria** | Performance |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Modal com 50+ permissoes
- **Dados de Entrada:** Mock com muitas permissoes
- **Acao:** Renderizar lista
- **Resultado Esperado:**
  - Lista renderiza rapidamente
  - Scroll suave
  - Apenas permissoes visiveis renderizadas (virtualizacao)
  - Nenhum travamento

---

## Matriz de Rastreabilidade

| Caso de Uso | Cenarios | Prioridade |
|-------------|----------|------------|
| UC01 | CN-FE-01 a CN-FE-03, CN-FE-13 | Critica |
| UC02 | CN-FE-04 a CN-FE-08, CN-FE-14, CN-FE-15 | Critica |
| UC03 | CN-FE-09, CN-FE-10 | Critica |
| UC04 | CN-FE-11, CN-FE-16 | Alta |
| UC05 | CN-FE-21 a CN-FE-25 | Critica |
| UC07 | CN-FE-26 | Media |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
