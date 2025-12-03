# Cenarios de Teste E2E - RF072

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF072 - Validacao de Paginacao
**UC Relacionado:** UC-RF072
**Tipo:** E2E (End-to-End)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Happy Path (Caminho Feliz) | 8 | CN-E2E-01 a CN-E2E-08 |
| Validacoes de Interface | 5 | CN-E2E-09 a CN-E2E-13 |
| Fluxos Completos | 4 | CN-E2E-14 a CN-E2E-17 |
| **TOTAL** | **17** | - |

---

## Caracteristicas dos Testes E2E

| Caracteristica | Descricao |
|----------------|-----------|
| **Ambiente** | REAL (banco de dados real, sem mocks) |
| **Framework** | Cypress ou Playwright |
| **Escopo** | Frontend + Backend + Banco de Dados |
| **Usuario** | Interacao real via interface |
| **Dados** | Dados reais criados durante teste |
| **Cleanup** | Dados removidos ao final |

---

## UC01 - Validar Insercao Simplex

### Happy Path

#### CN-E2E-01 - Criar livro simplex e inserir primeira pagina

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-01 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

**Pre-condicoes:**
- Usuario autenticado como administrador
- Sistema sem livros cadastrados

**Passos:**
1. Acessar "Gestao de Livros"
2. Clicar em "Novo Livro"
3. Preencher formulario:
   - Titulo: "Livro Simplex Teste"
   - Tipo: "SIMPLEX"
4. Salvar livro
5. Clicar em "Adicionar Pagina"
6. Fazer upload de imagem de pagina
7. Sistema exibe preview
8. Confirmar insercao

**Resultado Esperado:**
- Livro criado com sucesso
- Pagina inserida e exibida na lista
- Interface mostra:
  - Numero da pagina: 1
  - Numero da folha: 1
  - Lado: FRENTE
- Nenhuma opcao de "VERSO" visivel
- Mensagem de sucesso exibida

**Validacoes no Banco:**
- Livro existe com modo_paginacao = SIMPLEX
- Pagina existe com numero_pagina = 1, lado = FRENTE

---

#### CN-E2E-02 - Inserir sequencia de paginas em livro simplex

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-02 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

**Pre-condicoes:**
- Livro simplex criado com 1 pagina

**Passos:**
1. Acessar detalhes do livro simplex
2. Visualizar pagina 1 existente
3. Clicar em "Adicionar Pagina"
4. Fazer upload de segunda imagem
5. Confirmar insercao
6. Repetir para inserir pagina 3
7. Verificar lista de paginas

**Resultado Esperado:**
- Lista exibe 3 paginas em ordem:
  - Pagina 1 - Folha 1 - FRENTE
  - Pagina 2 - Folha 2 - FRENTE
  - Pagina 3 - Folha 3 - FRENTE
- Numeracao sequencial automatica
- Proxima pagina disponivel: 4

**Validacoes no Banco:**
- 3 registros de paginas
- Todos com lado = FRENTE
- numero_pagina = numero_folha (1=1, 2=2, 3=3)

---

#### CN-E2E-03 - Visualizar paginacao simplex no frontend

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-03 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

**Pre-condicoes:**
- Livro simplex com 5 paginas

**Passos:**
1. Acessar detalhes do livro
2. Visualizar grid de paginas
3. Clicar em "Visualizar Paginacao"
4. Navegar entre paginas usando setas

**Resultado Esperado:**
- Grid exibe todas as 5 paginas
- Cada card mostra:
  - Miniatura da imagem
  - "Pagina X"
  - "Folha X"
  - Icone de "FRENTE"
- Navegacao funcional
- Indicador de pagina atual

---

## UC02 - Validar Insercao Duplex

### Happy Path

#### CN-E2E-04 - Criar livro duplex e inserir frente e verso

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-04 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

**Pre-condicoes:**
- Usuario autenticado como administrador

**Passos:**
1. Criar novo livro com tipo "DUPLEX"
2. Clicar em "Adicionar Pagina"
3. Sistema exibe formulario com opcao "Lado"
4. Selecionar "FRENTE"
5. Fazer upload de imagem
6. Confirmar insercao
7. Clicar em "Adicionar Pagina" novamente
8. Sistema sugere "VERSO" para folha 1
9. Fazer upload de verso
10. Confirmar insercao

**Resultado Esperado:**
- Livro criado como DUPLEX
- Lista exibe:
  - Pagina 1 - Folha 1 - FRENTE
  - Pagina 2 - Folha 1 - VERSO
