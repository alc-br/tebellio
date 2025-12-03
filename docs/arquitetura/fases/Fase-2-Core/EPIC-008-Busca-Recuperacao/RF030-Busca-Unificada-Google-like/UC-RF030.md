# Casos de Uso - RF030

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF030 - Busca Unificada (Google-like)
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Realizar Busca Simples | Usuario busca por termo unico |
| UC02 | Busca por Operadores | Usuario usa operadores logicos |
| UC03 | Busca com Sugestoes | Sistema sugere termos durante digitacao |
| UC04 | Exibir Resultados | Sistema exibe resultados ranqueados |
| UC05 | Salvar Busca Favorita | Usuario salva busca para reutilizacao |

---

## UC01 - Realizar Busca Simples

### Descricao
Usuario realiza busca digitando termos em campo unico estilo Google.

### Atores
- Usuario Autenticado

### Pre-condicoes
- Usuario logado
- Indice de busca disponivel

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario acessa tela principal | - |
| 2 | - | Exibe campo de busca centralizado |
| 3 | Usuario digita termo de busca | - |
| 4 | Usuario pressiona Enter ou clica em Buscar | - |
| 5 | - | Processa busca no Elasticsearch |
| 6 | - | Ranqueia resultados por relevancia |
| 7 | - | Exibe resultados |

### Interface de Busca

```
┌─────────────────────────────────────────────────────────────────────────┐
│                                                                         │
│                        GED Notarial                                     │
│                                                                         │
│            ┌─────────────────────────────────────────────────┐          │
│            │ Joao da Silva                                🔍│          │
│            └─────────────────────────────────────────────────┘          │
│                                                                         │
│            Buscar em: (●) Todos ( ) Atos ( ) Documentos                │
│                                                                         │
│            Dica: Use aspas para busca exata "joao da silva"            │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Tipos de Busca

| Tipo | Exemplo | Descricao |
|------|---------|-----------|
| Termo unico | joao | Busca em todos os campos |
| Multiplos termos | joao silva | AND implicito |
| Frase exata | "joao da silva" | Match exato |
| Parcial | joa* | Prefixo wildcard |
| Campo especifico | nome:joao | Busca em campo |

### Campos Pesquisados

| Campo | Peso | Descricao |
|-------|------|-----------|
| nome | 5x | Nomes de pessoas |
| conteudo_ocr | 3x | Texto do documento |
| numero_registro | 4x | Numero do ato |
| livro | 3x | Identificacao do livro |
| metadados | 2x | Campos indexados |

### Fluxos Alternativos

**FA01 - Busca Vazia**
- **Condicao:** Usuario nao digitou nada
- **Acao:** Sistema lista documentos recentes

**FA02 - Sem Resultados**
- **Condicao:** Nenhum match encontrado
- **Acao:** Sistema sugere termos alternativos

### Excecoes

**EX01 - Timeout de Busca**
- **Condicao:** Busca demora > 30s
- **Acao:** Sistema exibe mensagem e tenta simplificar

### Pos-condicoes
- Resultados exibidos
- Busca registrada no historico

### Regras de Negocio Aplicaveis
- RN-030.1: Busca unificada

---

## UC02 - Busca por Operadores

### Descricao
Usuario utiliza operadores logicos para refinar busca.

### Atores
- Usuario Autenticado

### Pre-condicoes
- Usuario conhece operadores
- Campo de busca acessivel

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario digita busca com operadores | - |
| 2 | - | Parseia expressao |
| 3 | - | Monta query Elasticsearch |
| 4 | - | Executa busca |
| 5 | - | Exibe resultados |

### Operadores Suportados

| Operador | Sintaxe | Exemplo | Descricao |
|----------|---------|---------|-----------|
| AND | termo1 AND termo2 | joao AND silva | Ambos termos |
| OR | termo1 OR termo2 | joao OR jose | Qualquer termo |
| NOT | NOT termo | joao NOT silva | Exclui termo |
| Frase | "termo1 termo2" | "joao silva" | Frase exata |
| Campo | campo:termo | nome:joao | Campo especifico |
| Range | campo:[val1 TO val2] | data:[2024-01-01 TO 2024-12-31] | Intervalo |
| Wildcard | termo* | joa* | Prefixo |
| Fuzzy | termo~ | joao~ | Aproximado |
| Boost | termo^2 | joao^2 | Aumenta relevancia |
| Grupo | (termo1 OR termo2) | (joao OR jose) AND silva | Agrupa |

### Exemplos de Busca Avancada

| Busca | Significado |
|-------|-------------|
| nome:joao AND tipo:NASCIMENTO | Certidoes de nascimento de Joao |
| "casamento" AND data:[2024-01-01 TO *] | Casamentos de 2024 em diante |
| (maria OR ana) AND NOT obito | Maria ou Ana excluindo obitos |
| livro:A-001 AND pagina:[1 TO 50] | Livro A-001 paginas 1-50 |
| cpf:123.456.789* | CPF comecando com 123.456.789 |
| nascimento~ | Busca fuzzy (variações) |

### Processamento de Query

```
Entrada: nome:joao AND tipo:NASCIMENTO
                    |
                    v
