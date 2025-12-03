# Casos de Uso - RF024

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF024 - Mesa de Indexacao Inteligente
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Acessar Mesa de Indexacao | Usuario acessa fila de documentos para indexar |
| UC02 | Indexar Documento | Usuario preenche metadados do documento |
| UC03 | Distribuir Documentos | Sistema distribui trabalho entre indexadores |
| UC04 | Revisar Indexacao | Supervisor valida indexacao realizada |
| UC05 | Medir Produtividade | Sistema gera metricas de indexacao |

---

## UC01 - Acessar Mesa de Indexacao

### Descricao
Usuario acessa sua fila de documentos pendentes de indexacao.

### Atores
- Indexador
- Operador/Escrevente

### Pre-condicoes
- Usuario autenticado
- Permissao de indexacao

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario acessa "Mesa de Indexacao" | - |
| 2 | - | Carrega fila do usuario |
| 3 | - | Ordena por prioridade |
| 4 | - | Exibe lista de documentos |
| 5 | - | Mostra preview do primeiro |
| 6 | Usuario seleciona documento | - |
| 7 | - | Abre documento para indexacao |

### Interface da Mesa

```
┌─────────────────────────────────────────────────────────────────────┐
│ Mesa de Indexacao                            Usuario: Maria Santos  │
├─────────────────────────────────────────────────────────────────────┤
│ Minha Fila: 23 docs   │  Concluidos Hoje: 45  │  Meta: 50/dia      │
├─────────────────────────────────────────────────────────────────────┤
│ FILA                  │  PREVIEW + FORMULARIO                       │
│ ┌───────────────────┐ │  ┌────────────────────────────────────────┐│
│ │ 🔴 #001 Urgente   │ │  │                                        ││
│ │    Nascimento     │ │  │         [IMAGEM DO DOCUMENTO]          ││
│ │    15min atras    │ │  │                                        ││
│ ├───────────────────┤ │  └────────────────────────────────────────┘│
│ │ 🟡 #002 Alta      │ │                                            │
│ │    Casamento      │ │  Nome: [Joao da Silva        ] 🤖 92%     │
│ │    30min atras    │ │  Data: [15/01/2025           ] 🤖 95%     │
│ ├───────────────────┤ │  Pai:  [                     ]            │
│ │ 🟢 #003 Normal    │ │  Mae:  [Maria Santos         ] 🤖 88%     │
│ │    Obito          │ │                                            │
│ │    1h atras       │ │  [Pular]  [Problema]  [Salvar e Proximo]  │
│ └───────────────────┘ │                                            │
└─────────────────────────────────────────────────────────────────────┘
```

### Filtros de Fila

| Filtro | Opcoes |
|--------|--------|
| Status | Pendente, Em Andamento, Devolvido |
| Prioridade | Urgente, Alta, Normal, Baixa |
| Tipo | Nascimento, Casamento, Obito, etc |
| Data Upload | Hoje, Ultimos 7 dias, Mes |

### Ordenacao

| Criterio | Descricao |
|----------|-----------|
| Prioridade | Urgentes primeiro |
| FIFO | Primeiro a entrar, primeiro a sair |
| SLA | Proximo a vencer deadline |
| Complexidade | Simples primeiro |

### Fluxos Alternativos

**FA01 - Fila Vazia**
- **Condicao:** Nenhum documento pendente
- **Acao:** Sistema exibe mensagem de parabens

**FA02 - Buscar na Fila**
- **Condicao:** Usuario procura documento especifico
- **Acao:** Sistema permite busca por numero/tipo

### Excecoes

**EX01 - Documento Travado**
- **Condicao:** Outro usuario indexando
- **Acao:** Sistema exibe "Em uso por..."

### Pos-condicoes
- Mesa exibida
- Documento selecionado para indexacao

### Regras de Negocio Aplicaveis
- RN-024.1: Acesso a mesa de indexacao

---

## UC02 - Indexar Documento

### Descricao
Usuario preenche metadados de documento na mesa de indexacao.

### Atores
- Indexador

### Pre-condicoes
- Documento selecionado
- Usuario possui permissao

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Exibe documento e formulario |
| 2 | - | Pre-preenche campos (IA) |
| 3 | Usuario visualiza documento | - |
| 4 | Usuario revisa/completa campos | - |
| 5 | Usuario usa atalhos de teclado | - |
| 6 | Usuario salva | - |
| 7 | - | Valida campos |
| 8 | - | Salva metadados |
| 9 | - | Carrega proximo documento |

