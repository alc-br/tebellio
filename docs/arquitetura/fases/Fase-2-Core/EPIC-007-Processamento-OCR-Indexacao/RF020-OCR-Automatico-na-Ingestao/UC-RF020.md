# Casos de Uso - RF020

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF020 - OCR Automatico na Ingestao
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Executar OCR na Ingestao | Sistema processa documento recem-enviado |
| UC02 | Configurar Motor OCR | Admin define configuracoes do OCR |
| UC03 | Monitorar Fila de OCR | Sistema gerencia processamento assincrono |
| UC04 | Tratar Falha de OCR | Sistema lida com erros no processamento |
| UC05 | Reprocessar OCR | Usuario solicita novo processamento |

---

## UC01 - Executar OCR na Ingestao

### Descricao
Sistema executa OCR automaticamente quando documento e enviado ao sistema.

### Atores
- Sistema (automatico)

### Pre-condicoes
- Documento enviado ao sistema
- OCR habilitado para o tipo de documento
- Motor OCR disponivel

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Detecta novo documento |
| 2 | - | Verifica configuracao de OCR |
| 3 | - | Enfileira para processamento |
| 4 | - | Seleciona motor OCR |
| 5 | - | Pre-processa imagem |
| 6 | - | Executa reconhecimento |
| 7 | - | Pos-processa texto |
| 8 | - | Armazena resultado |
| 9 | - | Atualiza indice de busca |

### Pipeline de OCR

```
[UPLOAD] -> [FILA] -> [PRE-PROC] -> [OCR] -> [POS-PROC] -> [INDEX]
               |           |          |          |
               v           v          v          v
           Prioriza    Deskew     Engine     Corrige
           por tipo    Binariza   Tesseract  ortografia
                       Resize     ou Azure   Remove ruido
```

### Pre-Processamento de Imagem

| Etapa | Descricao | Configuravel |
|-------|-----------|--------------|
| Deskew | Corrige inclinacao | Sim |
| Binarizacao | Converte para P&B | Sim |
| Remocao de Ruido | Remove artefatos | Sim |
| Normalizacao | Ajusta contraste | Sim |
| Redimensionamento | DPI padrao | Sim |

### Motores de OCR Suportados

| Motor | Tipo | Precisao | Velocidade |
|-------|------|----------|------------|
| Tesseract | Local | Media | Rapida |
| Azure Computer Vision | Cloud | Alta | Media |
| Google Cloud Vision | Cloud | Alta | Media |
| AWS Textract | Cloud | Alta | Media |

### Fluxos Alternativos

**FA01 - Documento Ja Pesquisavel**
- **Condicao:** PDF ja possui texto
- **Acao:** Sistema extrai texto existente

**FA02 - Multiplas Paginas**
- **Condicao:** Documento com varias paginas
- **Acao:** Sistema processa em paralelo

### Excecoes

**EX01 - Imagem Ilegivel**
- **Condicao:** Qualidade muito baixa
- **Acao:** Sistema marca para revisao manual

**EX02 - Motor Indisponivel**
- **Condicao:** Servico de OCR offline
- **Acao:** Sistema reenfileira

### Pos-condicoes
- Texto extraido
- Indice atualizado
- Documento pesquisavel

### Regras de Negocio Aplicaveis
- RN-020.1: OCR automatico na ingestao

---

## UC02 - Configurar Motor OCR

### Descricao
Administrador define configuracoes do motor de OCR.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario com permissao de configuracao

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa "Configuracoes > OCR" | - |
| 2 | - | Exibe configuracoes atuais |
| 3 | Admin seleciona motor padrao | - |
| 4 | Admin configura parametros | - |
| 5 | Admin define prioridades | - |
| 6 | Admin salva | - |
| 7 | - | Valida e aplica |

### Parametros de Configuracao