- Interface agrupa visualmente frente e verso
- Estado da folha 1: COMPLETA
- Proxima pagina: 3 (Folha 2 - FRENTE)

**Validacoes no Banco:**
- Pagina 1: lado = FRENTE, numero_folha = 1
- Pagina 2: lado = VERSO, numero_folha = 1
- Calculo correto: pag 1 = (1-1)*2+1, pag 2 = 1*2

---

#### CN-E2E-05 - Marcar verso como em branco em livro duplex

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-05 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC02 - FA01 |
| **Prioridade** | Alta |

**Pre-condicoes:**
- Livro duplex com folha 1 completa (frente + verso)
- Folha 2 com apenas frente (pagina 3)

**Passos:**
1. Acessar detalhes do livro duplex
2. Visualizar folha 2 incompleta (alerta visual)
3. Clicar em "Adicionar Verso" ou "Completar Folha"
4. Selecionar opcao "Marcar verso em branco"
5. Sistema solicita confirmacao
6. Confirmar

**Resultado Esperado:**
- Interface exibe folha 2 como VERSO_EM_BRANCO
- Card do verso mostra icone de "pagina em branco"
- Estado da folha: VERSO_EM_BRANCO
- Sistema permite inserir folha 3 (pagina 5)
- Nenhum upload de imagem foi necessario

**Validacoes no Banco:**
- Pagina 4 criada com verso_em_branco = true
- estado_folha = VERSO_EM_BRANCO

---

#### CN-E2E-06 - Inserir multiplas folhas duplex completas

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-06 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

**Pre-condicoes:**
- Livro duplex vazio

**Passos:**
1. Inserir Folha 1 - Frente (Pag 1)
2. Inserir Folha 1 - Verso (Pag 2)
3. Inserir Folha 2 - Frente (Pag 3)
4. Inserir Folha 2 - Verso (Pag 4)
5. Inserir Folha 3 - Frente (Pag 5)
6. Inserir Folha 3 - Verso (Pag 6)
7. Visualizar lista completa

**Resultado Esperado:**
- 6 paginas exibidas em ordem
- Agrupamento visual por folha:
  - Folha 1: [Pag 1 - FRENTE] [Pag 2 - VERSO]
  - Folha 2: [Pag 3 - FRENTE] [Pag 4 - VERSO]
  - Folha 3: [Pag 5 - FRENTE] [Pag 6 - VERSO]
- Todas as folhas com estado COMPLETA
- Interface sugere Folha 4 - Frente (Pag 7)

---

## UC03 - Detectar Lacunas de Paginacao

### Happy Path

#### CN-E2E-07 - Executar verificacao de integridade via interface

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-07 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

**Pre-condicoes:**
- Livro com paginas 1, 2, 3, 5, 6 (falta pagina 4)

**Passos:**
1. Acessar detalhes do livro
2. Clicar em "Verificar Integridade"
3. Sistema executa analise
4. Exibe relatorio de inconsistencias

**Resultado Esperado:**
- Interface exibe alerta visual
- Relatorio mostra:
  - Status: INCONSISTENCIAS ENCONTRADAS
  - Lacunas Detectadas:
    - Pagina 4: FALTANTE (Severidade: ALTA)
  - Recomendacoes:
    - "Inserir pagina 4 ou ajustar numeracao"
- Opcoes de acao:
  - Inserir pagina faltante
  - Renumerar sequencia
  - Marcar como intencional
- Badge vermelho no menu do livro

**Validacoes no Banco:**
- Registro de verificacao criado
- Log de auditoria com timestamp

---

#### CN-E2E-08 - Visualizar alerta de verso faltante em duplex

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-08 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

**Pre-condicoes:**
- Livro duplex
- Folha 3 com frente (pag 5), sem verso (pag 6)

**Passos:**
1. Acessar lista de paginas
2. Visualizar folha 3
3. Sistema exibe alerta automatico

**Resultado Esperado:**
- Card da folha 3 com borda amarela (alerta)
- Mensagem: "Verso faltante"
- Botoes visiveis:
  - "Adicionar Verso"
  - "Marcar como em branco"
- Contador de inconsistencias: 1
- Severidade: MEDIA

---

## Validacoes de Interface

#### CN-E2E-09 - Interface bloqueia insercao de verso em livro simplex

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-09 |
| **Categoria** | Validacao |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Critica |

**Pre-condicoes:**
- Livro simplex criado

**Passos:**
1. Acessar "Adicionar Pagina"
2. Verificar formulario

