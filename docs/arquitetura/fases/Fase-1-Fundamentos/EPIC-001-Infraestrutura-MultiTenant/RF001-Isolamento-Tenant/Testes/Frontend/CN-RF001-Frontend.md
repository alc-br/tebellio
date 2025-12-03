# Cenarios de Teste Frontend - RF001

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF001 - Isolamento de Tenant
**UC Relacionado:** UC-RF001
**Tipo:** Frontend (Componentes/UI)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Estados Visuais) | 8 | CN-FE-01 a CN-FE-08 |
| Negativos (Erros de UI) | 7 | CN-FE-09 a CN-FE-15 |
| Borda (Comportamento Limite) | 4 | CN-FE-16 a CN-FE-19 |
| Acessibilidade | 3 | CN-FE-20 a CN-FE-22 |
| Performance Visual | 3 | CN-FE-23 a CN-FE-25 |
| **TOTAL** | **25** | - |

---

## Principio de Separacao

> **Frontend testa a INTERFACE e comportamento visual.**
> As validacoes de regra de negocio e seguranca sao testadas no Backend.
> Aqui testamos: como a tela REAGE as respostas da API (mockadas).

---

## UC01 - Tela de Login

### Cenarios Positivos (Estados Visuais)

#### CN-FE-01 - Exibicao inicial do formulario de login

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Pagina de login carregada
- **Dados de Entrada:** N/A
- **Acao:** Renderizar componente LoginForm
- **Resultado Esperado:**
  - Campo email visivel e vazio
  - Campo senha visivel e vazio
  - Botao "Entrar" habilitado
  - Checkbox "Lembrar-me" desmarcado
  - Link "Esqueci minha senha" visivel

---

#### CN-FE-02 - Mascara e formatacao do campo email

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Formulario de login exibido
- **Dados de Entrada:** Digitacao no campo email
- **Acao:** Digitar "usuario@cartorio.com.br"
- **Resultado Esperado:**
  - Campo aceita apenas caracteres validos para email
  - Validacao visual em tempo real (borda verde se valido)
  - Input type="email" para teclado mobile

---

#### CN-FE-03 - Comportamento do campo senha

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Formulario de login exibido
- **Dados de Entrada:** Digitacao no campo senha
- **Acao:** Digitar "MinhaS3nha!"
- **Resultado Esperado:**
  - Caracteres exibidos como "bullets" (mascarados)
  - Icone de "olho" para mostrar/ocultar senha
  - Ao clicar no icone, senha visivel temporariamente

---

#### CN-FE-04 - Estado de loading ao submeter

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Formulario preenchido corretamente
- **Dados de Entrada:** Click no botao "Entrar"
- **Acao:** Submeter formulario
- **Resultado Esperado:**
  - Botao "Entrar" fica desabilitado
  - Spinner de loading aparece no botao
  - Texto muda para "Entrando..." ou similar
  - Campos do formulario ficam desabilitados

---

#### CN-FE-05 - Feedback visual de login bem-sucedido

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** API mockada retorna 200 OK
- **Dados de Entrada:** Response mock: { access_token: "...", user: { name: "Admin" } }
- **Acao:** Processar resposta de sucesso
- **Resultado Esperado:**
  - Toast/notificacao de sucesso aparece
  - Mensagem "Bem-vindo, Admin!" exibida
  - Redirecionamento para dashboard inicia
  - Token armazenado no localStorage/sessionStorage

---

#### CN-FE-06 - Persistencia do checkbox "Lembrar-me"

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 - FA01 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario marca "Lembrar-me"
- **Dados de Entrada:** Checkbox selecionado
- **Acao:** Submeter login com sucesso
- **Resultado Esperado:**
  - Token armazenado em localStorage (persistente)
  - Ao reabrir o navegador, usuario permanece logado

---

### Cenarios Negativos (Erros de UI)

#### CN-FE-09 - Exibicao de erro para credenciais invalidas

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-09 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** API mockada retorna 401
- **Dados de Entrada:** Response mock: { error: "unauthorized", message: "Credenciais invalidas" }
- **Acao:** Processar resposta de erro
- **Resultado Esperado:**
  - Toast/alerta de erro aparece em vermelho
  - Mensagem "Credenciais invalidas" exibida
  - Formulario permanece preenchido
  - Botao volta a ficar habilitado
  - Campo senha e limpo (seguranca)

---

#### CN-FE-10 - Exibicao de erro para tenant suspenso

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-10 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX03 |
| **Prioridade** | Alta |

- **Pre-condicao:** API mockada retorna 403 (tenant suspenso)
- **Dados de Entrada:** Response mock: { message: "Cartorio suspenso. Entre em contato com o suporte." }
- **Acao:** Processar resposta de erro
- **Resultado Esperado:**
  - Modal ou alerta especial aparece
  - Mensagem completa exibida
  - Link/telefone de suporte visivel (se configurado)
  - Formulario bloqueado ate usuario fechar o modal