### Layout de Indexacao

```
┌────────────────────────────────────┬────────────────────────────────┐
│ VISUALIZADOR                       │ FORMULARIO                     │
│                                    │                                │
│ ┌────────────────────────────────┐ │ Tipo: Certidao Nascimento     │
│ │                                │ │                                │
│ │                                │ │ Nome *                         │
│ │      [IMAGEM DO DOCUMENTO]     │ │ [Joao da Silva Santos    ]    │
│ │                                │ │                                │
│ │                                │ │ Data Nascimento *              │
│ │                                │ │ [15/01/2025              ]    │
│ │                                │ │                                │
│ │                                │ │ Nome do Pai                    │
│ │                                │ │ [Jose Santos             ]    │
│ └────────────────────────────────┘ │                                │
│                                    │ Nome da Mae *                  │
│ [◀ Anterior] Pag 1/3 [Proximo ▶]  │ [Maria Oliveira          ]    │
│                                    │                                │
│ [Zoom +] [Zoom -] [Rotacionar]    │ Local *                        │
│                                    │ [Sao Paulo - SP          ]    │
│                                    │                                │
│                                    │ [Pular] [Salvar] [Tab: Prox]  │
└────────────────────────────────────┴────────────────────────────────┘
```

### Atalhos de Teclado

| Atalho | Acao |
|--------|------|
| Tab | Proximo campo |
| Shift+Tab | Campo anterior |
| Ctrl+Enter | Salvar e proximo |
| Ctrl+S | Salvar |
| Ctrl+P | Pular documento |
| Ctrl+Shift+R | Reportar problema |
| F1 | Ajuda |
| +/- | Zoom in/out |
| R | Rotacionar 90° |

### Validacoes em Tempo Real

| Campo | Validacao | Feedback |
|-------|-----------|----------|
| CPF | Digito verificador | ✓ ou ✗ ao lado |
| Data | Formato valido | Calendario |
| Obrigatorio | Nao vazio | Borda vermelha |
| Padrao | Regex | Mensagem inline |

### Fluxos Alternativos

**FA01 - Salvar Parcial**
- **Condicao:** Usuario quer pausar
- **Acao:** Sistema salva como rascunho

**FA02 - Pular Documento**
- **Condicao:** Usuario nao consegue indexar
- **Acao:** Sistema move para revisao

**FA03 - Reportar Problema**
- **Condicao:** Documento com defeito
- **Acao:** Sistema marca e notifica admin

### Excecoes

**EX01 - Campos Obrigatorios Vazios**
- **Condicao:** Usuario tenta salvar incompleto
- **Acao:** Sistema destaca campos faltantes

### Pos-condicoes
- Documento indexado
- Proximo documento carregado
- Metricas atualizadas

### Regras de Negocio Aplicaveis
- RN-024.2: Fluxo de indexacao

---

## UC03 - Distribuir Documentos

### Descricao
Sistema distribui documentos automaticamente entre indexadores.

### Atores
- Sistema (automatico)
- Supervisor (configuracao)

### Pre-condicoes
- Documentos na fila geral
- Indexadores disponiveis

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Monitora fila geral |
| 2 | - | Identifica indexadores disponiveis |
| 3 | - | Calcula carga de cada um |
| 4 | - | Aplica algoritmo de distribuicao |
| 5 | - | Atribui documentos |
| 6 | - | Notifica indexadores |

### Algoritmos de Distribuicao

| Algoritmo | Descricao |
|-----------|-----------|
| Round-Robin | Distribuicao circular igualitaria |
| Carga Balanceada | Menos documentos, mais atribuicao |
| Especialidade | Por competencia do indexador |
| Produtividade | Mais produtivo recebe mais |

### Configuracao de Distribuicao

```
┌─────────────────────────────────────────────────────────────┐
│ Configurar Distribuicao                                     │
├─────────────────────────────────────────────────────────────┤
│ Algoritmo: [Carga Balanceada    v]                         │
│                                                             │
│ Limite por Indexador:                                       │
│   Maximo na fila: [30       ] documentos                   │
│   Maximo por hora: [20      ] documentos                   │
│                                                             │
│ Prioridades:                                                │
│   [ ] Respeitar especialidade do indexador                 │
│   [x] Considerar produtividade historica                   │
│   [x] Balancear tipos de documento                         │
│                                                             │
│ Indexadores Ativos:                                         │
│   [x] Maria Santos - CIVIL (prod: 45/dia)                  │
│   [x] Joao Silva - NOTAS (prod: 38/dia)                    │
│   [ ] Pedro Costa - Ferias                                  │
│                                                             │
│ [Cancelar]                              [Salvar]            │
└─────────────────────────────────────────────────────────────┘
```

