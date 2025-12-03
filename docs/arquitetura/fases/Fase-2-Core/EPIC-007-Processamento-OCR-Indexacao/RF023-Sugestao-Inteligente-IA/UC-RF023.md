# Casos de Uso - RF023

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF023 - Sugestao Inteligente (IA)
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Sugerir Classificacao de Documento | IA sugere tipo de documento |
| UC02 | Completar Campos Automaticamente | IA sugere valores para campos |
| UC03 | Detectar Anomalias | IA identifica inconsistencias |
| UC04 | Aprender com Correcoes | Sistema melhora com feedback |

---

## UC01 - Sugerir Classificacao de Documento

### Descricao
Sistema de IA sugere classificacao do tipo de documento baseado no conteudo.

### Atores
- Sistema (automatico)
- Usuario (confirma/corrige)

### Pre-condicoes
- Documento com texto extraido
- Modelo de classificacao treinado

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Recebe texto do documento |
| 2 | - | Pre-processa texto |
| 3 | - | Extrai features |
| 4 | - | Executa modelo de classificacao |
| 5 | - | Calcula probabilidades |
| 6 | - | Retorna top-N sugestoes |
| 7 | Usuario visualiza sugestoes | - |
| 8 | Usuario confirma ou corrige | - |
| 9 | - | Registra feedback |

### Pipeline de Classificacao

```
[TEXTO] -> [PRE-PROC] -> [FEATURES] -> [MODELO] -> [SUGESTOES]
              |              |            |            |
              v              v            v            v
          Limpa texto    TF-IDF      Classificador  Top-3 com
          Remove stop    Embeddings  (BERT/SVM)    probabilidade
          Normaliza
```

### Resultado da Classificacao

```json
{
  "documento_id": "uuid",
  "sugestoes": [
    {
      "tipo": "CERTIDAO_NASCIMENTO",
      "probabilidade": 0.92,
      "confianca": "ALTA"
    },
    {
      "tipo": "CERTIDAO_CASAMENTO",
      "probabilidade": 0.05,
      "confianca": "BAIXA"
    },
    {
      "tipo": "OUTROS",
      "probabilidade": 0.03,
      "confianca": "BAIXA"
    }
  ],
  "features_relevantes": [
    "nasceu", "filho de", "dia", "mes", "ano"
  ]
}
```

### Interface de Sugestao

```
┌─────────────────────────────────────────────────────────┐
│ Classificacao do Documento                              │
├─────────────────────────────────────────────────────────┤
│ A IA identificou este documento como:                   │
│                                                         │
│ ● Certidao de Nascimento         92% [████████░░]      │
│ ○ Certidao de Casamento           5% [░░░░░░░░░░]      │
│ ○ Outros                          3% [░░░░░░░░░░]      │
│                                                         │
│ Palavras-chave detectadas:                              │
│ [nasceu] [filho de] [registrado] [nascimento]          │
│                                                         │
│ [Corrigir Tipo]              [Confirmar Sugestao]      │
└─────────────────────────────────────────────────────────┘
```

### Niveis de Confianca

| Nivel | Probabilidade | Acao |
|-------|---------------|------|
| ALTA | > 90% | Auto-classificacao opcional |
| MEDIA | 70-90% | Sugere com destaque |
| BAIXA | < 70% | Solicita confirmacao manual |

### Fluxos Alternativos

**FA01 - Auto-Classificacao**
- **Condicao:** Confianca > 95% e config habilitada
- **Acao:** Sistema classifica automaticamente

**FA02 - Tipo Nao Reconhecido**
- **Condicao:** Todas probabilidades baixas
- **Acao:** Sistema solicita classificacao manual

### Excecoes

**EX01 - Modelo Indisponivel**
- **Condicao:** Servico de IA offline
- **Acao:** Sistema solicita classificacao manual

### Pos-condicoes
- Documento classificado
- Feedback registrado para treino

### Regras de Negocio Aplicaveis
- RN-023.1: Classificacao por IA

---

## UC02 - Completar Campos Automaticamente

### Descricao
Sistema de IA sugere valores para campos de metadados baseado no conteudo.

### Atores
- Sistema (automatico)

### Pre-condicoes
- Documento classificado
- Texto OCR disponivel

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Identifica tipo do documento |
| 2 | - | Busca campos esperados |
| 3 | - | Executa NER (Named Entity Recognition) |
| 4 | - | Mapeia entidades para campos |
| 5 | - | Calcula confianca de cada valor |
| 6 | - | Pre-preenche formulario |
| 7 | Usuario revisa valores | - |
| 8 | Usuario confirma/corrige | - |

### Entidades Reconhecidas

| Entidade | Campos Mapeados |
|----------|-----------------|
| PESSOA | nome_registrado, nome_pai, nome_mae, partes |
| DATA | data_nascimento, data_casamento, data_registro |
| LOCAL | local_nascimento, endereco, cidade |
| CPF | cpf_registrado, cpf_pai, cpf_mae |
| VALOR | valor_ato, valor_imovel |
| MATRICULA | matricula_imovel, matricula_anterior |

