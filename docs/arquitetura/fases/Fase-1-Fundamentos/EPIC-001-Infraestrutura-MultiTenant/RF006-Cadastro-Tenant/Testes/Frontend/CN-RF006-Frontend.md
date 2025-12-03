# Cenarios de Teste Frontend - RF006

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF006 - Cadastro de Tenant
**UC Relacionado:** UC-RF006
**Tipo:** Frontend (Componentes/UI)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Estados Visuais) | 12 | CN-FE-01 a CN-FE-12 |
| Negativos (Erros de UI) | 10 | CN-FE-13 a CN-FE-22 |
| Borda (Comportamento Limite) | 6 | CN-FE-23 a CN-FE-28 |
| Acessibilidade | 3 | CN-FE-29 a CN-FE-31 |
| Performance Visual | 3 | CN-FE-32 a CN-FE-34 |
| **TOTAL** | **34** | - |

---

## Principio de Separacao

> **Frontend testa a INTERFACE e comportamento visual.**
> As validacoes de regra de negocio sao testadas no Backend.
> Aqui testamos: como a tela REAGE as respostas da API (mockadas).

---

## UC01 - Listagem de Tenants

### Cenarios Positivos

#### CN-FE-01 - Exibicao inicial da listagem vazia

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 - FA01 |
| **Prioridade** | Media |

- **Pre-condicao:** Nenhum tenant cadastrado (mock vazio)
- **Dados de Entrada:** API mockada retorna []
- **Acao:** Renderizar componente TenantListPage
- **Resultado Esperado:**
  - Mensagem "Nenhum cartorio cadastrado" exibida
  - Botao "Novo Cartorio" visivel e habilitado
  - Filtros exibidos mas desabilitados
  - Icone ilustrativo de lista vazia

---

#### CN-FE-02 - Exibicao da tabela de tenants com dados

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** API mockada retorna lista de tenants
- **Dados de Entrada:** Array com 5 tenants
- **Acao:** Renderizar tabela
- **Resultado Esperado:**
  - Tabela com colunas: CNS, Razao Social, CNPJ, Plano, Status, Data Cadastro
  - CNPJ formatado corretamente (XX.XXX.XXX/XXXX-XX)
  - Status com badges coloridos (PENDING=amarelo, ACTIVE=verde, SUSPENDED=vermelho)
  - Acoes (visualizar, editar) visiveis em cada linha
  - Paginacao visivel se totalCount > pageSize

---

#### CN-FE-03 - Filtro por status funcional

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Listagem carregada
- **Dados de Entrada:** Selecao do filtro "Status: ACTIVE"
- **Acao:** Clicar no select de status e escolher "Ativo"
- **Resultado Esperado:**
  - Select atualizado para "Ativo"
  - Requisicao mockada enviada com query ?status=ACTIVE
  - Tabela atualizada com apenas tenants ativos
  - Loading state mostrado durante transicao

---

#### CN-FE-04 - Busca por CNS/CNPJ/Nome

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Listagem carregada
- **Dados de Entrada:** Digitacao "CNS123" no campo de busca
- **Acao:** Digitar e aguardar debounce (500ms)
- **Resultado Esperado:**
  - Campo de busca aceita texto
  - Icone de lupa visivel
  - Apos debounce, requisicao enviada com ?search=CNS123
  - Resultados filtrados exibidos
  - Mensagem "X resultados encontrados"

---

#### CN-FE-05 - Paginacao funcionando

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** totalCount=50, pageSize=20
- **Dados de Entrada:** Click no botao "Proxima pagina"
- **Acao:** Navegar para pagina 2
- **Resultado Esperado:**
  - Botoes de paginacao visiveis
  - Pagina atual destacada
  - Requisicao enviada com ?page=2
  - Scroll volta ao topo da tabela
  - Indicador "Mostrando 21-40 de 50"

---

## UC02 - Formulario de Criacao de Tenant

### Cenarios Positivos

#### CN-FE-06 - Renderizacao inicial do formulario

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario clica em "Novo Cartorio"
- **Dados de Entrada:** N/A
- **Acao:** Renderizar TenantFormPage
- **Resultado Esperado:**
  - Todos os campos visiveis e vazios
  - Campos obrigatorios marcados com asterisco (*)
  - Botao "Salvar" habilitado
  - Botao "Cancelar" habilitado
  - Placeholder em cada campo
  - Agrupamento visual: Dados Cadastrais, Contato, Endereco, Plano

---

