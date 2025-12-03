# Casos de Uso - RF025

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF025 - OCR Sob Demanda (Retroativo)
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Solicitar OCR Retroativo | Usuario solicita OCR para documento antigo |
| UC02 | Processar Lote Retroativo | Admin processa multiplos documentos |
| UC03 | Priorizar OCR Retroativo | Sistema gerencia prioridades |
| UC04 | Comparar Resultados OCR | Usuario compara versoes do OCR |

---

## UC01 - Solicitar OCR Retroativo

### Descricao
Usuario solicita processamento OCR para documento que nao foi processado automaticamente.

### Atores
- Operador/Escrevente
- Usuario Autenticado

### Pre-condicoes
- Documento existe no sistema
- Documento sem OCR ou OCR desatualizado

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario acessa documento | - |
| 2 | - | Exibe documento sem texto pesquisavel |
| 3 | Usuario clica em "Processar OCR" | - |
| 4 | - | Exibe opcoes de processamento |
| 5 | Usuario configura opcoes | - |
| 6 | Usuario confirma | - |
| 7 | - | Enfileira para processamento |
| 8 | - | Notifica quando concluido |

### Indicadores de Status OCR

| Status | Icone | Descricao |
|--------|-------|-----------|
| SEM_OCR | 🔴 | Nunca processado |
| OCR_ANTIGO | 🟡 | Processado com motor antigo |
| OCR_BAIXA_QUALIDADE | 🟠 | Confianca < 70% |
| OCR_ATUALIZADO | 🟢 | Processado recentemente |

### Interface de Solicitacao

```
┌─────────────────────────────────────────────────────────────┐
│ Processar OCR - Documento #12345                            │
├─────────────────────────────────────────────────────────────┤
│ Status Atual: 🔴 Sem OCR                                    │
│ Ultimo Processamento: Nunca                                 │
│                                                             │
│ Opcoes de Processamento:                                    │
│                                                             │
│ Motor OCR: [Azure Vision     v]                            │
│ Idioma:    [Portugues        v]                            │
│ Qualidade: [Alta             v]                            │
│                                                             │
│ [ ] Reindexar apos OCR                                     │
│ [ ] Gerar PDF pesquisavel                                  │
│ [ ] Notificar quando concluido                             │
│                                                             │
│ Estimativa: ~30 segundos                                   │
│                                                             │
│ [Cancelar]                          [Processar]            │
└─────────────────────────────────────────────────────────────┘
```

### Motivos para OCR Retroativo

| Motivo | Descricao |
|--------|-----------|
| Migrado | Documento de sistema legado |
| Falha Anterior | OCR falhou na ingestao |
| Novo Motor | Motor melhor disponivel |
| Qualidade Baixa | Resultado anterior ruim |
| Novo Idioma | Idioma diferente necessario |

### Fluxos Alternativos

**FA01 - OCR Urgente**
- **Condicao:** Usuario marca como urgente
- **Acao:** Sistema prioriza na fila

**FA02 - OCR com Motor Especifico**
- **Condicao:** Usuario escolhe motor diferente
- **Acao:** Sistema usa motor selecionado

### Excecoes

**EX01 - Documento Bloqueado**
- **Condicao:** Documento em processamento
- **Acao:** Sistema informa status

**EX02 - Limite de Requisicoes**
- **Condicao:** Muitas solicitacoes
- **Acao:** Sistema enfileira com delay

### Pos-condicoes
- OCR enfileirado
- Usuario sera notificado

### Regras de Negocio Aplicaveis
- RN-025.1: OCR sob demanda

---

## UC02 - Processar Lote Retroativo

### Descricao
Administrador processa OCR para multiplos documentos de uma vez.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario com permissao de admin
- Documentos sem OCR identificados

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Admin acessa "OCR em Lote" | - |
| 2 | - | Exibe criterios de selecao |
| 3 | Admin define filtros | - |
| 4 | - | Lista documentos encontrados |
| 5 | Admin seleciona documentos | - |
| 6 | Admin configura processamento | - |
| 7 | Admin inicia lote | - |
| 8 | - | Processa em background |
| 9 | - | Envia relatorio ao final |

### Interface de Lote