---

#### CN-FE-11 - Exibicao de erro para usuario inativo

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-11 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX02 |
| **Prioridade** | Alta |

- **Pre-condicao:** API mockada retorna 403 (usuario inativo)
- **Dados de Entrada:** Response mock: { message: "Usuario inativo" }
- **Acao:** Processar resposta de erro
- **Resultado Esperado:**
  - Alerta de erro exibido
  - Mensagem "Usuario inativo" exibida
  - Orientacao para contatar administrador

---

#### CN-FE-12 - Tratamento de timeout de requisicao

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-12 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** API mockada simula timeout (5+ segundos)
- **Dados de Entrada:** N/A
- **Acao:** Aguardar timeout
- **Resultado Esperado:**
  - Spinner de loading permanece visivel
  - Apos timeout, exibe mensagem "Servidor indisponivel"
  - Botao "Tentar novamente" aparece
  - Formulario volta a ficar habilitado

---

#### CN-FE-13 - Validacao visual de email invalido

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-13 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Campo email focado
- **Dados de Entrada:** Texto "email-invalido" (sem @)
- **Acao:** Sair do campo (blur)
- **Resultado Esperado:**
  - Borda do campo fica vermelha
  - Mensagem de erro abaixo: "Email invalido"
  - Icone de erro (X) aparece no campo
  - Botao "Entrar" fica desabilitado

---

#### CN-FE-14 - Validacao visual de senha vazia

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-14 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Email preenchido, senha vazia
- **Dados de Entrada:** Tentar submeter formulario
- **Acao:** Click no botao "Entrar"
- **Resultado Esperado:**
  - Campo senha destacado em vermelho
  - Mensagem "Senha obrigatoria"
  - Formulario nao e submetido
  - Foco vai para campo senha

---

---

## UC02 - Contexto de Tenant na Aplicacao

### Cenarios Positivos

#### CN-FE-07 - Exibicao do nome do tenant no header

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-07 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario logado, token com tenant_id
- **Dados de Entrada:** Context mock: { tenant: { nome: "Cartorio 1o Oficio" } }
- **Acao:** Renderizar componente Header
- **Resultado Esperado:**
  - Nome do cartorio exibido no header
  - Logo do cartorio (se configurado)
  - Nome visivel em todas as paginas

---

#### CN-FE-08 - Troca de contexto bloqueada (UI)

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-08 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario logado em um tenant
- **Dados de Entrada:** N/A
- **Acao:** Verificar UI
- **Resultado Esperado:**
  - NAO existe seletor de tenant na UI
  - Tenant fixo baseado no token
  - Nao ha forma de trocar tenant via interface

---

### Cenarios Negativos

#### CN-FE-15 - Tratamento de token expirado na UI

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-15 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX02 |
| **Prioridade** | Critica |

- **Pre-condicao:** API mockada retorna 401 (token expirado)
- **Dados de Entrada:** Response mock: { message: "Token expirado" }
- **Acao:** Interceptar resposta de erro
- **Resultado Esperado:**
  - Modal de sessao expirada aparece
  - Mensagem "Sua sessao expirou"
  - Botao "Fazer login novamente"
  - Ao clicar, redireciona para /login
  - Token removido do storage

---

---

## Cenarios de Borda (Comportamento Limite)

#### CN-FE-16 - Email com tamanho maximo

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-16 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Campo email focado
- **Dados de Entrada:** Email com 255 caracteres (limite)
- **Acao:** Digitar email muito longo
- **Resultado Esperado:**
  - Campo aceita ate o limite configurado
  - Caracteres excedentes sao ignorados ou cortados
  - Validacao visual permanece funcional

---

#### CN-FE-17 - Multiplos cliques no botao Entrar

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-17 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Formulario preenchido
- **Dados de Entrada:** Multiplos clicks rapidos
- **Acao:** Clicar 5 vezes seguidas no botao
- **Resultado Esperado:**
  - Apenas 1 requisicao enviada
  - Botao desabilitado apos primeiro click
  - Debounce ou disable funciona corretamente

---

#### CN-FE-18 - Submit via tecla Enter

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-18 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Formulario preenchido, foco no campo senha
- **Dados de Entrada:** Tecla Enter
- **Acao:** Pressionar Enter
- **Resultado Esperado:**
  - Formulario e submetido
  - Comportamento identico ao click no botao
  - Loading state ativado

---

#### CN-FE-19 - Comportamento offline

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-19 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Navegador sem conexao
- **Dados de Entrada:** Submissao de formulario
- **Acao:** Tentar login sem internet
- **Resultado Esperado:**
  - Deteccao de offline
  - Mensagem "Sem conexao com a internet"
  - Formulario permanece preenchido
  - Retry automatico quando conexao voltar (opcional)