| Parametro | Tipo | Descricao |
|-----------|------|-----------|
| Motor Padrao | Select | Tesseract, Azure, etc |
| Idiomas | Multi-select | pt-BR, en, es |
| Qualidade Minima | Numero | DPI minimo aceito |
| Timeout | Numero | Segundos max por pagina |
| Retentativas | Numero | Tentativas em falha |
| Processamento Paralelo | Numero | Workers simultaneos |

### Configuracao por Tipo de Documento

| Tipo | Motor | Pre-Processamento |
|------|-------|-------------------|
| Certidao | Azure | Alto |
| Escritura | Tesseract | Medio |
| Protocolo | Tesseract | Baixo |
| Manuscrito | Azure | Maximo |

### Fluxos Alternativos

**FA01 - Testar Configuracao**
- **Condicao:** Admin quer validar
- **Acao:** Sistema executa OCR de teste

### Excecoes

**EX01 - Credenciais Invalidas**
- **Condicao:** API key incorreta
- **Acao:** Sistema alerta e nao salva

### Pos-condicoes
- Configuracoes aplicadas
- Novos uploads usarao config

### Regras de Negocio Aplicaveis
- RN-020.2: Motor configuravel

---

## UC03 - Monitorar Fila de OCR

### Descricao
Sistema gerencia fila de processamento OCR assincrono.

### Atores
- Sistema (automatico)
- Administrador (monitoramento)

### Pre-condicoes
- Sistema em operacao
- Fila de processamento ativa

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Monitora fila continuamente |
| 2 | - | Prioriza por tipo/urgencia |
| 3 | - | Distribui para workers |
| 4 | - | Controla concorrencia |
| 5 | - | Registra metricas |
| 6 | Admin consulta dashboard | - |
| 7 | - | Exibe estatisticas |

### Dashboard de Monitoramento

```
┌─────────────────────────────────────────────────────────┐
│ Monitor de OCR                                          │
├─────────────────────────────────────────────────────────┤
│ Fila: 23 documentos     │  Processando: 4/8 workers    │
│ Prioridade Alta: 5      │  Concluidos Hoje: 1.234      │
│ Prioridade Normal: 18   │  Falhas Hoje: 12             │
├─────────────────────────────────────────────────────────┤
│ Tempo Medio: 2.3s/pag   │  Taxa Sucesso: 99.1%         │
│ Pico: 15:00 (456 docs)  │  Uptime: 99.9%               │
└─────────────────────────────────────────────────────────┘
```

### Estados do Job

| Estado | Descricao |
|--------|-----------|
| QUEUED | Aguardando na fila |
| PROCESSING | Em processamento |
| COMPLETED | Concluido com sucesso |
| FAILED | Falhou |
| RETRY | Aguardando nova tentativa |

### Metricas Coletadas

| Metrica | Descricao |
|---------|-----------|
| queue_size | Tamanho da fila |
| processing_time | Tempo medio |
| success_rate | Taxa de sucesso |
| pages_per_hour | Throughput |
| error_rate | Taxa de erro |

### Fluxos Alternativos

**FA01 - Escalonamento Automatico**
- **Condicao:** Fila muito grande
- **Acao:** Sistema aumenta workers

### Excecoes

**EX01 - Fila Bloqueada**
- **Condicao:** Workers travados
- **Acao:** Sistema alerta admin

### Pos-condicoes
- Fila monitorada
- Metricas registradas

### Regras de Negocio Aplicaveis
- RN-020.3: Processamento assincrono

---

## UC04 - Tratar Falha de OCR

### Descricao
Sistema lida com erros durante processamento OCR.

### Atores
- Sistema (automatico)

### Pre-condicoes
- Erro ocorreu durante OCR

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Detecta falha no OCR |
| 2 | - | Classifica tipo de erro |
| 3 | - | Decide acao (retry/skip/alert) |
| 4 | - | Executa acao |
| 5 | - | Registra log detalhado |
| 6 | - | Notifica se necessario |

### Tipos de Erro