┌─────────────────────────────────────┐
│ Parser de Query                     │
│  - Identifica operadores            │
│  - Identifica campos                │
│  - Constroi AST                     │
└─────────────────────────────────────┘
                    |
                    v
┌─────────────────────────────────────┐
│ Query Elasticsearch                 │
│ {                                   │
│   "bool": {                         │
│     "must": [                       │
│       {"match": {"nome": "joao"}},  │
│       {"term": {"tipo": "NASCIMENTO"}}│
│     ]                               │
│   }                                 │
│ }                                   │
└─────────────────────────────────────┘
```

### Fluxos Alternativos

**FA01 - Sintaxe Invalida**
- **Condicao:** Operador mal formado
- **Acao:** Sistema destaca erro e sugere correcao

### Excecoes

**EX01 - Query Muito Complexa**
- **Condicao:** Muitos operadores aninhados
- **Acao:** Sistema alerta para simplificar

### Pos-condicoes
- Busca executada
- Query parseada corretamente

### Regras de Negocio Aplicaveis
- RN-030.2: Operadores de busca

---

## UC03 - Busca com Sugestoes

### Descricao
Sistema sugere termos conforme usuario digita.

### Atores
- Usuario Autenticado
- Sistema (automatico)

### Pre-condicoes
- Usuario digitando no campo de busca
- Indice de sugestoes ativo

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario comeca a digitar | - |
| 2 | - | Detecta 3+ caracteres |
| 3 | - | Busca sugestoes em tempo real |
| 4 | - | Exibe dropdown com sugestoes |
| 5 | Usuario seleciona sugestao | - |
| 6 | - | Preenche campo e executa |

### Interface de Sugestoes

```
┌─────────────────────────────────────────────────────────┐
│ joa                                                  🔍│
├─────────────────────────────────────────────────────────┤
│ 📋 Sugestoes:                                          │
│    joao da silva santos                                │
│    joao carlos pereira                                 │
│    joao pedro oliveira                                 │
│                                                         │
│ 📁 Documentos Recentes:                                │
│    Certidao #12345 - Joao Silva                        │
│    Escritura #67890 - Joao Pereira                     │
│                                                         │
│ 🔍 Buscas Anteriores:                                  │
│    joao silva nascimento 2024                          │
└─────────────────────────────────────────────────────────┘
```

### Fontes de Sugestao

| Fonte | Peso | Descricao |
|-------|------|-----------|
| Nomes Indexados | 5x | Nomes de pessoas |
| Buscas Anteriores | 3x | Historico do usuario |
| Documentos Recentes | 2x | Acessos recentes |
| Termos Populares | 1x | Buscas frequentes |

### Configuracao de Autocomplete

| Parametro | Valor |
|-----------|-------|
| Min Caracteres | 3 |
| Max Sugestoes | 10 |
| Debounce | 300ms |
| Timeout | 500ms |

### Fluxos Alternativos

**FA01 - Sem Sugestoes**
- **Condicao:** Nenhum match encontrado
- **Acao:** Sistema nao exibe dropdown

**FA02 - Navegacao por Teclado**
- **Condicao:** Usuario usa setas
- **Acao:** Sistema navega entre sugestoes

### Excecoes

**EX01 - Latencia Alta**
- **Condicao:** Sugestoes demoram > 500ms
- **Acao:** Sistema cancela e usuario digita normalmente

### Pos-condicoes
- Sugestoes exibidas
- Usuario assistido na busca

### Regras de Negocio Aplicaveis
- RN-030.3: Autocomplete

---

## UC04 - Exibir Resultados

### Descricao
Sistema exibe resultados da busca ranqueados por relevancia.

### Atores
- Sistema (automatico)
- Usuario (interacao)

### Pre-condicoes
- Busca executada
- Resultados encontrados

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Recebe resultados do Elasticsearch |
| 2 | - | Calcula relevancia |
| 3 | - | Gera snippets com highlight |
| 4 | - | Agrupa por tipo se necessario |
| 5 | - | Pagina resultados |
| 6 | - | Exibe lista formatada |

### Interface de Resultados

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Resultados para "joao da silva"                      1.234 encontrados │
├─────────────────────────────────────────────────────────────────────────┤
│ Ordenar: [Relevancia v]  Exibir: [20 por pagina v]                     │
│                                                                         │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │ 📄 Certidao de Nascimento #12345                    Relevancia: 98% ││
│ │ Livro A-001, Pagina 15-16                          Data: 15/01/2024 ││
│ │ ...nasceu **Joao da Silva** Santos, filho de Jose **da Silva**...   ││
│ │ [Ver Documento]  [Copiar Link]  [Baixar PDF]                        ││
│ └─────────────────────────────────────────────────────────────────────┘│
│                                                                         │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │ 📄 Escritura de Compra e Venda #67890               Relevancia: 85% ││
│ │ Livro N-002, Pagina 45                             Data: 20/03/2024 ││
│ │ ...vendedor **Joao da Silva** Pereira, CPF 123.456.789-00...        ││
│ │ [Ver Documento]  [Copiar Link]  [Baixar PDF]                        ││
│ └─────────────────────────────────────────────────────────────────────┘│
│                                                                         │
│ [◀ Anterior]  Pagina 1 de 62  [Proxima ▶]                             │
└─────────────────────────────────────────────────────────────────────────┘
```

