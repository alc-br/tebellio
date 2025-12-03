# Cenarios de Teste Frontend - RF078

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF078 - Chave de Vinculacao (IntegrationHash)
**UC Relacionado:** UC-RF078
**Tipo:** Frontend (Componentes/UI)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Estados Visuais) | 8 | CN-FE-01 a CN-FE-08 |
| Negativos (Erros de UI) | 6 | CN-FE-09 a CN-FE-14 |
| Borda (Comportamento Limite) | 4 | CN-FE-15 a CN-FE-18 |
| Acessibilidade | 2 | CN-FE-19 a CN-FE-20 |
| **TOTAL** | **20** | - |

---

## Principio de Separacao

> **Frontend testa a INTERFACE e comportamento visual.**
> As validacoes de regra de negocio e seguranca sao testadas no Backend.
> Aqui testamos: como a tela REAGE as respostas da API (mockadas via MSW).

---

## UC01 - Formulario de Livro com IntegrationHash

### Cenarios Positivos (Estados Visuais)

#### CN-FE-01 - Exibicao do campo integration_hash no formulario

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Formulario de criacao de livro carregado
- **Dados de Entrada:** N/A
- **Acao:** Renderizar componente LivroForm
- **Resultado Esperado:**
  - Campo "Chave de Integracao" visivel
  - Label clara indicando campo opcional
  - Placeholder: "Ex: a1b2c3d4-e5f6-4789-a012-345678901234"
  - Campo aceita UUID formato completo
  - Hint text explicativo: "UUID para sincronizacao com ERP externo"

---

#### CN-FE-02 - Geracao automatica de hash via botao

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 - FA01 |
| **Prioridade** | Media |

- **Pre-condicao:** Formulario de livro aberto
- **Dados de Entrada:** Click no botao "Gerar Hash"
- **Acao:** Clicar em botao de geracao
- **Resultado Esperado:**
  - Botao "Gerar Hash Automaticamente" visivel ao lado do campo
  - Ao clicar, UUID v4 gerado e preenchido no campo
  - Formato valido: "xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx"
  - Usuario pode editar hash gerado
  - Icone de refresh/reload no botao

---

#### CN-FE-03 - Visualizacao de hash em livro existente

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** API mockada retorna livro com integration_hash
- **Dados de Entrada:** Response mock: { integration_hash: "a1b2c3d4-..." }
- **Acao:** Abrir detalhes do livro
- **Resultado Esperado:**
  - Campo integration_hash exibido e preenchido
  - Hash em fonte monoespaco para leitura
  - Botao "Copiar" ao lado do hash
  - Ao clicar em copiar, feedback visual (toast "Hash copiado")

---

#### CN-FE-04 - Campo vazio permitido (opcional)

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Formulario de livro aberto
- **Dados de Entrada:** Nao preencher campo integration_hash
- **Acao:** Submeter formulario
- **Resultado Esperado:**
  - Formulario aceita campo vazio
  - Nenhum erro de validacao
  - API recebe NULL ou campo omitido
  - Livro criado normalmente

---

#### CN-FE-05 - Feedback visual ao salvar com hash

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** API mockada retorna 201 Created
- **Dados de Entrada:** Response mock com integration_hash salvo
- **Acao:** Submeter formulario com hash
- **Resultado Esperado:**
  - Toast de sucesso: "Livro criado com sucesso"
  - Hash exibido no toast (primeiros 8 caracteres)
  - Redirecionamento para listagem ou detalhes
  - Hash visivel na tela de confirmacao

---

#### CN-FE-06 - Validacao visual de formato UUID

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Campo integration_hash focado
- **Dados de Entrada:** Digitar UUID valido
- **Acao:** Digitar "a1b2c3d4-e5f6-4789-a012-345678901234"
- **Resultado Esperado:**
  - Borda do campo fica verde (valido)
  - Icone de check aparece
  - Nenhuma mensagem de erro
  - Contador de caracteres: 36/36

---

### Cenarios Negativos (Erros de UI)

#### CN-FE-09 - Exibicao de erro para hash invalido

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-09 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Alta |