**Resultado Esperado:**
- Campo "Lado" NAO existe ou esta oculto
- Apenas opcao "FRENTE" disponivel (implicitamente)
- Nenhum checkbox ou radio para selecionar verso
- Tooltip explica: "Livro simplex: apenas frente"

---

#### CN-E2E-10 - Interface impede verso sem frente em duplex

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-10 |
| **Categoria** | Validacao |
| **UC Relacionado** | UC02 - EX01 |
| **Prioridade** | Critica |

**Pre-condicoes:**
- Livro duplex vazio

**Passos:**
1. Clicar em "Adicionar Pagina"
2. Tentar selecionar "VERSO"

**Resultado Esperado:**
- Interface bloqueia opcao "VERSO" (desabilitada)
- Mensagem: "Insira a frente primeiro"
- Apenas "FRENTE" selecionavel
- Usuario forcado a seguir sequencia

---

#### CN-E2E-11 - Alerta ao tentar pular folha em duplex

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-11 |
| **Categoria** | Validacao |
| **UC Relacionado** | UC02 - EX03 |
| **Prioridade** | Alta |

**Pre-condicoes:**
- Livro duplex com folhas 1 e 2 completas
- Proxima esperada: Folha 3

**Passos:**
1. Clicar em "Adicionar Pagina"
2. Tentar inserir manualmente folha 5 (pulando 3 e 4)
3. Sistema exibe modal de alerta

**Resultado Esperado:**
- Modal de aviso:
  - "Lacuna detectada: folhas 3 e 4 faltantes"
  - "Deseja continuar mesmo assim?"
  - Botoes: [Cancelar] [Continuar]
- Se cancelar: volta ao formulario
- Se continuar: cria com alerta registrado

---

#### CN-E2E-12 - Interface exibe calculo de paginacao duplex

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-12 |
| **Categoria** | Validacao |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

**Pre-condicoes:**
- Livro duplex com 2 folhas completas (4 paginas)

**Passos:**
1. Clicar em "Adicionar Pagina"
2. Visualizar sugestao automatica

**Resultado Esperado:**
- Formulario pre-preenche:
  - Folha: 3
  - Lado: FRENTE
  - Numero da pagina: 5
- Tooltip mostra calculo: "(folha 3 - 1) * 2 + 1 = 5"
- Usuario pode aceitar ou ajustar manualmente

---

#### CN-E2E-13 - Prevencao de pagina duplicada via UI

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-13 |
| **Categoria** | Validacao |
| **UC Relacionado** | UC01 - EX02 |
| **Prioridade** | Alta |

**Pre-condicoes:**
- Livro com paginas 1 a 10

**Passos:**
1. Clicar em "Adicionar Pagina"
2. Inserir manualmente numero_pagina = 5 (ja existe)
3. Fazer upload de imagem
4. Tentar salvar

**Resultado Esperado:**
- Sistema bloqueia salvamento
- Mensagem de erro: "Numero de pagina 5 ja existe"
- Sugestao: "Proxima pagina disponivel: 11"
- Campo numero_pagina destacado em vermelho
- Focus retorna ao campo

---

## Fluxos Completos

#### CN-E2E-14 - Fluxo completo: Criar livro simplex com 10 paginas

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-14 |
| **Categoria** | Fluxo Completo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

**Pre-condicoes:**
- Usuario autenticado
- 10 imagens de teste preparadas

**Passos:**
1. Login como administrador
2. Navegar para "Gestao de Livros"
3. Criar novo livro tipo SIMPLEX
4. Loop de 10 iteracoes:
   - Clicar "Adicionar Pagina"
   - Upload de imagem
   - Confirmar
5. Executar "Verificar Integridade"
6. Visualizar relatorio

**Resultado Esperado:**
- Livro criado com 10 paginas
- Todas numeradas de 1 a 10
- Verificacao retorna: "SEM INCONSISTENCIAS"
- Performance total < 30 segundos

**Validacoes no Banco:**
- 10 registros de paginas
- Todos lado = FRENTE
- numero_pagina = numero_folha
- tenant_id consistente

---

#### CN-E2E-15 - Fluxo completo: Criar livro duplex com 5 folhas completas

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-15 |
| **Categoria** | Fluxo Completo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

**Pre-condicoes:**
- Usuario autenticado
- 10 imagens (5 frentes, 5 versos)

**Passos:**
1. Criar livro DUPLEX
2. Loop para 5 folhas:
   - Inserir FRENTE
   - Inserir VERSO
3. Visualizar paginacao no frontend
4. Verificar integridade