---

---

## Cenarios de Acessibilidade

#### CN-FE-20 - Navegacao por teclado

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-20 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Formulario de login carregado
- **Dados de Entrada:** Navegacao via Tab
- **Acao:** Navegar por todos os elementos
- **Resultado Esperado:**
  - Ordem de tabulacao logica: Email -> Senha -> Lembrar-me -> Entrar
  - Foco visivel em cada elemento
  - Todos os elementos interativos acessiveis

---

#### CN-FE-21 - Labels e ARIA attributes

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-21 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Componente renderizado
- **Dados de Entrada:** Inspecao de DOM
- **Acao:** Verificar atributos ARIA
- **Resultado Esperado:**
  - Campos tem `aria-label` ou `<label>` associado
  - Erros tem `aria-live="polite"` para leitores de tela
  - Botao tem `aria-busy="true"` durante loading
  - Campos obrigatorios tem `aria-required="true"`

---

#### CN-FE-22 - Contraste de cores

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-22 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Tema padrao aplicado
- **Dados de Entrada:** Analise de contraste
- **Acao:** Verificar WCAG AA
- **Resultado Esperado:**
  - Contraste minimo 4.5:1 para texto
  - Contraste minimo 3:1 para elementos interativos
  - Mensagens de erro visiveis para daltonicos

---

---

## Cenarios de Performance Visual

#### CN-FE-23 - Tempo de renderizacao do formulario

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-23 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Primeira carga da pagina
- **Dados de Entrada:** N/A
- **Acao:** Medir tempo de renderizacao
- **Resultado Esperado:**
  - First Contentful Paint < 1.5s
  - Formulario interativo em < 2s
  - Nenhum layout shift durante carga

---

#### CN-FE-24 - Responsividade em telas pequenas

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-24 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Viewport mobile (375px)
- **Dados de Entrada:** N/A
- **Acao:** Renderizar em mobile
- **Resultado Esperado:**
  - Formulario ocupa largura total
  - Campos empilhados verticalmente
  - Botao com largura 100%
  - Teclado virtual nao cobre o formulario
  - Scroll funciona corretamente

---

#### CN-FE-25 - Skeleton loading (opcional)

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-25 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Pagina carregando
- **Dados de Entrada:** N/A
- **Acao:** Observar carregamento
- **Resultado Esperado:**
  - Skeleton do formulario aparece durante carga
  - Transicao suave para formulario real
  - Sem "flash" de conteudo

---

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | Framework Sugerido |
|---------|-----|-----------|------------|-------------------|
| CN-FE-01 | UC01 | Positivo | Critica | Jest + React Testing Library |
| CN-FE-02 | UC01 | Positivo | Media | Jest + React Testing Library |
| CN-FE-03 | UC01 | Positivo | Alta | Jest + React Testing Library |
| CN-FE-04 | UC01 | Positivo | Alta | Jest + React Testing Library |
| CN-FE-05 | UC01 | Positivo | Alta | Jest + MSW (mock) |
| CN-FE-06 | UC01 | Positivo | Media | Jest + React Testing Library |
| CN-FE-07 | UC02 | Positivo | Alta | Jest + React Testing Library |
| CN-FE-08 | UC02 | Positivo | Critica | Jest + React Testing Library |
| CN-FE-09 | UC01 | Negativo | Critica | Jest + MSW (mock) |
| CN-FE-10 | UC01 | Negativo | Alta | Jest + MSW (mock) |
| CN-FE-11 | UC01 | Negativo | Alta | Jest + MSW (mock) |
| CN-FE-12 | UC01 | Negativo | Media | Jest + MSW (mock) |
| CN-FE-13 | UC01 | Negativo | Alta | Jest + React Testing Library |
| CN-FE-14 | UC01 | Negativo | Alta | Jest + React Testing Library |
| CN-FE-15 | UC02 | Negativo | Critica | Jest + MSW (mock) |
| CN-FE-16 | UC01 | Borda | Baixa | Jest |
| CN-FE-17 | UC01 | Borda | Alta | Jest + React Testing Library |
| CN-FE-18 | UC01 | Borda | Media | Jest + userEvent |
| CN-FE-19 | UC01 | Borda | Media | Jest + Service Worker |
| CN-FE-20 | UC01 | Acessibilidade | Media | Jest + jest-axe |
| CN-FE-21 | UC01 | Acessibilidade | Media | Jest + jest-axe |
| CN-FE-22 | UC01 | Acessibilidade | Baixa | Lighthouse |
| CN-FE-23 | UC01 | Performance | Media | Lighthouse |
| CN-FE-24 | UC01 | Performance | Alta | Jest + viewport testing |
| CN-FE-25 | UC01 | Performance | Baixa | Jest + React Testing Library |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
