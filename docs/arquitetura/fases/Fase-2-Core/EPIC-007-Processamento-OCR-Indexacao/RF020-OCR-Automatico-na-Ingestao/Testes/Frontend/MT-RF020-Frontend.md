# Massa de Teste Frontend - RF020

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF020 - OCR Automatico na Ingestao
**TC Relacionado:** TC-RF020-Frontend
**Tipo:** Frontend (Componentes/UI)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Mocks de API (MSW) | 10 | MT-MOCK-01 a MT-MOCK-10 |
| Props de Componentes | 5 | MT-PROPS-01 a MT-PROPS-05 |
| Estados de UI | 4 | MT-STATE-01 a MT-STATE-04 |

---

## Mocks de API (MSW)

### MT-MOCK-01 - Job em Processamento

| Campo | Valor |
|-------|-------|
| **ID** | MT-MOCK-01 |
| **Endpoint** | GET /api/ocr/jobs/{id} |
| **Status HTTP** | 200 OK |
| **Uso** | TC-FE-01 |

```javascript
// MSW Handler
rest.get('/api/ocr/jobs/:id', (req, res, ctx) => {
  return res(
    ctx.status(200),
    ctx.json({
      job_id: '550e8400-e29b-41d4-a716-446655440300',
      status: 'PROCESSING',
      progresso: 45,
      paginas_processadas: 5,
      paginas_total: 10,
      motor: 'tesseract',
      tempo_decorrido: 15,
      eta: 18
    })
  );
});
```

---

### MT-MOCK-02 - Resultado OCR Completo

| Campo | Valor |
|-------|-------|
| **ID** | MT-MOCK-02 |
| **Endpoint** | GET /api/ocr/results/{id} |
| **Status HTTP** | 200 OK |
| **Uso** | TC-FE-02, TC-FE-09, TC-FE-10 |

```javascript
rest.get('/api/ocr/results/:id', (req, res, ctx) => {
  return res(
    ctx.status(200),
    ctx.json({
      result_id: '550e8400-e29b-41d4-a716-446655440400',
      documento_id: '550e8400-e29b-41d4-a716-446655440200',
      texto: 'Certidao de Nascimento\nJoao Silva\nData de Nascimento: 01/01/2000',
      confidence: 87.5,
      motor: 'tesseract',
      idioma: 'pt-BR',
      status: 'COMPLETED',
      created_at: '2025-12-01T10:00:00Z'
    })
  );
});
```

---

### MT-MOCK-03 - Job Concluido

| Campo | Valor |
|-------|-------|
| **ID** | MT-MOCK-03 |
| **Endpoint** | GET /api/ocr/jobs/{id} |
| **Status HTTP** | 200 OK |

```javascript
rest.get('/api/ocr/jobs/:id', (req, res, ctx) => {
  return res(
    ctx.status(200),
    ctx.json({
      job_id: '550e8400-e29b-41d4-a716-446655440300',
      status: 'COMPLETED',
      progresso: 100,
      confidence: 87.5,
      result_id: '550e8400-e29b-41d4-a716-446655440400',
      tempo_total: 33
    })
  );
});
```

---

### MT-MOCK-04 - Job Falhado

| Campo | Valor |
|-------|-------|
| **ID** | MT-MOCK-04 |
| **Endpoint** | GET /api/ocr/jobs/{id} |
| **Status HTTP** | 200 OK |
| **Uso** | TC-FE-18 |

```javascript
rest.get('/api/ocr/jobs/:id', (req, res, ctx) => {
  return res(
    ctx.status(200),
    ctx.json({
      job_id: '550e8400-e29b-41d4-a716-446655440302',
      status: 'FAILED',
      error: 'TIMEOUT',
      message: 'Tempo limite excedido ao processar pagina 7',
      retries: 3
    })
  );
});
```

---

### MT-MOCK-05 - Salvar Edicao de Texto

| Campo | Valor |
|-------|-------|
| **ID** | MT-MOCK-05 |
| **Endpoint** | PUT /api/ocr/results/{id} |
| **Status HTTP** | 200 OK |
| **Uso** | TC-FE-10 |

```javascript
rest.put('/api/ocr/results/:id', async (req, res, ctx) => {
  const body = await req.json();

  return res(
    ctx.status(200),
    ctx.json({
      success: true,
      result_id: req.params.id,
      texto_atualizado: body.texto,
      updated_at: new Date().toISOString()
    })
  );
});
```

---

### MT-MOCK-06 - Confidence Alta

| Campo | Valor |
|-------|-------|
| **ID** | MT-MOCK-CONFIDENCE-HIGH |
| **Confidence** | 92.5% |
| **Badge Esperado** | Verde |

```javascript
{
  confidence: 92.5,
  status: 'COMPLETED'
}
```

---

### MT-MOCK-07 - Confidence Media

| Campo | Valor |
|-------|-------|
| **ID** | MT-MOCK-CONFIDENCE-MEDIUM |
| **Confidence** | 65.0% |
| **Badge Esperado** | Amarelo |

```javascript
{
  confidence: 65.0,
  status: 'COMPLETED',
  requires_review: false
}
```

---

### MT-MOCK-08 - Confidence Baixa

| Campo | Valor |
|-------|-------|
| **ID** | MT-MOCK-CONFIDENCE-LOW |
| **Confidence** | 25.0% |
| **Badge Esperado** | Vermelho |
| **Uso** | TC-FE-19 |

```javascript
{
  texto: 'Texto com baixa qualidade',
  confidence: 25.0,
  status: 'COMPLETED',
  requires_review: true
}
```