| Erro | Causa | Acao |
|------|-------|------|
| TIMEOUT | Processamento lento | Retry com timeout maior |
| LOW_QUALITY | Imagem ruim | Marca para revisao |
| ENGINE_ERROR | Motor falhou | Tenta motor alternativo |
| OUT_OF_MEMORY | Imagem muito grande | Divide e reprocessa |
| API_LIMIT | Limite de API | Aguarda e retry |
| CORRUPTED | Arquivo corrompido | Skip com alerta |

### Estrategias de Retry

| Tentativa | Delay | Acao |
|-----------|-------|------|
| 1 | Imediato | Mesmo motor |
| 2 | 30s | Mesmo motor |
| 3 | 5min | Motor alternativo |
| 4 | 30min | Motor alternativo |
| 5+ | - | Marca como falha |

### Log de Erro

```json
{
  "document_id": "uuid",
  "page": 3,
  "error_type": "TIMEOUT",
  "engine": "tesseract",
  "attempt": 2,
  "duration_ms": 30000,
  "timestamp": "2025-11-30T14:00:00Z",
  "details": "Page processing exceeded 30s limit"
}
```

### Fluxos Alternativos

**FA01 - Fallback para Motor Local**
- **Condicao:** API cloud indisponivel
- **Acao:** Sistema usa Tesseract local

### Excecoes

**EX01 - Todas Tentativas Falharam**
- **Condicao:** Esgotou retries
- **Acao:** Marca documento, notifica admin

### Pos-condicoes
- Erro tratado
- Log registrado
- Notificacao enviada (se aplicavel)

### Regras de Negocio Aplicaveis
- RN-020.4: Tratamento de falhas

---

## UC05 - Reprocessar OCR

### Descricao
Usuario solicita novo processamento OCR de documento.

### Atores
- Operador/Escrevente
- Administrador

### Pre-condicoes
- Documento existe
- Usuario com permissao

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario acessa documento | - |
| 2 | Clica em "Reprocessar OCR" | - |
| 3 | - | Exibe opcoes |
| 4 | Usuario seleciona configuracao | - |
| 5 | Usuario confirma | - |
| 6 | - | Enfileira para reprocessamento |
| 7 | - | Notifica quando concluido |

### Opcoes de Reprocessamento

| Opcao | Descricao |
|-------|-----------|
| Motor | Escolher motor especifico |
| Idioma | Alterar idioma de reconhecimento |
| Pre-Processamento | Nivel de tratamento |
| Paginas | Todas ou especificas |

### Interface de Reprocessamento

```
┌───────────────────────────────────────┐
│ Reprocessar OCR                       │
│                                       │
│ Documento: Certidao-001.pdf           │
│ OCR Atual: Tesseract (85% confianca)  │
│                                       │
│ Motor: [Azure Vision    v]            │
│ Idioma: [Portugues      v]            │
│ Pre-Proc: [Alto          v]           │
│ Paginas: [Todas          v]           │
│                                       │
│ [Cancelar]         [Reprocessar]      │
└───────────────────────────────────────┘
```

### Fluxos Alternativos

**FA01 - Reprocessamento em Lote**
- **Condicao:** Admin seleciona multiplos documentos
- **Acao:** Sistema enfileira todos

**FA02 - Comparar Resultados**
- **Condicao:** Usuario quer validar
- **Acao:** Sistema exibe diff antes/depois

### Excecoes

**EX01 - Documento em Processamento**
- **Condicao:** Ja esta na fila
- **Acao:** Sistema informa status atual

### Pos-condicoes
- Novo OCR enfileirado
- Usuario notificado ao concluir

### Regras de Negocio Aplicaveis
- RN-020.5: Reprocessamento sob demanda

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-020.1 | RF011 | CN01-CN15 |
| UC02 | RN-020.2 | - | CN16-CN25 |
| UC03 | RN-020.3 | UC01 | CN26-CN35 |
| UC04 | RN-020.4 | UC01 | CN36-CN45 |
| UC05 | RN-020.5 | UC01 | CN46-CN55 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