- **Pre-condicao:** API mockada retorna 400 Bad Request
- **Dados de Entrada:** Response mock: { error: "Formato de hash invalido" }
- **Acao:** Submeter formulario com hash invalido
- **Resultado Esperado:**
  - Toast de erro em vermelho aparece
  - Mensagem: "Formato de hash invalido"
  - Campo integration_hash destacado em vermelho
  - Formulario nao e limpo (dados preservados)
  - Focus retorna ao campo integration_hash

---

#### CN-FE-10 - Exibicao de erro para hash duplicado

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-10 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX02 |
| **Prioridade** | Alta |

- **Pre-condicao:** API mockada retorna 409 Conflict
- **Dados de Entrada:** Response mock: { error: "Hash ja utilizado" }
- **Acao:** Submeter formulario com hash duplicado
- **Resultado Esperado:**
  - Toast de erro: "Este hash ja esta em uso"
  - Campo integration_hash destacado
  - Mensagem de erro abaixo do campo
  - Sugestao: "Gere um novo hash ou deixe em branco"

---

#### CN-FE-11 - Validacao client-side de formato UUID

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-11 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Campo integration_hash focado
- **Dados de Entrada:** Digitar "abc-123-invalido"
- **Acao:** Sair do campo (blur)
- **Resultado Esperado:**
  - Borda do campo fica vermelha
  - Mensagem: "Formato invalido. Use UUID v4"
  - Icone de erro (X) aparece
  - Exemplo de formato exibido abaixo
  - Botao submit desabilitado

---

#### CN-FE-12 - Validacao de comprimento maximo

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-12 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Campo integration_hash focado
- **Dados de Entrada:** Tentar colar texto com mais de 36 caracteres
- **Acao:** Colar texto longo
- **Resultado Esperado:**
  - Campo aceita apenas 36 caracteres
  - Caracteres excedentes ignorados
  - Contador: 36/36 (limite)
  - Mensagem: "Maximo 36 caracteres"

---

## UC02 - Busca por IntegrationHash

### Cenarios Positivos

#### CN-FE-07 - Campo de busca por hash na listagem

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-07 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Pagina de listagem de livros carregada
- **Dados de Entrada:** N/A
- **Acao:** Renderizar listagem
- **Resultado Esperado:**
  - Campo de busca "Buscar por Hash de Integracao" visivel
  - Placeholder indicativo
  - Busca em tempo real (debounce 500ms)
  - Icone de lupa no campo
  - Clear button (X) para limpar busca

---

#### CN-FE-08 - Exibicao de hash na listagem de livros

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-08 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** API mockada retorna livros com integration_hash
- **Dados de Entrada:** Response mock com array de livros
- **Acao:** Renderizar listagem
- **Resultado Esperado:**
  - Coluna "Hash de Integracao" na tabela
  - Hash exibido truncado (primeiros 8 caracteres + "...")
  - Tooltip ao hover mostra hash completo
  - Botao "Copiar" ao hover
  - Livros sem hash exibem "-" ou "N/A"

---

### Cenarios Negativos

#### CN-FE-13 - Nenhum resultado na busca por hash

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-13 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX01 |
| **Prioridade** | Media |

- **Pre-condicao:** API mockada retorna array vazio
- **Dados de Entrada:** Busca por hash inexistente
- **Acao:** Digitar hash no campo de busca
- **Resultado Esperado:**
  - Mensagem: "Nenhum livro encontrado com este hash"
  - Icone de pasta vazia
  - Sugestao: "Verifique o hash digitado"
  - Botao "Limpar busca" visivel

---

#### CN-FE-14 - Erro na busca por hash

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-14 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** API mockada retorna 500 Internal Server Error
- **Dados de Entrada:** Busca por hash
- **Acao:** Erro na requisicao
- **Resultado Esperado:**
  - Toast de erro: "Erro ao buscar livro"
  - Campo de busca permanece preenchido
  - Botao "Tentar novamente" aparece
  - Loading state removido

---

## Cenarios de Borda (Comportamento Limite)

#### CN-FE-15 - Colar hash com espacos ou quebras de linha

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-15 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Campo integration_hash focado
- **Dados de Entrada:** Colar " a1b2c3d4-e5f6-4789-a012-345678901234 \n"
- **Acao:** Colar texto com espacos
- **Resultado Esperado:**
  - Campo remove espacos automaticamente (trim)
  - Hash limpo exibido
  - Validacao aplica-se ao valor limpo
  - Nenhum erro por espacos extras

