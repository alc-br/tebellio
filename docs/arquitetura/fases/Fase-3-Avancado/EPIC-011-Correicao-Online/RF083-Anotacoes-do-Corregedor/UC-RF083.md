# Casos de Uso - RF083

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF083 - Anotacoes do Corregedor
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Criar Anotacao | Corregedor adiciona observacao a pagina |
| UC02 | Editar Anotacao | Corregedor modifica anotacao existente |
| UC03 | Excluir Anotacao | Corregedor remove anotacao |
| UC04 | Listar Anotacoes | Corregedor consulta todas as anotacoes |
| UC05 | Classificar Anotacao | Corregedor define tipo/severidade |

---

## UC01 - Criar Anotacao

### Descricao
Corregedor adiciona observacao a uma pagina especifica do livro.

### Atores
- Juiz Corregedor

### Pre-condicoes
- Flipbook aberto
- Pagina visualizada
- Link permite anotacoes

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Corregedor clica em "+ Anotacao" | - |
| 2 | - | Abre painel de anotacao |
| 3 | Corregedor seleciona tipo | - |
| 4 | Corregedor digita observacao | - |
| 5 | Corregedor marca posicao (opcional) | - |
| 6 | Corregedor salva | - |
| 7 | - | Registra anotacao |
| 8 | - | Exibe marcador na pagina |