---

### MT-MOCK-09 - Reprocessar OCR

| Campo | Valor |
|-------|-------|
| **ID** | MT-MOCK-REPROCESS |
| **Endpoint** | POST /api/ocr/reprocess |
| **Status HTTP** | 202 Accepted |
| **Uso** | TC-FE-14, TC-FE-15 |

```javascript
rest.post('/api/ocr/reprocess', async (req, res, ctx) => {
  const body = await req.json();

  return res(
    ctx.status(202),
    ctx.json({
      job_id: '550e8400-e29b-41d4-a716-446655440350',
      documento_id: body.documento_id,
      motor: body.motor,
      status: 'QUEUED',
      message: 'Reprocessamento iniciado'
    })
  );
});
```

---

### MT-MOCK-10 - Historico de Processamentos

| Campo | Valor |
|-------|-------|
| **ID** | MT-MOCK-HISTORICO |
| **Endpoint** | GET /api/ocr/historico/{doc_id} |
| **Status HTTP** | 200 OK |

```javascript
rest.get('/api/ocr/historico/:docId', (req, res, ctx) => {
  return res(
    ctx.status(200),
    ctx.json({
      historico: [
        {
          job_id: '550e8400-e29b-41d4-a716-446655440301',
          motor: 'tesseract',
          confidence: 87.5,
          created_at: '2025-12-01T10:00:00Z',
          status: 'COMPLETED'
        },
        {
          job_id: '550e8400-e29b-41d4-a716-446655440350',
          motor: 'aws_textract',
          confidence: 94.2,
          created_at: '2025-12-01T11:00:00Z',
          status: 'COMPLETED',
          is_current: true
        }
      ]
    })
  );
});
```

---

### MT-MOCK-ERROR - Erro de API

| Campo | Valor |
|-------|-------|
| **ID** | MT-MOCK-ERROR |
| **Status HTTP** | 500 Internal Server Error |

```javascript
rest.get('/api/ocr/results/:id', (req, res, ctx) => {
  return res(
    ctx.status(500),
    ctx.json({
      error: 'internal_server_error',
      message: 'Erro ao carregar resultado OCR'
    })
  );
});
```

---

## Props de Componentes

### MT-PROPS-01 - DocumentoStatus

```javascript
const props = {
  jobId: '550e8400-e29b-41d4-a716-446655440300',
  onCancelar: jest.fn(),
  pollingInterval: 2000
};
```

---

### MT-PROPS-02 - TextoExtraidoPreview

```javascript
const props = {
  resultId: '550e8400-e29b-41d4-a716-446655440400',
  editable: true,
  onEditar: jest.fn()
};
```

---

### MT-PROPS-03 - TextoExtraidoEditor

```javascript
const props = {
  resultId: '550e8400-e29b-41d4-a716-446655440400',
  textoInicial: 'Certidao de Nascimento\nJoao Silva',
  onSalvar: jest.fn(),
  onCancelar: jest.fn()
};
```

---

### MT-PROPS-04 - ReprocessarModal

```javascript
const props = {
  documentoId: '550e8400-e29b-41d4-a716-446655440200',
  isOpen: true,
  onClose: jest.fn(),
  onReprocessar: jest.fn()
};
```

---

### MT-PROPS-05 - ConfidenceBadge

```javascript
const propsAlta = {
  confidence: 92.5,
  showTooltip: true
};

const propsMedia = {
  confidence: 65.0
};

const propsBaixa = {
  confidence: 25.0,
  requiresReview: true
};
```

---

## Estados de UI

### MT-STATE-01 - Estado Loading

```javascript
const loadingState = {
  isLoading: true,
  error: null,
  data: null
};
```

---

### MT-STATE-02 - Estado Success

```javascript
const successState = {
  isLoading: false,
  error: null,
  data: {
    texto: 'Certidao de Nascimento',
    confidence: 87.5
  }
};
```

---

### MT-STATE-03 - Estado Error

```javascript
const errorState = {
  isLoading: false,
  error: {
    message: 'Erro ao carregar OCR',
    code: 'OCR_LOAD_ERROR'
  },
  data: null
};
```

---

### MT-STATE-04 - Estado Processing

```javascript
const processingState = {
  status: 'PROCESSING',
  progresso: 45,
  canCancel: true
};
```

---

## Fixtures de Teste

### Texto Exemplo

```javascript
export const textoExemploCertidao = `Certidao de Nascimento

Nome: Joao Silva
Data de Nascimento: 01/01/2000
Naturalidade: Sao Paulo - SP
Nome da Mae: Maria Silva
Nome do Pai: Jose Silva

Cartorio do 1o Oficio de Notas
Sao Paulo - SP
`;
```

---

### Texto Longo (> 10.000 caracteres)

```javascript
export const textoLongo = 'Lorem ipsum dolor sit amet...'.repeat(500);
// Total: ~15.000 caracteres
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Tipo | Proposito |
|-------|-------------|------|-----------|
| MT-MOCK-01 | TC-FE-01 | MSW | Job em processamento |
| MT-MOCK-02 | TC-FE-02, TC-FE-09, TC-FE-10 | MSW | Resultado completo |
| MT-MOCK-04 | TC-FE-18 | MSW | Job falhado |
| MT-MOCK-08 | TC-FE-19 | MSW | Baixa confianca |
| MT-PROPS-01 | TC-FE-01 | Props | DocumentoStatus |
| MT-PROPS-02 | TC-FE-02 | Props | TextoPreview |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