```
┌─────────────────────────────────────────────────────────────────────┐
│ OCR Retroativo em Lote                                              │
├─────────────────────────────────────────────────────────────────────┤
│ FILTROS DE SELECAO                                                  │
│ Status OCR: [Sem OCR           v]  Tipo: [Todos           v]       │
│ Periodo:    [01/01/2020] ate [31/12/2023]   Livro: [Todos    v]   │
│                                                                     │
│ [Buscar]                                                           │
├─────────────────────────────────────────────────────────────────────┤
│ RESULTADO: 1.234 documentos encontrados                             │
│                                                                     │
│ [x] Selecionar Todos                                               │
│ ┌─────────────────────────────────────────────────────────────────┐│
│ │ [x] #001 - Certidao Nascimento - Livro A-001 - 15/03/2020      ││
│ │ [x] #002 - Certidao Casamento - Livro B-001 - 20/03/2020       ││
│ │ [x] #003 - Escritura - Livro N-001 - 25/03/2020                ││
│ │ ...                                                             ││
│ └─────────────────────────────────────────────────────────────────┘│
├─────────────────────────────────────────────────────────────────────┤
│ CONFIGURACAO                                                        │
│ Motor: [Tesseract (local)   v]    Prioridade: [Normal       v]    │
│ Workers: [4                 ]     [ ] Gerar PDF pesquisavel        │
│                                                                     │
│ Estimativa: ~4 horas para 1.234 documentos                         │
│                                                                     │
│ [Cancelar]                                        [Iniciar Lote]   │
└─────────────────────────────────────────────────────────────────────┘
```

### Configuracao de Lote

| Parametro | Tipo | Descricao |
|-----------|------|-----------|
| Motor | Select | Tesseract, Azure, Google |
| Prioridade | Select | Baixa, Normal, Alta |
| Workers | Numero | Processamento paralelo |
| Horario | Config | Fora do expediente |
| Notificacao | Email | Enviar relatorio |

### Monitoramento de Lote

```
┌─────────────────────────────────────────────────────────────┐
│ Lote OCR #456 - Em Andamento                                │
├─────────────────────────────────────────────────────────────┤
│ Progresso: [████████████░░░░░░░░] 60%                      │
│                                                             │
│ Total: 1.234       Processados: 740                        │
│ Sucesso: 725       Falhas: 15                              │
│                                                             │
│ Tempo Decorrido: 2h 30min                                  │
│ Tempo Estimado: 1h 40min                                   │
│                                                             │
│ Velocidade: 5.2 docs/min                                   │
│                                                             │
│ [Pausar]  [Cancelar]  [Ver Falhas]                        │
└─────────────────────────────────────────────────────────────┘
```

### Fluxos Alternativos

**FA01 - Agendar Lote**
- **Condicao:** Admin quer processar a noite
- **Acao:** Sistema agenda execucao

**FA02 - Pausar e Retomar**
- **Condicao:** Admin precisa interromper
- **Acao:** Sistema salva progresso

### Excecoes

**EX01 - Recursos Insuficientes**
- **Condicao:** Muitos documentos
- **Acao:** Sistema sugere dividir lote

### Pos-condicoes
- Lote processado
- Relatorio gerado
- Admin notificado

### Regras de Negocio Aplicaveis
- RN-025.2: Processamento em lote

---

## UC03 - Priorizar OCR Retroativo

### Descricao
Sistema gerencia prioridades de processamento OCR retroativo.

### Atores
- Sistema (automatico)
- Administrador (configuracao)

### Pre-condicoes
- Fila de OCR com itens
- Regras de prioridade definidas

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Recebe nova solicitacao |
| 2 | - | Avalia criterios de prioridade |
| 3 | - | Calcula score de prioridade |
| 4 | - | Insere na posicao correta |
| 5 | - | Reordena fila se necessario |

### Criterios de Prioridade

| Criterio | Peso | Descricao |
|----------|------|-----------|
| Urgencia Manual | 5x | Usuario marcou urgente |
| Tipo Critico | 3x | Certidoes, escrituras |
| Tempo na Fila | 2x | FIFO ajustado |
| Tamanho | 1x | Documentos menores primeiro |
| Horario | 1x | Fora do pico |

### Calculo de Score

```
Score = (Urgencia * 5) + (TipoCritico * 3) + (TempoFila * 2) +
        (1/Tamanho) + (ForaPico * 1)

Exemplo:
- Certidao Urgente, 1h na fila, 3 paginas, horario comercial
- Score = (1*5) + (1*3) + (1*2) + (1/3) + (0*1) = 10.33

- Escritura Normal, 5h na fila, 50 paginas, madrugada
- Score = (0*5) + (1*3) + (5*2) + (1/50) + (1*1) = 14.02
```

### Interface de Gestao de Fila

```
┌─────────────────────────────────────────────────────────────────────┐
│ Fila de OCR Retroativo                     Total: 156 documentos   │
├─────────────────────────────────────────────────────────────────────┤
│ # │ Score │ Doc        │ Tipo       │ Urgente │ Na Fila │ Status  │
│───│───────│────────────│────────────│─────────│─────────│─────────│
│ 1 │ 15.3  │ #12345    │ Certidao   │ Sim     │ 2h      │ 🔄 Proc │
│ 2 │ 14.0  │ #12346    │ Escritura  │ Nao     │ 5h      │ ⏳ Fila │
│ 3 │ 12.5  │ #12347    │ Certidao   │ Nao     │ 3h      │ ⏳ Fila │
│ 4 │ 10.2  │ #12348    │ Protocolo  │ Nao     │ 1h      │ ⏳ Fila │
│ ...                                                                 │
├─────────────────────────────────────────────────────────────────────┤
│ [Reordenar Manual]  [Pausar Fila]  [Limpar Concluidos]             │
└─────────────────────────────────────────────────────────────────────┘
```