### Processo de Extracao

```
Texto OCR:
"Aos quinze dias do mes de janeiro de dois mil e vinte e cinco,
nesta cidade de Sao Paulo, nasceu JOAO DA SILVA SANTOS,
do sexo masculino, filho de JOSE SANTOS e MARIA OLIVEIRA..."

Extracoes:
- DATA: "quinze dias do mes de janeiro de dois mil e vinte e cinco" -> 15/01/2025
- LOCAL: "Sao Paulo" -> Sao Paulo
- PESSOA[registrado]: "JOAO DA SILVA SANTOS" -> Joao da Silva Santos
- PESSOA[pai]: "JOSE SANTOS" -> Jose Santos
- PESSOA[mae]: "MARIA OLIVEIRA" -> Maria Oliveira
```

### Formulario Pre-Preenchido

```
┌─────────────────────────────────────────────────────────────┐
│ Metadados - Certidao de Nascimento                          │
├─────────────────────────────────────────────────────────────┤
│ Nome: [Joao da Silva Santos      ] 🤖 95%  [Confirmar]     │
│ Data: [15/01/2025                ] 🤖 98%  [Confirmar]     │
│ Pai:  [Jose Santos               ] 🤖 88%  [Confirmar]     │
│ Mae:  [Maria Oliveira            ] 🤖 92%  [Confirmar]     │
│ Local:[Sao Paulo                 ] 🤖 85%  [Confirmar]     │
│                                                             │
│ 🤖 = Preenchido por IA (clique no % para ver contexto)     │
│                                                             │
│ [Limpar Sugestoes]          [Confirmar Todos]  [Salvar]    │
└─────────────────────────────────────────────────────────────┘
```

### Fluxos Alternativos

**FA01 - Multiplas Opcoes**
- **Condicao:** Multiplos candidatos para um campo
- **Acao:** Sistema exibe dropdown com opcoes

**FA02 - Extracao Parcial**
- **Condicao:** Alguns campos nao extraidos
- **Acao:** Sistema preenche o que conseguiu

### Excecoes

**EX01 - NER Falhou**
- **Condicao:** Nenhuma entidade reconhecida
- **Acao:** Formulario vazio para preenchimento manual

### Pos-condicoes
- Campos pre-preenchidos
- Usuario pode revisar e salvar

### Regras de Negocio Aplicaveis
- RN-023.2: Auto-preenchimento por IA

---

## UC03 - Detectar Anomalias

### Descricao
Sistema de IA identifica inconsistencias e possiveis erros nos dados.

### Atores
- Sistema (automatico)

### Pre-condicoes
- Dados preenchidos
- Modelos de anomalia treinados

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Recebe dados do documento |
| 2 | - | Executa validacoes estatisticas |
| 3 | - | Compara com padroes historicos |
| 4 | - | Identifica outliers |
| 5 | - | Classifica severidade |
| 6 | - | Exibe alertas ao usuario |

### Tipos de Anomalia

| Tipo | Descricao | Exemplo |
|------|-----------|---------|
| DATA_FUTURA | Data maior que hoje | Nascimento em 2030 |
| DATA_IMPOSSIVEL | Data inconsistente | Mae nasceu depois do filho |
| VALOR_OUTLIER | Valor fora do padrao | Imovel de R$ 100 |
| DUPLICATA | Documento similar existe | Mesmo nome/data |
| SEQUENCIA | Numeracao fora de ordem | Pagina 100 antes da 99 |
| FORMATO | Dados mal formatados | CPF com 10 digitos |

### Deteccao de Anomalia

```json
{
  "documento_id": "uuid",
  "anomalias": [
    {
      "tipo": "DATA_IMPOSSIVEL",
      "severidade": "ALTA",
      "campo": "data_nascimento",
      "valor": "15/01/2030",
      "mensagem": "Data de nascimento e futura",
      "sugestao": "Verifique se o ano esta correto"
    },
    {
      "tipo": "DUPLICATA",
      "severidade": "MEDIA",
      "mensagem": "Documento similar encontrado",
      "documento_similar_id": "uuid-similar",
      "similaridade": 0.95
    }
  ]
}
```

### Interface de Alertas

```
┌─────────────────────────────────────────────────────────────┐
│ ⚠ Anomalias Detectadas                                      │
├─────────────────────────────────────────────────────────────┤
│ 🔴 ALTA: Data de nascimento invalida                        │
│    Campo: data_nascimento = "15/01/2030"                    │
│    Problema: Data e futura                                  │
│    Sugestao: Verifique se o ano esta correto                │
│    [Corrigir]  [Ignorar]                                    │
│                                                             │
│ 🟡 MEDIA: Possivel documento duplicado                      │
│    Similaridade: 95% com documento #12345                   │
│    [Ver Similar]  [Nao e duplicata]                         │
│                                                             │
│ 🟢 BAIXA: Nome com formatacao incomum                       │
│    "JOAO DA SILVA" (todo maiusculo)                         │
│    [Normalizar para "Joao da Silva"]  [Manter]              │
└─────────────────────────────────────────────────────────────┘
```