---

#### CN-FE-16 - Hash com letras maiusculas

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-16 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Campo integration_hash focado
- **Dados de Entrada:** Digitar "A1B2C3D4-E5F6-4789-A012-345678901234"
- **Acao:** Digitar hash em maiusculas
- **Resultado Esperado:**
  - Campo aceita maiusculas
  - Validacao considera case-insensitive
  - Hash salvo em lowercase (normalizacao)
  - OU aceito como digitado (dependendo da regra backend)

---

#### CN-FE-17 - Editar livro mantendo hash

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-17 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Livro com hash "a1b2c3d4-..."
- **Dados de Entrada:** Editar outros campos do livro
- **Acao:** Atualizar livro sem alterar hash
- **Resultado Esperado:**
  - Campo integration_hash readonly (nao editavel)
  - OU editavel mas com confirmacao
  - Hash mantido no update
  - API nao recebe campo hash no payload (se readonly)

---

#### CN-FE-18 - Multiplos cliques no botao "Gerar Hash"

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-18 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Formulario aberto
- **Dados de Entrada:** Multiplos cliques rapidos
- **Acao:** Clicar 5 vezes no botao "Gerar Hash"
- **Resultado Esperado:**
  - Cada click gera novo hash
  - Nenhum delay ou travamento
  - Ultimo hash gerado prevalece
  - Nenhum erro de estado

---

## Cenarios de Acessibilidade

#### CN-FE-19 - Labels e ARIA attributes

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-19 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Formulario renderizado
- **Dados de Entrada:** Inspecao de DOM
- **Acao:** Verificar atributos ARIA
- **Resultado Esperado:**
  - Campo tem `aria-label="Chave de Integracao"`
  - Hint text tem `aria-describedby`
  - Erros tem `aria-live="polite"`
  - Botao tem `aria-label="Gerar hash automaticamente"`
  - Campo opcional indicado: `aria-required="false"`

---

#### CN-FE-20 - Navegacao por teclado

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-20 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Formulario aberto
- **Dados de Entrada:** Navegacao via Tab
- **Acao:** Navegar por teclado
- **Resultado Esperado:**
  - Tab entra no campo integration_hash
  - Tab seguinte vai para botao "Gerar Hash"
  - Tab seguinte vai para proximo campo
  - Foco visivel em cada elemento
  - Enter no botao gera hash

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | Framework Sugerido |
|---------|-----|-----------|------------|-------------------|
| CN-FE-01 | UC01 | Positivo | Alta | Jest + React Testing Library |
| CN-FE-02 | UC01 | Positivo | Media | Jest + React Testing Library |
| CN-FE-03 | UC01 | Positivo | Alta | Jest + MSW (mock) |
| CN-FE-04 | UC01 | Positivo | Alta | Jest + React Testing Library |
| CN-FE-05 | UC01 | Positivo | Media | Jest + MSW (mock) |
| CN-FE-06 | UC01 | Positivo | Alta | Jest + React Testing Library |
| CN-FE-07 | UC02 | Positivo | Media | Jest + React Testing Library |
| CN-FE-08 | UC02 | Positivo | Media | Jest + MSW (mock) |
| CN-FE-09 | UC01 | Negativo | Alta | Jest + MSW (mock) |
| CN-FE-10 | UC01 | Negativo | Alta | Jest + MSW (mock) |
| CN-FE-11 | UC01 | Negativo | Alta | Jest + React Testing Library |
| CN-FE-12 | UC01 | Negativo | Media | Jest + React Testing Library |
| CN-FE-13 | UC02 | Negativo | Media | Jest + MSW (mock) |
| CN-FE-14 | UC02 | Negativo | Media | Jest + MSW (mock) |
| CN-FE-15 | UC01 | Borda | Media | Jest + React Testing Library |
| CN-FE-16 | UC01 | Borda | Media | Jest + React Testing Library |
| CN-FE-17 | UC01 | Borda | Media | Jest + MSW (mock) |
| CN-FE-18 | UC01 | Borda | Baixa | Jest + React Testing Library |
| CN-FE-19 | UC01 | Acessibilidade | Media | Jest + jest-axe |
| CN-FE-20 | UC01 | Acessibilidade | Media | Jest + userEvent |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