### Interface de Anotacao

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Nova Anotacao - Folha 123 (Frente)                            [Fechar] │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│ Tipo de Anotacao:                                                       │
│ [*] Observacao Geral                                                   │
│ [ ] Irregularidade                                                      │
│ [ ] Recomendacao                                                        │
│ [ ] Elogio                                                              │
│ [ ] Determinacao                                                        │
│                                                                         │
│ Severidade (para irregularidades):                                      │
│ [ ] Leve  [*] Media  [ ] Grave                                         │
│                                                                         │
│ Categoria:                                                              │
│ [Formatacao ▼]                                                         │
│ (Formatacao, Assinatura, Prazo, Sequencia, Conteudo, Outros)           │
│                                                                         │
│ Descricao:                                                              │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │ Verificar assinatura do outorgante no ato de folha 123.            ││
│ │ Aparentemente faltando rubrica na segunda via.                      ││
│ │                                                                     ││
│ │                                                                     ││
│ └─────────────────────────────────────────────────────────────────────┘│
│                                                                         │
│ Marcar area especifica na imagem:                                       │
│ [x] Destacar regiao (clique e arraste na imagem)                       │
│                                                                         │
│ Prazo para regularizacao (se aplicavel):                               │
│ [ ] Imediato  [*] 30 dias  [ ] 60 dias  [ ] Sem prazo                  │
│                                                                         │
│                                            [Cancelar]  [Salvar Anotacao]│
└─────────────────────────────────────────────────────────────────────────┘
```

### Tipos de Anotacao

| Tipo | Cor | Descricao |
|------|-----|-----------|
| Observacao | Azul | Nota informativa |
| Irregularidade | Vermelho | Problema identificado |
| Recomendacao | Amarelo | Sugestao de melhoria |
| Elogio | Verde | Ponto positivo |
| Determinacao | Roxo | Acao obrigatoria |

### Modelo de Dados

```json
{
  "anotacao_id": "uuid",
  "correicao_id": "uuid",
  "link_id": "uuid",
  "pagina": {
    "livro_id": "uuid",
    "numero_folha": 123,
    "lado": "FRENTE"
  },
  "tipo": "IRREGULARIDADE",
  "severidade": "MEDIA",
  "categoria": "ASSINATURA",
  "descricao": "Verificar assinatura do outorgante...",
  "area_destacada": {
    "x": 150,
    "y": 300,
    "width": 200,
    "height": 100
  },
  "prazo": "30_DIAS",
  "created_at": "2025-11-30T10:45:00Z",
  "updated_at": null
}
```

### Fluxos Alternativos

**FA01 - Anotacao com Destaque**
- **Condicao:** Corregedor marca area
- **Acao:** Sistema desenha retangulo na imagem

### Excecoes

**EX01 - Link Somente Leitura**
- **Condicao:** Permissao nao permite anotacoes
- **Acao:** Botao desabilitado

### Pos-condicoes
- Anotacao salva
- Marcador visivel na pagina

### Regras de Negocio Aplicaveis
- RN-083.1: Anotacoes vinculadas a pagina

---

## UC02 - Editar Anotacao

### Descricao
Corregedor modifica uma anotacao existente.

### Atores
- Juiz Corregedor

### Pre-condicoes
- Anotacao existente
- Mesmo link de correicao

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Corregedor clica na anotacao | - |
| 2 | - | Abre painel de edicao |
| 3 | Corregedor modifica campos | - |
| 4 | Corregedor salva | - |
| 5 | - | Atualiza anotacao |
| 6 | - | Registra alteracao |

### Historico de Alteracoes

```json
{
  "anotacao_id": "uuid",
  "versoes": [
    {
      "versao": 1,
      "descricao": "Texto original",
      "updated_at": "2025-11-30T10:45:00Z"
    },
    {
      "versao": 2,
      "descricao": "Texto modificado",
      "updated_at": "2025-11-30T11:00:00Z",
      "motivo_alteracao": "Correcao de digitacao"
    }
  ]
}
```

### Pos-condicoes
- Anotacao atualizada
- Historico preservado

### Regras de Negocio Aplicaveis
- RN-083.2: Historico de alteracoes

---

## UC03 - Excluir Anotacao

### Descricao
Corregedor remove uma anotacao.

### Atores
- Juiz Corregedor

### Pre-condicoes
- Anotacao existente

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Corregedor seleciona excluir | - |
| 2 | - | Solicita confirmacao |
| 3 | Corregedor confirma | - |
| 4 | - | Remove anotacao (soft delete) |
| 5 | - | Remove marcador da pagina |

### Pos-condicoes
- Anotacao removida (soft delete)
- Log de exclusao

### Regras de Negocio Aplicaveis
- RN-083.3: Exclusao logica com registro

---

## UC04 - Listar Anotacoes

### Descricao
Corregedor consulta todas as anotacoes feitas durante a correicao.

### Atores
- Juiz Corregedor

### Pre-condicoes
- Correicao em andamento

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Corregedor acessa "Minhas Anotacoes" | - |
| 2 | - | Lista todas as anotacoes |
| 3 | Corregedor filtra por tipo/livro | - |
| 4 | Corregedor clica em anotacao | - |
| 5 | - | Navega para pagina da anotacao |

### Interface de Listagem

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Minhas Anotacoes - Correicao em Andamento                              │
├─────────────────────────────────────────────────────────────────────────┤
│ Filtros: [Todos os Tipos ▼] [Todos os Livros ▼] [Todas Severidades ▼]  │
│                                                                         │
│ Total: 12 anotacoes | 3 Irregularidades | 5 Observacoes | 4 Outros     │
│                                                                         │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │ # │ Livro     │ Folha │ Tipo          │ Severidade│ Resumo         ││
│ │───│───────────│───────│───────────────│───────────│────────────────││
│ │ 1 │ NOTAS-45  │ 123   │ ● Irregularid.│ Media     │ Falta rubrica..││
│ │ 2 │ NOTAS-45  │ 145   │ ● Observacao  │ -         │ Verificar data ││
│ │ 3 │ CIVIL-12  │ 56    │ ● Recomendacao│ -         │ Melhorar legib.││
│ │ 4 │ CIVIL-12  │ 78    │ ● Elogio      │ -         │ Boa organizacao││
│ │ 5 │ NOTAS-45  │ 200   │ ● Determinacao│ Grave     │ Corrigir imedi.││
│ └─────────────────────────────────────────────────────────────────────┘│
│                                                                         │
│ [Exportar para Relatorio]  [Exportar CSV]                              │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Pos-condicoes
- Lista exibida

### Regras de Negocio Aplicaveis
- RN-083.4: Consolidacao de anotacoes

---

## UC05 - Classificar Anotacao

### Descricao
Corregedor define categoria e severidade da anotacao.

### Atores
- Juiz Corregedor

### Pre-condicoes
- Criando ou editando anotacao

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Corregedor seleciona tipo | - |
| 2 | - | Exibe campos especificos |
| 3 | Corregedor define severidade | - |
| 4 | Corregedor escolhe categoria | - |
| 5 | Corregedor define prazo | - |

### Categorias Disponiveis

| Categoria | Descricao | Exemplos |
|-----------|-----------|----------|
| FORMATACAO | Layout e apresentacao | Margens, fonte |
| ASSINATURA | Problemas com assinaturas | Falta, ilegivel |
| PRAZO | Cumprimento de prazos | Atraso em registro |
| SEQUENCIA | Numeracao e ordem | Folha fora de ordem |
| CONTEUDO | Erro no conteudo | Dados incorretos |
| SELOS | Selos e taxas | Falta de selo |
| RECONHECIMENTO | Reconhecimento de firma | Procedimento |
| OUTROS | Outras categorias | Diversos |

### Pos-condicoes
- Classificacao aplicada

### Regras de Negocio Aplicaveis
- RN-083.5: Classificacao estruturada

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-083.1 | RF080, RF082 | CN01-CN15 |
| UC02 | RN-083.2 | UC01 | CN16-CN22 |
| UC03 | RN-083.3 | UC01 | CN23-CN28 |
| UC04 | RN-083.4 | UC01 | CN29-CN35 |
| UC05 | RN-083.5 | UC01 | CN36-CN42 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