#### CN-FE-07 - Mascara de CNPJ aplicada

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-07 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Formulario aberto
- **Dados de Entrada:** Digitacao "12345678000101" no campo CNPJ
- **Acao:** Digitar apenas numeros
- **Resultado Esperado:**
  - Campo aceita apenas numeros
  - Formatacao automatica: "12.345.678/0001-01"
  - Limite de 14 digitos (sem formatacao)
  - Cursor permanece na posicao correta

---

#### CN-FE-08 - Mascara de telefone aplicada

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-08 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Formulario aberto
- **Dados de Entrada:** Digitacao "11987654321"
- **Acao:** Digitar no campo telefone
- **Resultado Esperado:**
  - Formatacao automatica: "(11) 98765-4321"
  - Aceita 10 ou 11 digitos (fixo ou celular)
  - Mascara ajusta automaticamente

---

#### CN-FE-09 - Busca de CEP automatica

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-09 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 - FA03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Formulario aberto
- **Dados de Entrada:** CEP "01310-100"
- **Acao:** Digitar CEP completo e sair do campo (blur)
- **Resultado Esperado:**
  - Loading spinner aparece no campo CEP
  - Requisicao enviada para /admin/cep/01310-100
  - Campos preenchidos: Logradouro, Bairro, Cidade, UF
  - Apenas campo Numero e Complemento ficam vazios
  - Mensagem de sucesso: "Endereco encontrado"

---

#### CN-FE-10 - Selecao de plano exibe limites

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-10 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Formulario aberto
- **Dados de Entrada:** Selecao "Professional" no campo Plano
- **Acao:** Clicar e selecionar plano
- **Resultado Esperado:**
  - Select atualizado
  - Card informativo aparece abaixo:
    - "Storage: 500 GB"
    - "Usuarios: 20"
  - Card com estilo visual destacado

---

#### CN-FE-11 - Submit do formulario com loading state

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-11 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Formulario preenchido corretamente
- **Dados de Entrada:** Click no botao "Salvar"
- **Acao:** Submeter formulario
- **Resultado Esperado:**
  - Botao "Salvar" desabilitado
  - Texto muda para "Salvando..."
  - Spinner visivel no botao
  - Campos do formulario desabilitados
  - Botao "Cancelar" desabilitado

---

#### CN-FE-12 - Sucesso na criacao com feedback visual

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-12 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** API mockada retorna 201 Created
- **Dados de Entrada:** Response mock com tenant criado
- **Acao:** Processar resposta de sucesso
- **Resultado Esperado:**
  - Toast/notificacao de sucesso aparece
  - Mensagem: "Cartorio cadastrado com sucesso! Email de ativacao enviado."
  - Redirecionamento para visualizacao do tenant
  - OU retorno para listagem com destaque no novo item

---

### Cenarios Negativos

#### CN-FE-13 - Validacao visual de CNPJ invalido

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-13 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Campo CNPJ focado
- **Dados de Entrada:** CNPJ="12.345.678/0001-00" (invalido)
- **Acao:** Sair do campo (blur)
- **Resultado Esperado:**
  - Validacao client-side executada
  - Borda do campo fica vermelha
  - Mensagem de erro abaixo: "CNPJ invalido"
  - Icone de erro (X) aparece no campo
  - Botao "Salvar" fica desabilitado

---

#### CN-FE-14 - Exibicao de erro de CNS duplicado

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-14 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX02 |
| **Prioridade** | Alta |

- **Pre-condicao:** API mockada retorna 409 Conflict
- **Dados de Entrada:** Response mock: { message: "CNS ja cadastrado" }
- **Acao:** Processar resposta de erro
- **Resultado Esperado:**
  - Toast de erro em vermelho
  - Mensagem: "CNS ja cadastrado na plataforma"
  - Campo CNS destacado em vermelho
  - Formulario permanece preenchido
  - Botao volta a ficar habilitado
  - Foco vai para campo CNS

---

#### CN-FE-15 - Exibicao de erro de CNPJ duplicado

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-15 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX03 |
| **Prioridade** | Alta |

- **Pre-condicao:** API mockada retorna 409 Conflict
- **Dados de Entrada:** Response mock: { message: "CNPJ ja cadastrado" }
- **Acao:** Processar resposta de erro
- **Resultado Esperado:**
  - Toast de erro
  - Mensagem clara de duplicacao
  - Campo CNPJ destacado
  - Sugestao de acao (verificar dados)

---