### Especialidades

| Indexador | Competencias | Preferencia |
|-----------|--------------|-------------|
| Maria | CIVIL, RTD | Certidoes |
| Joao | NOTAS | Escrituras |
| Pedro | IMOVEIS | Matriculas |

### Fluxos Alternativos

**FA01 - Distribuicao Manual**
- **Condicao:** Supervisor quer controlar
- **Acao:** Interface de drag-drop

**FA02 - Redistribuicao**
- **Condicao:** Indexador ausente
- **Acao:** Sistema redistribui fila

### Excecoes

**EX01 - Todos Ocupados**
- **Condicao:** Nenhum indexador disponivel
- **Acao:** Documentos aguardam na fila geral

### Pos-condicoes
- Documentos distribuidos
- Filas individuais atualizadas

### Regras de Negocio Aplicaveis
- RN-024.3: Distribuicao automatica

---

## UC04 - Revisar Indexacao

### Descricao
Supervisor valida qualidade da indexacao realizada.

### Atores
- Supervisor
- Revisor

### Pre-condicoes
- Documentos indexados
- Configuracao de revisao ativa

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Supervisor acessa "Revisao" | - |
| 2 | - | Carrega documentos para revisar |
| 3 | - | Exibe documento e indexacao |
| 4 | Supervisor avalia qualidade | - |
| 5 | Supervisor aprova ou rejeita | - |
| 6 | - | Registra resultado |
| 7 | - | Atualiza metricas do indexador |

### Criterios de Amostragem

| Criterio | Descricao |
|----------|-----------|
| Aleatorio | X% de todos documentos |
| Novo Indexador | 100% nos primeiros dias |
| Erro Anterior | Maior amostra |
| Tipo Critico | 100% de certidoes |

### Interface de Revisao

```
┌─────────────────────────────────────────────────────────────────────┐
│ Revisao de Indexacao                                                │
├─────────────────────────────────────────────────────────────────────┤
│ Documento: #12345                    Indexador: Maria Santos        │
│ Tipo: Certidao de Nascimento        Tempo: 2min 15s                │
├─────────────────────────────────────────────────────────────────────┤
│ DOCUMENTO                  │  CAMPOS INDEXADOS                      │
│ ┌────────────────────────┐ │                                        │
│ │                        │ │  Nome: Joao da Silva Santos      [✓]  │
│ │  [IMAGEM]              │ │  Data: 15/01/2025                [✓]  │
│ │                        │ │  Pai:  Jose Santos               [?]  │
│ │                        │ │  Mae:  Maria Oliveira            [✓]  │
│ │                        │ │  Local: Sao Paulo                [✓]  │
│ └────────────────────────┘ │                                        │
│                            │  Qualidade Geral: [████████░░] 80%    │
├─────────────────────────────────────────────────────────────────────┤
│ Comentario (opcional):                                              │
│ [Nome do pai parece incompleto, verificar sobrenome               ]│
│                                                                     │
│ [Reprovar e Devolver]  [Aprovar com Ressalvas]  [Aprovar]          │
└─────────────────────────────────────────────────────────────────────┘
```

### Resultado da Revisao

| Resultado | Acao |
|-----------|------|
| Aprovado | Documento finalizado |
| Aprovado com Ressalvas | Finalizado + feedback |
| Reprovado | Devolvido para correcao |

### Feedback ao Indexador

```
┌─────────────────────────────────────────────────────────────┐
│ 📋 Feedback de Revisao                                      │
├─────────────────────────────────────────────────────────────┤
│ Documento #12345 foi devolvido para correcao               │
│                                                             │
│ Motivo: Nome do pai incompleto                             │
│ Campo: nome_pai                                            │
│ Valor atual: "Jose Santos"                                 │
│ Observacao: "Verificar sobrenome no documento"             │
│                                                             │
│ [Ver Documento]                                            │
└─────────────────────────────────────────────────────────────┘
```

### Fluxos Alternativos

**FA01 - Revisao em Lote**
- **Condicao:** Muitos documentos
- **Acao:** Sistema permite aprovar multiplos

