# Casos de Teste Frontend - RF020

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF020 - OCR Automatico na Ingestao
**CN Relacionado:** CN-RF020-Frontend
**MT Relacionado:** MT-RF020-Frontend
**Tipo:** Frontend (Componentes/UI)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Status e Preview | 8 | TC-FE-01 a TC-FE-08 |
| Edicao Manual | 5 | TC-FE-09 a TC-FE-13 |
| Reprocessamento | 4 | TC-FE-14 a TC-FE-17 |
| Estados de Erro | 6 | TC-FE-18 a TC-FE-23 |
| **TOTAL** | **23** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 23 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Testes de Status e Preview (UC01)

### TC-FE-01 - Exibir badge "Processando OCR"

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-01 |
| **Cenario** | CN-FE-01 |
| **Massa** | MT-MOCK-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Componente DocumentoStatus importado
- MSW configurado

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Mock API response | MT-MOCK-01 (PROCESSING) | Mock configurado |
| 2 | Renderizar componente | - | Componente renderizado |
| 3 | Verificar badge | - | Badge "Processando" visivel |
| 4 | Verificar progresso | - | Barra em 45% |
| 5 | Verificar spinner | - | Spinner animado |

#### Codigo de Teste

```javascript
import { render, screen } from '@testing-library/react';
import { rest } from 'msw';
import { setupServer } from 'msw/node';
import DocumentoStatus from '@/components/DocumentoStatus';

const server = setupServer(
  rest.get('/api/ocr/jobs/:id', (req, res, ctx) => {
    return res(ctx.json({
      status: 'PROCESSING',
      progresso: 45,
      motor: 'tesseract'
    }));
  })
);

beforeAll(() => server.listen());
afterEach(() => server.resetHandlers());
afterAll(() => server.close());

test('TC-FE-01: Exibir badge Processando OCR', async () => {
  render(<DocumentoStatus jobId="550e8400-e29b-41d4-a716-446655440300" />);

  expect(await screen.findByText(/Processando OCR/i)).toBeInTheDocument();
  expect(screen.getByRole('progressbar')).toHaveValue(45);
  expect(screen.getByTestId('spinner')).toBeInTheDocument();
});
```

#### Criterios de Aprovacao
- [ ] Badge "Processando" exibido
- [ ] Barra de progresso correta
- [ ] Spinner animando
- [ ] Botao "Cancelar" presente

---

### TC-FE-02 - Exibir preview de texto extraido

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-02 |
| **Cenario** | CN-FE-02 |
| **Massa** | MT-MOCK-02 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```javascript
test('TC-FE-02: Exibir preview de texto', async () => {
  server.use(
    rest.get('/api/ocr/results/:id', (req, res, ctx) => {
      return res(ctx.json({
        texto: 'Certidao de Nascimento\nJoao Silva',
        confidence: 87.5
      }));
    })
  );

  render(<TextoExtraidoPreview resultId="123" />);

  expect(await screen.findByText(/Certidao de Nascimento/i)).toBeInTheDocument();
  expect(screen.getByText(/87\.5%/i)).toBeInTheDocument();
  expect(screen.getByRole('button', { name: /Editar/i })).toBeInTheDocument();
});
```

---

### TC-FE-03 - Exibir confidence score com cores

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-03 |
| **Cenario** | CN-FE-05 |
| **Massa** | MT-MOCK-CONFIDENCE |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Mock confidence 92% | - | Badge verde |
| 2 | Mock confidence 65% | - | Badge amarelo |
| 3 | Mock confidence 35% | - | Badge vermelho |

#### Criterios de Aprovacao
- [ ] > 80%: Badge verde
- [ ] 50-80%: Badge amarelo
- [ ] < 50%: Badge vermelho
- [ ] Percentual exibido corretamente

---

## Testes de Edicao Manual (UC01)

### TC-FE-09 - Abrir editor de texto

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-09 |
| **Cenario** | CN-FE-03 |
| **Massa** | MT-MOCK-02 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```javascript
import userEvent from '@testing-library/user-event';

test('TC-FE-09: Abrir editor de texto', async () => {
  const user = userEvent.setup();
  render(<TextoExtraidoPreview resultId="123" />);

  await user.click(screen.getByRole('button', { name: /Editar/i }));

  expect(screen.getByRole('textbox')).toBeInTheDocument();
  expect(screen.getByRole('button', { name: /Salvar/i })).toBeInTheDocument();
  expect(screen.getByRole('button', { name: /Cancelar/i })).toBeInTheDocument();
});
```

---