### Acoes por Severidade

| Severidade | Acao |
|------------|------|
| ALTA | Bloqueia salvamento ate resolver |
| MEDIA | Permite salvar com confirmacao |
| BAIXA | Apenas alerta informativo |

### Fluxos Alternativos

**FA01 - Ignorar Anomalia**
- **Condicao:** Usuario sabe que esta correto
- **Acao:** Sistema registra como "ignorado" com justificativa

### Excecoes

**EX01 - Falso Positivo Recorrente**
- **Condicao:** Mesma anomalia ignorada multiplas vezes
- **Acao:** Sistema aprende e ajusta modelo

### Pos-condicoes
- Anomalias identificadas
- Usuario informado
- Decisoes registradas

### Regras de Negocio Aplicaveis
- RN-023.3: Deteccao de anomalias

---

## UC04 - Aprender com Correcoes

### Descricao
Sistema melhora modelos de IA baseado no feedback dos usuarios.

### Atores
- Sistema (automatico)
- Usuario (fornece feedback)

### Pre-condicoes
- Sugestoes de IA apresentadas
- Usuario corrigiu ou confirmou

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario corrige sugestao da IA | - |
| 2 | - | Registra correcao |
| 3 | - | Armazena par (original, corrigido) |
| 4 | - | Acumula feedback |
| 5 | - | Periodicamente retreina modelo |
| 6 | - | Avalia melhoria |
| 7 | - | Promove novo modelo se melhor |

### Tipos de Feedback

| Tipo | Descricao |
|------|-----------|
| CONFIRMACAO | Usuario aceitou sugestao |
| CORRECAO | Usuario alterou valor |
| REJEICAO | Usuario removeu sugestao |
| ADICAO | Usuario adicionou valor nao sugerido |

### Registro de Feedback

```json
{
  "documento_id": "uuid",
  "campo": "nome_registrado",
  "sugestao_ia": "Joao da Silva",
  "valor_final": "Joao da Silva Santos",
  "tipo_feedback": "CORRECAO",
  "contexto_ocr": "...nasceu JOAO DA SILVA SANTOS, filho de...",
  "usuario_id": "uuid",
  "timestamp": "2025-11-30T14:00:00Z"
}
```

### Pipeline de Aprendizado

```
[FEEDBACK] -> [ACUMULA] -> [TREINA] -> [AVALIA] -> [PROMOVE]
     |            |            |           |           |
     v            v            v           v           v
  Correcoes    Dataset     Novo        Metricas    Prod se
  diarias     atualizado   modelo      melhoram    melhor
```

### Metricas de Modelo

| Metrica | Descricao | Meta |
|---------|-----------|------|
| Accuracy | Acertos totais | > 90% |
| Precision | Sugestoes corretas | > 85% |
| Recall | Campos preenchidos | > 80% |
| F1-Score | Media harmonica | > 82% |

### Dashboard de Aprendizado

```
┌─────────────────────────────────────────────────────────────┐
│ Modelo de IA - Metricas                                     │
├─────────────────────────────────────────────────────────────┤
│ Modelo Atual: v2.3 (01/11/2025)                            │
│ Modelo em Treino: v2.4                                      │
│                                                             │
│ Feedbacks Coletados: 15.234                                 │
│ Taxa de Aceitacao: 87%                                      │
│ Taxa de Correcao: 11%                                       │
│ Taxa de Rejeicao: 2%                                        │
│                                                             │
│ Accuracy Atual: 89%                                         │
│ Accuracy Novo: 91% (+2%)  ✓ Melhorou                       │
│                                                             │
│ [Ver Detalhes]  [Promover Novo Modelo]  [Cancelar Treino]  │
└─────────────────────────────────────────────────────────────┘
```

### Fluxos Alternativos

**FA01 - Rollback de Modelo**
- **Condicao:** Novo modelo pior que anterior
- **Acao:** Sistema reverte para versao anterior

### Excecoes

**EX01 - Dados Insuficientes**
- **Condicao:** Pouco feedback para treino
- **Acao:** Sistema aguarda mais dados

### Pos-condicoes
- Feedback registrado
- Modelo melhorado ao longo do tempo

### Regras de Negocio Aplicaveis
- RN-023.4: Aprendizado continuo

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-023.1 | RF020 | CN01-CN15 |
| UC02 | RN-023.2 | UC01 | CN16-CN28 |
| UC03 | RN-023.3 | UC02 | CN29-CN40 |
| UC04 | RN-023.4 | UC01, UC02, UC03 | CN41-CN50 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