### Excecoes

**EX01 - Conflito de Revisao**
- **Condicao:** Documento ja foi alterado
- **Acao:** Sistema alerta revisor

### Pos-condicoes
- Revisao registrada
- Metricas atualizadas
- Feedback enviado

### Regras de Negocio Aplicaveis
- RN-024.4: Revisao de qualidade

---

## UC05 - Medir Produtividade

### Descricao
Sistema gera metricas de produtividade da indexacao.

### Atores
- Sistema (automatico)
- Supervisor (consulta)

### Pre-condicoes
- Documentos indexados
- Periodo de analise definido

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Supervisor acessa "Relatorios" | - |
| 2 | - | Exibe dashboard de produtividade |
| 3 | Supervisor seleciona periodo | - |
| 4 | - | Calcula metricas |
| 5 | - | Gera graficos |
| 6 | Supervisor exporta se necessario | - |

### Metricas Coletadas

| Metrica | Descricao | Calculo |
|---------|-----------|---------|
| Docs/Dia | Documentos por dia | Total / Dias trabalhados |
| Tempo Medio | Tempo por documento | Soma tempos / Total docs |
| Taxa Aprovacao | Aprovados na revisao | Aprovados / Revisados |
| Taxa Erro | Erros encontrados | Erros / Total |
| Eficiencia | Produtividade vs media | Individual / Media equipe |

### Dashboard de Produtividade

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Produtividade - Novembro 2025                                           │
├─────────────────────────────────────────────────────────────────────────┤
│ RESUMO GERAL                                                            │
│ Total Indexados: 1.234    │  Media/Dia: 45    │  Tempo Medio: 2min 30s │
├─────────────────────────────────────────────────────────────────────────┤
│ POR INDEXADOR                                                           │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │ Indexador     │ Docs  │ Media/Dia │ Tempo Med │ Aprovacao │ Efic   ││
│ │───────────────│───────│───────────│───────────│───────────│────────││
│ │ Maria Santos  │  520  │    52     │   2:15    │   98%     │ 115%   ││
│ │ Joao Silva    │  480  │    48     │   2:30    │   95%     │ 107%   ││
│ │ Pedro Costa   │  234  │    38     │   3:00    │   90%     │  84%   ││
│ └─────────────────────────────────────────────────────────────────────┘│
├─────────────────────────────────────────────────────────────────────────┤
│ GRAFICO: Documentos por Dia                                             │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │ 60│     *                                                           ││
│ │   │   * * *   *                                                     ││
│ │ 40│ *       *   * *                                                 ││
│ │   │               * *                                               ││
│ │ 20│                                                                 ││
│ │   └───────────────────────────────────────────────────────────────  ││
│ │     01  05  10  15  20  25  30                                      ││
│ └─────────────────────────────────────────────────────────────────────┘│
└─────────────────────────────────────────────────────────────────────────┘
```

### Alertas de Produtividade

| Alerta | Condicao | Acao |
|--------|----------|------|
| Baixa Produtividade | < 70% da media | Notifica supervisor |
| Alta Taxa Erro | > 10% erros | Revisao obrigatoria |
| Fila Atrasada | SLA em risco | Redistribui |
| Record | Melhor dia | Parabeniza |

### Relatorios Disponiveis

| Relatorio | Descricao |
|-----------|-----------|
| Diario | Resumo do dia |
| Semanal | Comparativo semanal |
| Mensal | Visao consolidada |
| Por Tipo | Produtividade por tipo de documento |
| Individual | Detalhes por indexador |

### Fluxos Alternativos

**FA01 - Exportar Relatorio**
- **Condicao:** Supervisor quer PDF/Excel
- **Acao:** Sistema gera arquivo

### Excecoes

**EX01 - Dados Insuficientes**
- **Condicao:** Periodo muito curto
- **Acao:** Sistema alerta sobre confiabilidade

### Pos-condicoes
- Metricas calculadas
- Dashboard atualizado
- Relatorios disponiveis

### Regras de Negocio Aplicaveis
- RN-024.5: Metricas de produtividade

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-024.1 | RF021 | CN01-CN12 |
| UC02 | RN-024.2 | UC01 | CN13-CN28 |
| UC03 | RN-024.3 | UC01 | CN29-CN38 |
| UC04 | RN-024.4 | UC02 | CN39-CN50 |
| UC05 | RN-024.5 | UC02 | CN51-CN60 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