### TC-FE-10 - Salvar edicao de texto

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-10 |
| **Cenario** | CN-FE-04 |
| **Massa** | MT-MOCK-02 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```javascript
test('TC-FE-10: Salvar edicao', async () => {
  const user = userEvent.setup();

  server.use(
    rest.put('/api/ocr/results/:id', async (req, res, ctx) => {
      const body = await req.json();
      expect(body.texto).toContain('Texto Editado');
      return res(ctx.json({ success: true }));
    })
  );

  render(<TextoExtraidoEditor resultId="123" />);

  const textbox = screen.getByRole('textbox');
  await user.clear(textbox);
  await user.type(textbox, 'Texto Editado');
  await user.click(screen.getByRole('button', { name: /Salvar/i }));

  expect(await screen.findByText(/Salvo com sucesso/i)).toBeInTheDocument();
});
```

---

## Testes de Reprocessamento (UC05)

### TC-FE-14 - Abrir modal de reprocessamento

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-14 |
| **Cenario** | CN-FE-08 |
| **Massa** | MT-MOCK-02 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```javascript
test('TC-FE-14: Abrir modal reprocessamento', async () => {
  const user = userEvent.setup();
  render(<DocumentoActions docId="123" />);

  await user.click(screen.getByRole('button', { name: /Reprocessar OCR/i }));

  expect(screen.getByText(/Configurar Reprocessamento/i)).toBeInTheDocument();
  expect(screen.getByLabelText(/Motor/i)).toBeInTheDocument();
  expect(screen.getByLabelText(/Idioma/i)).toBeInTheDocument();
});
```

---

### TC-FE-15 - Selecionar motor AWS Textract

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-15 |
| **Cenario** | CN-FE-08 |
| **Massa** | MT-MOCK-REPROCESS |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```javascript
test('TC-FE-15: Selecionar motor AWS', async () => {
  const user = userEvent.setup();
  render(<ReprocessarModal docId="123" />);

  const motorSelect = screen.getByLabelText(/Motor/i);
  await user.selectOptions(motorSelect, 'aws_textract');

  expect(motorSelect).toHaveValue('aws_textract');
});
```

---

## Testes de Estados de Erro

### TC-FE-18 - Exibir erro de OCR falhado

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-18 |
| **Cenario** | CN-FE-11 |
| **Massa** | MT-MOCK-ERROR |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```javascript
test('TC-FE-18: Exibir erro OCR falhado', async () => {
  server.use(
    rest.get('/api/ocr/jobs/:id', (req, res, ctx) => {
      return res(ctx.json({
        status: 'FAILED',
        error: 'TIMEOUT',
        message: 'Tempo limite excedido'
      }));
    })
  );

  render(<DocumentoStatus jobId="123" />);

  expect(await screen.findByText(/Falha no OCR/i)).toBeInTheDocument();
  expect(screen.getByText(/Tempo limite excedido/i)).toBeInTheDocument();
  expect(screen.getByRole('button', { name: /Tentar Novamente/i })).toBeInTheDocument();
});
```

---

### TC-FE-19 - Alerta de baixa confianca

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-19 |
| **Cenario** | CN-FE-16 |
| **Massa** | MT-MOCK-LOW-CONFIDENCE |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```javascript
test('TC-FE-19: Alerta baixa confianca', async () => {
  server.use(
    rest.get('/api/ocr/results/:id', (req, res, ctx) => {
      return res(ctx.json({
        texto: 'Texto extraido',
        confidence: 25,
        requires_review: true
      }));
    })
  );

  render(<TextoExtraidoPreview resultId="123" />);

  expect(await screen.findByText(/Qualidade muito baixa/i)).toBeInTheDocument();
  expect(screen.getByRole('alert')).toHaveClass('alert-danger');
});
```

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | UC |
|---------------|---------|-------|-----|
| TC-FE-01 | CN-FE-01 | MT-MOCK-01 | UC01 |
| TC-FE-02 | CN-FE-02 | MT-MOCK-02 | UC01 |
| TC-FE-03 | CN-FE-05 | MT-MOCK-CONFIDENCE | UC01 |
| TC-FE-09 | CN-FE-03 | MT-MOCK-02 | UC01 |
| TC-FE-10 | CN-FE-04 | MT-MOCK-02 | UC01 |
| TC-FE-14 | CN-FE-08 | MT-MOCK-02 | UC05 |
| TC-FE-18 | CN-FE-11 | MT-MOCK-ERROR | UC04 |

---

## Resultados de Execucao

### Execucao: [DATA]

| Caso de Teste | Status | Tempo | Observacao |
|---------------|--------|-------|------------|
| TC-FE-01 | - | - | - |
| TC-FE-02 | - | - | - |
| TC-FE-03 | - | - | - |

**Resumo:**
- Total: 23
- Passou: 0
- Falhou: 0
- Bloqueado: 0

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