### Campos Exibidos

| Campo | Descricao |
|-------|-----------|
| Titulo | Tipo + Numero do documento |
| Localizacao | Livro e pagina |
| Data | Data do registro |
| Snippet | Trecho com termos destacados |
| Relevancia | Score de match |
| Acoes | Ver, Copiar, Baixar |

### Calculo de Relevancia

```
Score = (MatchCampo * PesoCampo) + Boost + Recencia

Exemplo:
- Match em "nome" (peso 5): 0.9 * 5 = 4.5
- Match em "conteudo" (peso 3): 0.7 * 3 = 2.1
- Boost por tipo prioritario: 1.0
- Recencia (documento de 2024): 0.5
- Score Final: 4.5 + 2.1 + 1.0 + 0.5 = 8.1
```

### Opcoes de Ordenacao

| Opcao | Descricao |
|-------|-----------|
| Relevancia | Score de busca (padrao) |
| Data (Recente) | Mais recentes primeiro |
| Data (Antigo) | Mais antigos primeiro |
| Livro/Pagina | Por localizacao |
| Tipo | Agrupado por tipo |

### Fluxos Alternativos

**FA01 - Nenhum Resultado**
- **Condicao:** Busca sem matches
- **Acao:** Sistema sugere termos alternativos

**FA02 - Muitos Resultados**
- **Condicao:** > 10.000 resultados
- **Acao:** Sistema sugere filtrar

### Excecoes

**EX01 - Erro de Renderizacao**
- **Condicao:** Documento corrompido
- **Acao:** Sistema exibe placeholder

### Pos-condicoes
- Resultados exibidos
- Usuario pode interagir

### Regras de Negocio Aplicaveis
- RN-030.4: Ranqueamento de resultados

---

## UC05 - Salvar Busca Favorita

### Descricao
Usuario salva busca frequente para reutilizacao rapida.

### Atores
- Usuario Autenticado

### Pre-condicoes
- Busca executada
- Usuario autenticado

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario executa busca | - |
| 2 | Clica em "Salvar Busca" | - |
| 3 | - | Exibe formulario |
| 4 | Usuario define nome | - |
| 5 | Usuario confirma | - |
| 6 | - | Salva busca favorita |
| 7 | - | Adiciona ao menu rapido |

### Interface de Salvamento

```
┌─────────────────────────────────────────────────────────┐
│ Salvar Busca Favorita                                   │
├─────────────────────────────────────────────────────────┤
│ Query: joao AND tipo:NASCIMENTO AND data:[2024 TO *]   │
│                                                         │
│ Nome: [Nascimentos Joao 2024            ]              │
│                                                         │
│ [ ] Receber notificacao de novos resultados            │
│ Frequencia: [Diaria v]                                 │
│                                                         │
│ [Cancelar]                              [Salvar]        │
└─────────────────────────────────────────────────────────┘
```

### Menu de Favoritos

```
┌─────────────────────────────────────────────────────────┐
│ ★ Minhas Buscas Favoritas                              │
├─────────────────────────────────────────────────────────┤
│ ★ Nascimentos Joao 2024          (15 resultados) [▶]  │
│ ★ Escrituras Dezembro           (8 resultados)  [▶]  │
│ ★ Casamentos Pendentes          (3 resultados)  [▶]  │
│                                                         │
│ [Gerenciar Favoritas]                                  │
└─────────────────────────────────────────────────────────┘
```

### Estrutura da Busca Salva

```json
{
  "id": "uuid",
  "usuario_id": "uuid",
  "nome": "Nascimentos Joao 2024",
  "query": "joao AND tipo:NASCIMENTO AND data:[2024 TO *]",
  "filtros": {
    "competencia": "CIVIL",
    "livro": null
  },
  "notificar": true,
  "frequencia": "DIARIA",
  "ultimo_resultado_count": 15,
  "criado_em": "2025-11-30T14:00:00Z"
}
```

### Fluxos Alternativos

**FA01 - Editar Favorita**
- **Condicao:** Usuario quer alterar
- **Acao:** Sistema permite edicao

**FA02 - Excluir Favorita**
- **Condicao:** Usuario remove
- **Acao:** Sistema exclui

### Excecoes

**EX01 - Limite de Favoritas**
- **Condicao:** Usuario atingiu limite (ex: 50)
- **Acao:** Sistema solicita remover uma

### Pos-condicoes
- Busca salva
- Disponivel no menu rapido

### Regras de Negocio Aplicaveis
- RN-030.5: Buscas favoritas

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-030.1 | RF021 | CN01-CN15 |
| UC02 | RN-030.2 | UC01 | CN16-CN30 |
| UC03 | RN-030.3 | UC01 | CN31-CN40 |
| UC04 | RN-030.4 | UC01 | CN41-CN55 |
| UC05 | RN-030.5 | UC01 | CN56-CN65 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
