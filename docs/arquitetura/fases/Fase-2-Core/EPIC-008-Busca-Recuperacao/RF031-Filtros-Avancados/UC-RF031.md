# Casos de Uso - RF031

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF031 - Filtros Avancados
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Aplicar Filtro por Tipo | Usuario filtra por tipo de documento |
| UC02 | Filtrar por Data | Usuario define intervalo de datas |
| UC03 | Filtrar por Livro/Pagina | Usuario localiza por posicao |
| UC04 | Combinar Filtros | Usuario aplica multiplos filtros |
| UC05 | Salvar Preset de Filtros | Usuario salva combinacao frequente |

---

## UC01 - Aplicar Filtro por Tipo

### Descricao
Usuario filtra resultados por tipo de documento.

### Atores
- Usuario Autenticado

### Pre-condicoes
- Busca realizada ou tela de busca acessada

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario acessa painel de filtros | - |
| 2 | - | Exibe filtros disponiveis |
| 3 | Usuario seleciona tipo(s) | - |
| 4 | - | Aplica filtro imediatamente |
| 5 | - | Atualiza contagem de resultados |
| 6 | - | Recarrega lista filtrada |

### Painel de Filtros

```
┌─────────────────────────────────────────┐
│ FILTROS                          [Limpar]│
├─────────────────────────────────────────┤
│ Tipo de Documento                        │
│ ┌─────────────────────────────────────┐ │
│ │ [x] Certidao de Nascimento (523)    │ │
│ │ [x] Certidao de Casamento (312)     │ │
│ │ [ ] Certidao de Obito (89)          │ │
│ │ [ ] Escritura (1.245)               │ │
│ │ [ ] Procuracao (456)                │ │
│ │ [ ] Outros (234)                    │ │
│ └─────────────────────────────────────┘ │
│                                         │
│ Competencia                             │
│ [CIVIL            v]                    │
│                                         │
│ Livro                                   │
│ [Todos            v]                    │
└─────────────────────────────────────────┘
```

### Tipos Disponiveis

| Competencia | Tipos |
|-------------|-------|
| CIVIL | Nascimento, Casamento, Obito, Emancipacao |
| NOTAS | Escritura, Procuracao, Ata, Testamento |
| RTD | Titulo, Documento, Contrato |
| PROTESTO | Titulo Protestado, Cancelamento |
| IMOVEIS | Matricula, Averbacao, Registro |

### Comportamento dos Filtros

| Acao | Resultado |
|------|-----------|
| Selecionar tipo | Filtra imediatamente |
| Deselecionar tipo | Remove do filtro |
| Selecionar multiplos | OR entre tipos |
| Nenhum selecionado | Mostra todos |

### Fluxos Alternativos

**FA01 - Filtro por Faceta**
- **Condicao:** Usuario clica na contagem
- **Acao:** Sistema filtra por aquele tipo

### Excecoes

**EX01 - Tipo Sem Resultados**
- **Condicao:** Nenhum doc do tipo na busca
- **Acao:** Sistema exibe tipo desabilitado

### Pos-condicoes
- Filtro aplicado
- Resultados atualizados

### Regras de Negocio Aplicaveis
- RN-031.1: Filtro por tipo

---

## UC02 - Filtrar por Data

### Descricao
Usuario define intervalo de datas para filtrar resultados.

### Atores
- Usuario Autenticado

### Pre-condicoes
- Filtros acessiveis

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario acessa filtro de data | - |
| 2 | - | Exibe opcoes de periodo |
| 3 | Usuario seleciona periodo ou customiza | - |
| 4 | - | Aplica filtro |
| 5 | - | Atualiza resultados |

### Filtro de Data

```
┌─────────────────────────────────────────┐
│ Data do Registro                        │
├─────────────────────────────────────────┤
│ Periodos Rapidos:                       │
│ (●) Qualquer data                       │
│ ( ) Hoje                                │
│ ( ) Ultima semana                       │
│ ( ) Ultimo mes                          │
│ ( ) Ultimo ano                          │
│ ( ) Personalizado                       │
│                                         │
│ ┌─────────────────────────────────────┐ │
│ │ De: [01/01/2024    ] 📅             │ │
│ │ Ate: [31/12/2024   ] 📅             │ │
│ └─────────────────────────────────────┘ │
│                                         │
│ [Aplicar]                               │
└─────────────────────────────────────────┘
```

### Campos de Data Filtráveis

| Campo | Descricao |
|-------|-----------|
| data_registro | Data do ato |
| data_criacao | Data de upload |
| data_evento | Data do evento (nascimento, etc) |
| data_indexacao | Data de indexacao |

### Periodos Pre-Definidos