#### CN-FE-16 - Validacao de email em tempo real

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-16 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Campo email focado
- **Dados de Entrada:** "email-invalido" (sem @)
- **Acao:** Sair do campo
- **Resultado Esperado:**
  - Validacao HTML5 + custom
  - Borda vermelha
  - Mensagem: "Email invalido"
  - Exemplos: "usuario@dominio.com.br"

---

#### CN-FE-17 - Validacao de campos obrigatorios ao submeter

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-17 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Formulario vazio
- **Dados de Entrada:** Click no botao "Salvar"
- **Acao:** Tentar submeter sem preencher
- **Resultado Esperado:**
  - Formulario NAO e submetido
  - Todos os campos obrigatorios ficam vermelhos
  - Mensagens de erro em cada campo
  - Primeiro campo com erro recebe foco
  - Toast geral: "Preencha todos os campos obrigatorios"

---

#### CN-FE-18 - CEP nao encontrado

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-18 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Campo CEP preenchido
- **Dados de Entrada:** CEP="99999-999"
- **Acao:** Buscar CEP
- **Resultado Esperado:**
  - API retorna 404
  - Mensagem: "CEP nao encontrado"
  - Campos de endereco permanecem vazios e editaveis
  - Usuario pode preencher manualmente

---

#### CN-FE-19 - Erro de rede ao salvar

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-19 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** API mockada simula erro 500 ou timeout
- **Dados de Entrada:** Erro de servidor
- **Acao:** Submeter formulario
- **Resultado Esperado:**
  - Toast de erro: "Erro ao salvar. Tente novamente."
  - Formulario permanece preenchido
  - Botao volta a ficar habilitado
  - Botao "Tentar novamente" aparece

---

#### CN-FE-20 - Validacao de tamanho maximo de campos

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-20 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Campo Razao Social focado
- **Dados de Entrada:** Texto com 201 caracteres
- **Acao:** Digitar texto longo
- **Resultado Esperado:**
  - Campo limita entrada em 200 caracteres (maxLength)
  - Contador de caracteres visivel: "200/200"
  - Mensagem de aviso quando chega perto do limite
  - Caracteres excedentes nao sao aceitos

---

#### CN-FE-21 - Cancelar formulario com confirmacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-21 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - FA01 |
| **Prioridade** | Media |

- **Pre-condicao:** Formulario parcialmente preenchido
- **Dados de Entrada:** Click no botao "Cancelar"
- **Acao:** Tentar cancelar
- **Resultado Esperado:**
  - Modal de confirmacao aparece
  - Mensagem: "Deseja descartar as alteracoes?"
  - Botoes: "Sim, descartar" e "Continuar editando"
  - Se "Sim": redireciona para listagem
  - Se "Continuar": modal fecha, formulario permanece

---

#### CN-FE-22 - Alerta de falha no envio de email

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-22 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX05 |
| **Prioridade** | Media |

- **Pre-condicao:** API retorna 201 mas com warning de email
- **Dados de Entrada:** Response: { warning: "Email nao enviado" }
- **Acao:** Processar resposta
- **Resultado Esperado:**
  - Toast de aviso (amarelo)
  - Mensagem: "Cartorio criado, mas email nao foi enviado. Acesse a listagem para reenviar."
  - Link para acao de reenvio

---

## UC03 - Visualizacao de Tenant

### Cenarios Positivos

#### CN-FE-23 - Exibicao de detalhes completos

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-23 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** API retorna dados completos do tenant
- **Dados de Entrada:** Tenant mock completo
- **Acao:** Renderizar TenantViewPage
- **Resultado Esperado:**
  - Todos os campos exibidos (somente leitura)
  - Agrupamento visual: Identificacao, Contato, Endereco, Plano, Uso
  - CNPJ formatado
  - Status com badge colorido
  - Botoes de acao: "Editar", "Reenviar Email" (se PENDING)
  - Indicadores de uso (storage, usuarios) com progress bar

---

#### CN-FE-24 - Indicadores visuais de uso de storage

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-24 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Tenant com storage_percentage=85%
- **Dados de Entrada:** Mock com uso proximo ao limite
- **Acao:** Renderizar indicadores
- **Resultado Esperado:**
  - Progress bar visivel
  - Cor amarela (warning) para > 80%
  - Cor vermelha (critical) para > 95%
  - Texto: "250 GB / 500 GB (85%)"
  - Icone de alerta

---

## Cenarios de Borda

#### CN-FE-25 - Multiplos clicks no botao Salvar

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-25 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Formulario preenchido
- **Dados de Entrada:** 5 clicks rapidos no botao
- **Acao:** Clicar multiplas vezes
- **Resultado Esperado:**
  - Apenas 1 requisicao enviada
  - Botao desabilitado apos primeiro click
  - Debounce/disable funciona