### Fluxos Alternativos

**FA01 - Promocao Manual**
- **Condicao:** Admin quer priorizar item
- **Acao:** Sistema move para topo

**FA02 - Despriorizacao**
- **Condicao:** Lote em segundo plano
- **Acao:** Sistema reduz prioridade

### Excecoes

**EX01 - Fila Muito Grande**
- **Condicao:** > 10.000 itens
- **Acao:** Sistema alerta admin

### Pos-condicoes
- Fila ordenada
- Processamento otimizado

### Regras de Negocio Aplicaveis
- RN-025.3: Gestao de prioridades

---

## UC04 - Comparar Resultados OCR

### Descricao
Usuario compara resultados de diferentes processamentos OCR.

### Atores
- Operador/Escrevente
- Supervisor

### Pre-condicoes
- Documento com multiplos OCRs
- Resultados armazenados

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario acessa documento | - |
| 2 | Clica em "Historico OCR" | - |
| 3 | - | Lista versoes de OCR |
| 4 | Usuario seleciona duas versoes | - |
| 5 | - | Exibe comparacao lado a lado |
| 6 | Usuario avalia diferencas | - |
| 7 | Usuario seleciona versao preferida | - |
| 8 | - | Define versao ativa |

### Historico de OCR

```json
{
  "documento_id": "uuid",
  "versoes": [
    {
      "id": "ocr-v1",
      "motor": "tesseract",
      "data": "2023-01-15",
      "confianca": 0.75,
      "ativo": false
    },
    {
      "id": "ocr-v2",
      "motor": "azure",
      "data": "2025-11-30",
      "confianca": 0.92,
      "ativo": true
    }
  ]
}
```

### Interface de Comparacao

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Comparacao de OCR - Documento #12345                                    │
├─────────────────────────────────────────────────────────────────────────┤
│ Versao 1 (Tesseract 2023)    │    Versao 2 (Azure 2025)                │
│ Confianca: 75%               │    Confianca: 92% ✓                     │
├─────────────────────────────────────────────────────────────────────────┤
│ "Aos quinze dias do mes     │    "Aos quinze dias do mês              │
│ de janeiro de dois mil e    │    de janeiro de dois mil e             │
│ vinte e cinco, nesta cida   │    vinte e cinco, nesta cidade          │
│ de de S_ao Paulo, nasceu    │    de São Paulo, nasceu                 │
│ J0AO DA SILVA SANT0S..."    │    JOÃO DA SILVA SANTOS..."             │
│                             │                                          │
│ [!] Caracteres estranhos    │    [✓] Acentuacao correta               │
│ [!] Quebras incorretas      │    [✓] Texto limpo                      │
├─────────────────────────────────────────────────────────────────────────┤
│ Diferencas Destacadas:                                                  │
│ - "S_ao" -> "São"           (acentuacao)                               │
│ - "J0AO" -> "JOÃO"          (OCR de O como 0)                          │
│ - "cida de de" -> "cidade"  (quebra de linha)                          │
├─────────────────────────────────────────────────────────────────────────┤
│ [Manter V1]        [Usar V2 (Recomendado)]        [Mesclar Manual]     │
└─────────────────────────────────────────────────────────────────────────┘
```

### Metricas de Comparacao

| Metrica | V1 | V2 | Melhor |
|---------|----|----|--------|
| Confianca | 75% | 92% | V2 |
| Caracteres Estranhos | 12 | 0 | V2 |
| Palavras Reconhecidas | 450 | 478 | V2 |
| Acentuacao | 60% | 98% | V2 |

### Fluxos Alternativos

**FA01 - Mesclar Versoes**
- **Condicao:** Cada versao tem partes melhores
- **Acao:** Sistema permite edicao manual

**FA02 - Exportar Comparacao**
- **Condicao:** Usuario quer documentar
- **Acao:** Sistema gera relatorio

### Excecoes

**EX01 - Versao Unica**
- **Condicao:** Apenas um OCR existe
- **Acao:** Sistema nao permite comparacao

### Pos-condicoes
- Versao preferida selecionada
- Indice atualizado

### Regras de Negocio Aplicaveis
- RN-025.4: Versionamento de OCR

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-025.1 | RF020 | CN01-CN12 |
| UC02 | RN-025.2 | UC01 | CN13-CN25 |
| UC03 | RN-025.3 | UC01 | CN26-CN35 |
| UC04 | RN-025.4 | UC01 | CN36-CN45 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