| Periodo | Intervalo |
|---------|-----------|
| Hoje | Data atual |
| Ontem | D-1 |
| Ultima Semana | D-7 a D |
| Ultimo Mes | D-30 a D |
| Ultimo Trimestre | D-90 a D |
| Ultimo Ano | D-365 a D |
| Este Ano | 01/01/YYYY a hoje |
| Ano Anterior | 01/01/YYYY-1 a 31/12/YYYY-1 |

### Fluxos Alternativos

**FA01 - Apenas Data Inicial**
- **Condicao:** Usuario define so "De"
- **Acao:** Sistema filtra de data ate hoje

**FA02 - Apenas Data Final**
- **Condicao:** Usuario define so "Ate"
- **Acao:** Sistema filtra do inicio ate data

### Excecoes

**EX01 - Data Invalida**
- **Condicao:** Data futura ou impossivel
- **Acao:** Sistema alerta e nao aplica

**EX02 - Intervalo Invertido**
- **Condicao:** Data inicial > final
- **Acao:** Sistema corrige automaticamente

### Pos-condicoes
- Filtro de data aplicado
- Resultados no periodo

### Regras de Negocio Aplicaveis
- RN-031.2: Filtro por data

---

## UC03 - Filtrar por Livro/Pagina

### Descricao
Usuario localiza documentos por livro e intervalo de paginas.

### Atores
- Usuario Autenticado

### Pre-condicoes
- Filtros acessiveis
- Livros cadastrados

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario acessa filtro de livro | - |
| 2 | - | Lista livros disponiveis |
| 3 | Usuario seleciona livro | - |
| 4 | - | Habilita filtro de paginas |
| 5 | Usuario define intervalo de paginas | - |
| 6 | - | Aplica filtro |

### Filtro de Localizacao

```
┌─────────────────────────────────────────┐
│ Localizacao no Livro                    │
├─────────────────────────────────────────┤
│ Competencia:                            │
│ [CIVIL               v]                 │
│                                         │
│ Serie (Acervo):                         │
│ [SEDE                v]                 │
│                                         │
│ Livro:                                  │
│ [A-001 (Nascimentos) v]                 │
│                                         │
│ Intervalo de Paginas:                   │
│ ┌─────────────────────────────────────┐ │
│ │ De: [1        ] Ate: [100      ]    │ │
│ └─────────────────────────────────────┘ │
│                                         │
│ [ ] Incluir livros fechados             │
│                                         │
│ [Aplicar]                               │
└─────────────────────────────────────────┘
```

### Hierarquia de Selecao

```
Competencia
    └── Serie
        └── Livro
            └── Intervalo de Paginas
```

### Livros por Competencia

| Competencia | Livros |
|-------------|--------|
| CIVIL | A (Nascimento), B (Casamento), C (Obito), D (Proclamas) |
| NOTAS | N (Notas), NE (Escrituras) |
| RTD | RTD-PJ, RTD-PF |
| PROTESTO | P (Protestos) |
| IMOVEIS | Matricula, Transcricao |

### Fluxos Alternativos

**FA01 - Busca por Numero de Livro**
- **Condicao:** Usuario digita numero
- **Acao:** Sistema filtra dropdown

**FA02 - Todos os Livros da Serie**
- **Condicao:** Usuario seleciona serie sem livro
- **Acao:** Sistema filtra todos livros da serie

### Excecoes

**EX01 - Pagina Inexistente**
- **Condicao:** Intervalo alem do livro
- **Acao:** Sistema ajusta para max do livro

### Pos-condicoes
- Filtro de livro/pagina aplicado
- Resultados localizados

### Regras de Negocio Aplicaveis
- RN-031.3: Filtro por localizacao

---

## UC04 - Combinar Filtros

### Descricao
Usuario aplica multiplos filtros simultaneamente.

### Atores
- Usuario Autenticado

### Pre-condicoes
- Multiplos filtros disponiveis

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario aplica primeiro filtro | - |
| 2 | - | Atualiza resultados |
| 3 | Usuario aplica segundo filtro | - |
| 4 | - | Combina com AND |
| 5 | - | Atualiza resultados |
| 6 | Usuario continua adicionando | - |

### Combinacao de Filtros

```
┌─────────────────────────────────────────────────────────────────────┐
│ Filtros Ativos: 4                                    [Limpar Todos] │
├─────────────────────────────────────────────────────────────────────┤
│ [Nascimento ✕] [Casamento ✕] [2024 ✕] [Livro A-001 ✕]              │
├─────────────────────────────────────────────────────────────────────┤
│ Query Resultante:                                                   │
│ tipo:(NASCIMENTO OR CASAMENTO) AND data:[2024-01-01 TO 2024-12-31] │
│ AND livro:A-001                                                     │
├─────────────────────────────────────────────────────────────────────┤
│ Resultados: 234 documentos                                          │
└─────────────────────────────────────────────────────────────────────┘
```

### Logica de Combinacao