---

#### CN-FE-26 - Busca com debounce

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-26 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Campo de busca ativo
- **Dados de Entrada:** Digitacao rapida "CNPJ123"
- **Acao:** Digitar rapidamente
- **Resultado Esperado:**
  - Debounce de 500ms aplicado
  - Apenas 1 requisicao enviada apos parar de digitar
  - Loading state durante busca

---

#### CN-FE-27 - Navegacao sem salvar (dirty form)

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-27 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Formulario com alteracoes nao salvas
- **Dados de Entrada:** Tentativa de navegacao via menu
- **Acao:** Clicar em outro menu
- **Resultado Esperado:**
  - Navegacao bloqueada
  - Modal de confirmacao
  - Mensagem: "Alteracoes nao salvas. Deseja sair?"

---

#### CN-FE-28 - Comportamento offline

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-28 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Navegador offline
- **Dados de Entrada:** Tentativa de submit
- **Acao:** Submeter formulario sem internet
- **Resultado Esperado:**
  - Deteccao de offline
  - Mensagem: "Sem conexao. Verifique sua internet."
  - Formulario permanece preenchido
  - Retry automatico quando voltar online (opcional)

---

## Cenarios de Acessibilidade

#### CN-FE-29 - Navegacao por teclado no formulario

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-29 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Formulario aberto
- **Dados de Entrada:** Navegacao via Tab
- **Acao:** Navegar por todos os campos
- **Resultado Esperado:**
  - Ordem logica de tabulacao
  - Foco visivel em cada campo
  - Enter em campos de texto nao submete (apenas em botao)
  - Esc fecha modals

---

#### CN-FE-30 - Labels e ARIA attributes

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-30 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Formulario renderizado
- **Dados de Entrada:** Inspecao de DOM
- **Acao:** Verificar atributos
- **Resultado Esperado:**
  - Campos tem `<label>` associado
  - Campos obrigatorios tem `aria-required="true"`
  - Erros tem `aria-invalid="true"` e `aria-describedby`
  - Botao de submit tem `aria-busy="true"` durante loading

---

#### CN-FE-31 - Leitores de tela

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-31 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Leitor de tela ativo
- **Dados de Entrada:** Navegacao com screen reader
- **Acao:** Usar NVDA/JAWS
- **Resultado Esperado:**
  - Campos lidos corretamente
  - Erros anunciados
  - Mensagens de sucesso anunciadas via `aria-live`

---

## Cenarios de Performance Visual

#### CN-FE-32 - Tempo de renderizacao do formulario

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-32 |
| **Categoria** | Performance |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Primeira carga da pagina
- **Dados de Entrada:** N/A
- **Acao:** Medir tempo de renderizacao
- **Resultado Esperado:**
  - First Contentful Paint < 1.5s
  - Formulario interativo em < 2s
  - Nenhum layout shift

---

#### CN-FE-33 - Responsividade em mobile

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-33 |
| **Categoria** | Performance |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Viewport 375px (mobile)
- **Dados de Entrada:** N/A
- **Acao:** Renderizar em mobile
- **Resultado Esperado:**
  - Campos empilhados verticalmente
  - Largura 100% em campos
  - Teclado numerico para CNPJ/CEP/Telefone
  - Scroll funcional
  - Botoes de tamanho adequado (min 44x44px)

---

#### CN-FE-34 - Skeleton loading

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-34 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Listagem carregando
- **Dados de Entrada:** N/A
- **Acao:** Observar loading
- **Resultado Esperado:**
  - Skeleton da tabela aparece
  - Transicao suave para dados reais
  - Sem flash de conteudo

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | Framework |
|---------|-----|-----------|------------|-----------|
| CN-FE-01 a CN-FE-05 | UC01 | Positivo | Alta | Jest + RTL |
| CN-FE-06 a CN-FE-12 | UC02 | Positivo | Critica | Jest + RTL + MSW |
| CN-FE-13 a CN-FE-22 | UC02 | Negativo | Alta | Jest + MSW |
| CN-FE-23, CN-FE-24 | UC03 | Positivo | Alta | Jest + RTL |
| CN-FE-25 a CN-FE-28 | UC02 | Borda | Media | Jest + RTL |
| CN-FE-29 a CN-FE-31 | UC02 | Acessibilidade | Media | jest-axe |
| CN-FE-32 a CN-FE-34 | UC01, UC02 | Performance | Media | Lighthouse |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