**Resultado Esperado:**
- 5 folhas completas (10 paginas)
- Numeracao correta:
  - Folha 1: Pag 1, 2
  - Folha 2: Pag 3, 4
  - ...
  - Folha 5: Pag 9, 10
- Status: SEM INCONSISTENCIAS
- Interface agrupa corretamente

---

#### CN-E2E-16 - Fluxo completo: Detectar e corrigir lacuna

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-16 |
| **Categoria** | Fluxo Completo |
| **UC Relacionado** | UC03, UC04 |
| **Prioridade** | Critica |

**Pre-condicoes:**
- Livro com paginas 1, 2, 3, 5, 6 (falta 4)

**Passos:**
1. Acessar livro
2. Sistema exibe alerta automatico de lacuna
3. Clicar em "Verificar Integridade"
4. Visualizar relatorio com pagina 4 faltante
5. Clicar em "Inserir Pagina Faltante"
6. Fazer upload da pagina 4
7. Confirmar
8. Executar nova verificacao

**Resultado Esperado:**
- Primeira verificacao: 1 lacuna detectada
- Pagina 4 inserida com sucesso
- Segunda verificacao: SEM INCONSISTENCIAS
- Alerta removido da interface
- Auditoria registrada

---

#### CN-E2E-17 - Fluxo completo: Marcar verso em branco e continuar

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-17 |
| **Categoria** | Fluxo Completo |
| **UC Relacionado** | UC02 - FA01 |
| **Prioridade** | Alta |

**Pre-condicoes:**
- Livro duplex com folha 1 completa
- Folha 2 com frente (pag 3)

**Passos:**
1. Visualizar folha 2 incompleta
2. Clicar em "Marcar verso em branco"
3. Confirmar acao
4. Inserir folha 3 frente (pag 5)
5. Inserir folha 3 verso (pag 6)
6. Verificar integridade

**Resultado Esperado:**
- Folha 2 com estado VERSO_EM_BRANCO
- Folha 3 completa (COMPLETA)
- Total: 5 paginas (pag 4 em branco)
- Interface diferencia visualmente pagina em branco
- Verificacao aceita verso em branco como valido

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | Tempo Estimado |
|---------|-----|-----------|------------|----------------|
| CN-E2E-01 | UC01 | Happy Path | Critica | 3 min |
| CN-E2E-02 | UC01 | Happy Path | Critica | 4 min |
| CN-E2E-03 | UC01 | Happy Path | Alta | 2 min |
| CN-E2E-04 | UC02 | Happy Path | Critica | 4 min |
| CN-E2E-05 | UC02 | Happy Path | Alta | 3 min |
| CN-E2E-06 | UC02 | Happy Path | Alta | 5 min |
| CN-E2E-07 | UC03 | Happy Path | Critica | 3 min |
| CN-E2E-08 | UC03 | Happy Path | Alta | 2 min |
| CN-E2E-09 | UC01 | Validacao | Critica | 1 min |
| CN-E2E-10 | UC02 | Validacao | Critica | 2 min |
| CN-E2E-11 | UC02 | Validacao | Alta | 2 min |
| CN-E2E-12 | UC02 | Validacao | Media | 2 min |
| CN-E2E-13 | UC01 | Validacao | Alta | 2 min |
| CN-E2E-14 | UC01 | Fluxo Completo | Alta | 10 min |
| CN-E2E-15 | UC02 | Fluxo Completo | Alta | 12 min |
| CN-E2E-16 | UC03, UC04 | Fluxo Completo | Critica | 8 min |
| CN-E2E-17 | UC02 | Fluxo Completo | Alta | 6 min |

**Tempo Total Estimado:** ~71 minutos

---

## Configuracao do Ambiente E2E

### Requisitos

```yaml
Framework: Cypress 13+ ou Playwright 1.40+
Banco de Dados: PostgreSQL 15+ (instancia de teste)
Backend: API REST em execucao
Frontend: Aplicacao React/Vue rodando
Dados de Teste: Scripts de seed para popular DB
Cleanup: Scripts de limpeza pos-teste
```

### Estrutura de Dados de Teste

```javascript
// Exemplo de fixture Cypress
{
  "livroSimplex": {
    "titulo": "Livro Teste Simplex E2E",
    "tipo_paginacao": "SIMPLEX",
    "tenant_id": "test-tenant-001"
  },
  "livroDuplex": {
    "titulo": "Livro Teste Duplex E2E",
    "tipo_paginacao": "DUPLEX",
    "tenant_id": "test-tenant-001"
  },
  "imagensTeste": [
    "fixtures/pagina-01.jpg",
    "fixtures/pagina-02.jpg"
  ]
}
```

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
