# Casos de Uso - RF070

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF070 - Abertura com Serie
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Vincular Livro a Serie | Sistema vincula livro a serie na abertura |
| UC02 | Validar Unicidade na Serie | Sistema valida numero unico por serie |
| UC03 | Listar Livros por Serie | Usuario visualiza livros de uma serie |
| UC04 | Transferir Livro entre Series | Admin move livro para outra serie |

---

## UC01 - Vincular Livro a Serie

### Descricao
Sistema vincula obrigatoriamente o livro a uma serie no momento da abertura.

### Atores
- Administrador do Cartorio
- Sistema

### Pre-condicoes
- Serie existe e esta ativa
- Usuario com permissao de abertura de livros

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Admin inicia abertura de livro | - |
| 2 | - | Carrega series disponiveis da competencia |
| 3 | - | Pre-seleciona serie padrao (se existir) |
| 4 | Admin seleciona serie | - |
| 5 | - | Valida serie selecionada |
| 6 | - | Sugere proximo numero na serie |
| 7 | Admin continua abertura | - |
| 8 | - | Vincula livro a serie |
| 9 | - | Define namespace de armazenamento |

### Hierarquia de Armazenamento

```
/tenant_id/
    /competencia/
        /serie_codigo/
            /tipo_livro/
                /livro_numero/
                    /paginas/
                    /termos/
                    /metadata.json
```

### Exemplo de Namespace

```
/uuid-tenant-123/
    /CIVIL/
        /SEDE/
            /LIVRO_A/
                /001/
                    /paginas/
                    /termos/
        /DISTRITO-01/
            /LIVRO_A/
                /001/  (mesmo numero, serie diferente)
                    /paginas/
```

### Fluxos Alternativos

**FA01 - Serie Unica**
- **Condicao:** Competencia tem apenas uma serie
- **Acao:** Sistema seleciona automaticamente

**FA02 - Criar Nova Serie**
- **Condicao:** Admin precisa de nova serie
- **Acao:** Link para criacao de serie (RF005)

### Excecoes

**EX01 - Sem Series**
- **Condicao:** Competencia sem series ativas
- **Acao:** Sistema bloqueia "Crie uma serie antes de abrir livros"

**EX02 - Serie Inativa**
- **Condicao:** Serie selecionada foi desativada
- **Acao:** Sistema bloqueia e atualiza lista

### Pos-condicoes
- Livro vinculado a serie
- Namespace de armazenamento definido

### Regras de Negocio Aplicaveis
- RN-070.1: Vinculacao obrigatoria a serie

---

## UC02 - Validar Unicidade na Serie

### Descricao
Sistema valida que o numero do livro e unico dentro da serie.

### Atores
- Sistema (automatico)

### Pre-condicoes
- Livro sendo criado ou editado
- Serie selecionada

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Recebe numero e serie do livro |
| 2 | - | Busca livros existentes na serie |
| 3 | - | Verifica se numero ja existe |
| 4 | - | Numero unico: permite operacao |
| 5 | - | Numero duplicado: bloqueia |

### Regra de Unicidade

```
UNIQUE(tenant_id, competencia_id, serie_id, tipo_livro_id, numero)

Exemplo Valido:
- Serie SEDE: Livro A 001 ✓
- Serie SEDE: Livro A 002 ✓
- Serie DISTRITO: Livro A 001 ✓ (serie diferente)

Exemplo Invalido:
- Serie SEDE: Livro A 001 (ja existe) ✗
```

### Fluxos Alternativos

**FA01 - Sugestao de Numero**
- **Condicao:** Admin nao informou numero
- **Acao:** Sistema sugere proximo disponivel na serie

### Excecoes

**EX01 - Numero Duplicado**
- **Condicao:** Numero ja existe na serie
- **Acao:** Sistema exibe "Numero ja utilizado nesta serie"

### Pos-condicoes
- Unicidade garantida
- Operacao permitida ou bloqueada

### Regras de Negocio Aplicaveis
- RN-070.2: Numero unico por serie

---

## UC03 - Listar Livros por Serie

### Descricao
Usuario visualiza lista de livros filtrada por serie.

### Atores
- Usuario Autenticado

### Pre-condicoes
- Usuario com acesso a competencia
- Series existem

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa listagem de livros | - |
| 2 | Seleciona serie no filtro | - |
| 3 | - | Filtra livros pela serie |
| 4 | - | Exibe lista filtrada |

### Filtros de Serie

| Opcao | Comportamento |
|-------|---------------|
| Todas | Exibe livros de todas as series |
| Serie Especifica | Filtra pela serie |
| Serie Padrao | Pre-filtra pela serie padrao |

### Visualizacao Agrupada

```
Serie: SEDE
├── Livro A - 001 (Aberto)
├── Livro A - 002 (Fechado)
└── Livro B - 001 (Aberto)

Serie: DISTRITO-01
├── Livro A - 001 (Aberto)
└── Livro A - 002 (Aberto)
```

### Fluxos Alternativos

**FA01 - Visualizacao em Arvore**
- **Condicao:** Usuario seleciona visualizacao em arvore
- **Acao:** Sistema agrupa por serie e tipo

### Excecoes

Nenhuma

### Pos-condicoes
- Lista filtrada exibida

### Regras de Negocio Aplicaveis
- RN-070.3: Livros organizados por serie

---

## UC04 - Transferir Livro entre Series

### Descricao
Administrador move livro de uma serie para outra.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Livro existe
- Usuario com permissao de gestao de series
- Serie destino existe e esta ativa

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Seleciona livro e clica em "Transferir" | - |
| 2 | - | Exibe formulario de transferencia |
| 3 | Seleciona serie destino | - |
| 4 | - | Valida numero na serie destino |
| 5 | Informa justificativa | - |
| 6 | Confirma transferencia | - |
| 7 | - | Move arquivos para novo namespace |
| 8 | - | Atualiza referencias |
| 9 | - | Registra historico |
| 10 | - | Exibe confirmacao |

### Campos do Formulario

| Campo | Tipo | Obrigatorio |
|-------|------|-------------|
| Serie Origem | Readonly | - |
| Serie Destino | Select | Sim |
| Manter Numero | Checkbox | Nao |
| Novo Numero | Numero | Se nao manter |
| Justificativa | Textarea | Sim |

### Fluxos Alternativos

**FA01 - Conflito de Numero**
- **Condicao:** Numero ja existe na serie destino
- **Acao:** Sistema solicita novo numero

### Excecoes

**EX01 - Livro Aberto com Atos**
- **Condicao:** Livro tem atos registrados
- **Acao:** Sistema alerta sobre impacto

### Pos-condicoes
- Livro na nova serie
- Arquivos movidos
- Historico registrado

### Regras de Negocio Aplicaveis
- RN-005.4: Transferencias com rastreabilidade

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-070.1 | RF005 | CN01-CN10 |
| UC02 | RN-070.2 | UC01 | CN11-CN18 |
| UC03 | RN-070.3 | UC01 | CN19-CN25 |
| UC04 | RN-005.4 | UC01 | CN26-CN35 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