| Filtros | Logica |
|---------|--------|
| Dentro do mesmo tipo | OR |
| Entre tipos diferentes | AND |
| Com busca textual | AND |

### Exemplo de Combinacao

```
Filtros Selecionados:
- Tipo: Nascimento, Casamento
- Data: 2024
- Livro: A-001

Query Gerada:
(tipo:NASCIMENTO OR tipo:CASAMENTO)
AND (data:[2024-01-01 TO 2024-12-31])
AND (livro:A-001)
```

### Indicador Visual

```
Busca: "joao silva"
┌─────────────────────────────────────────────────────────┐
│ Filtros:                                                │
│ 📋 Tipo: Nascimento, Casamento                         │
│ 📅 Data: 01/01/2024 - 31/12/2024                       │
│ 📚 Livro: A-001                                        │
│ 📄 Paginas: 1-100                                      │
│                                                         │
│ Resultados: 23 de 1.234 documentos                     │
└─────────────────────────────────────────────────────────┘
```

### Fluxos Alternativos

**FA01 - Remover Filtro Individual**
- **Condicao:** Usuario clica no X do filtro
- **Acao:** Sistema remove e reaplica outros

### Excecoes

**EX01 - Combinacao Sem Resultados**
- **Condicao:** Filtros muito restritivos
- **Acao:** Sistema alerta e sugere relaxar

### Pos-condicoes
- Filtros combinados
- Resultados refinados

### Regras de Negocio Aplicaveis
- RN-031.4: Combinacao de filtros

---

## UC05 - Salvar Preset de Filtros

### Descricao
Usuario salva combinacao de filtros para reutilizacao.

### Atores
- Usuario Autenticado

### Pre-condicoes
- Filtros aplicados
- Usuario autenticado

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario aplica filtros desejados | - |
| 2 | Clica em "Salvar Filtros" | - |
| 3 | - | Exibe formulario |
| 4 | Usuario nomeia preset | - |
| 5 | Usuario confirma | - |
| 6 | - | Salva preset |
| 7 | - | Adiciona ao menu de filtros |

### Interface de Preset

```
┌─────────────────────────────────────────────────────────┐
│ Salvar Preset de Filtros                                │
├─────────────────────────────────────────────────────────┤
│ Filtros a Salvar:                                       │
│ • Tipo: Nascimento, Casamento                          │
│ • Data: 2024                                           │
│ • Livro: A-001                                         │
│                                                         │
│ Nome do Preset:                                         │
│ [Certidoes Civil 2024 - Livro A      ]                 │
│                                                         │
│ [ ] Compartilhar com equipe                            │
│                                                         │
│ [Cancelar]                              [Salvar]        │
└─────────────────────────────────────────────────────────┘
```

### Menu de Presets

```
┌─────────────────────────────────────────────────────────┐
│ Meus Presets de Filtros                                │
├─────────────────────────────────────────────────────────┤
│ ★ Certidoes Civil 2024 - Livro A            [Aplicar] │
│ ★ Escrituras do Mes                          [Aplicar] │
│ ★ Todos Pendentes de Indexacao              [Aplicar] │
├─────────────────────────────────────────────────────────┤
│ Presets da Equipe                                       │
│ 👥 Buscas Diarias - Admin                   [Aplicar] │
│ 👥 Verificacao Semanal                      [Aplicar] │
└─────────────────────────────────────────────────────────┘
```

### Estrutura do Preset

```json
{
  "id": "uuid",
  "usuario_id": "uuid",
  "nome": "Certidoes Civil 2024 - Livro A",
  "filtros": {
    "tipos": ["NASCIMENTO", "CASAMENTO"],
    "data_inicio": "2024-01-01",
    "data_fim": "2024-12-31",
    "livro_id": "uuid-livro-a-001",
    "competencia": "CIVIL"
  },
  "compartilhado": false,
  "criado_em": "2025-11-30T14:00:00Z"
}
```

### Fluxos Alternativos

**FA01 - Editar Preset**
- **Condicao:** Usuario quer alterar
- **Acao:** Sistema permite edicao

**FA02 - Preset Compartilhado**
- **Condicao:** Admin compartilha
- **Acao:** Sistema disponibiliza para equipe

### Excecoes

**EX01 - Nome Duplicado**
- **Condicao:** Preset com mesmo nome
- **Acao:** Sistema alerta e sugere outro nome

### Pos-condicoes
- Preset salvo
- Disponivel para aplicacao rapida

### Regras de Negocio Aplicaveis
- RN-031.5: Presets de filtros

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-031.1 | RF030 | CN01-CN12 |
| UC02 | RN-031.2 | RF030 | CN13-CN25 |
| UC03 | RN-031.3 | RF030 | CN26-CN38 |
| UC04 | RN-031.4 | UC01, UC02, UC03 | CN39-CN50 |
| UC05 | RN-031.5 | UC04 | CN51-CN60 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
