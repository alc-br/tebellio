# Casos de Teste Frontend - RF070

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF070 - Abertura com Serie
**CN Relacionado:** CN-RF070-Frontend
**MT Relacionado:** MT-RF070-Frontend
**Tipo:** Frontend (Componentes/UI)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Componente LivroForm | 6 | TC-FE-01 a TC-FE-06 |
| Dropdown Series | 4 | TC-FE-07 a TC-FE-10 |
| Tratamento de Erros | 3 | TC-FE-11 a TC-FE-13 |
| **TOTAL** | **13** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 13 |
| Passou | 0 |
| Falhou | 0 |

---

## Principio de Teste Frontend

> **API sempre MOCKADA.** Testa COMO a interface REAGE a diferentes respostas.

---

## TC-FE-01 - Renderizar dropdown de series

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-01 |
| **Cenario** | CN-FE-01 |
| **Massa** | MT-FE-MOCK-SERIES |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Framework** | Jest + React Testing Library + MSW |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { render, screen, waitFor } from '@testing-library/react';
import { rest } from 'msw';
import { setupServer } from 'msw/node';
import { LivroForm } from './LivroForm';

const server = setupServer(
  rest.get('/api/series', (req, res, ctx) => {
    return res(ctx.json({
      items: [
        { id: 'uuid-sede', codigo: 'SEDE', nome: 'Serie Sede', is_padrao: true },
        { id: 'uuid-d01', codigo: 'DISTRITO-01', nome: 'Distrito 01', is_padrao: false },
        { id: 'uuid-d02', codigo: 'DISTRITO-02', nome: 'Distrito 02', is_padrao: false }
      ]
    }));
  })
);

beforeAll(() => server.listen());
afterEach(() => server.resetHandlers());
afterAll(() => server.close());

describe('LivroForm - Dropdown Series', () => {
  it('TC-FE-01: deve renderizar dropdown com series disponiveis', async () => {
    render(<LivroForm />);

    // Aguardar carregamento das series
    await waitFor(() => {
      expect(screen.getByLabelText(/serie/i)).toBeInTheDocument();
    });

    // Verificar opcoes do dropdown
    const select = screen.getByLabelText(/serie/i);
    expect(select).toHaveAttribute('required');

    // Verificar que tem 3 opcoes
    const options = screen.getAllByRole('option');
    expect(options).toHaveLength(3);

    // Verificar serie padrao pre-selecionada
    expect(select).toHaveValue('uuid-sede');
  });
});
```

#### Criterios de Aprovacao
- [ ] Dropdown renderizado
- [ ] 3 series listadas
- [ ] Serie padrao pre-selecionada
- [ ] Campo marcado como obrigatorio

---

## TC-FE-02 - Pre-selecionar serie padrao

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-02 |
| **Cenario** | CN-FE-02 |
| **Massa** | MT-FE-MOCK-SERIES |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
describe('LivroForm - Serie Padrao', () => {
  it('TC-FE-02: deve pre-selecionar serie padrao', async () => {
    render(<LivroForm />);

    await waitFor(() => {
      expect(screen.getByLabelText(/serie/i)).toHaveValue('uuid-sede');
    });

    // Verificar badge "Padrao"
    expect(screen.getByText(/padrao/i)).toBeInTheDocument();
  });
});
```

---

## TC-FE-03 - Sugerir proximo numero ao selecionar serie

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-03 |
| **Cenario** | CN-FE-03 |
| **Massa** | MT-FE-MOCK-PROXIMO-NUMERO |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
const server = setupServer(
  rest.get('/api/series/:id/proximo-numero', (req, res, ctx) => {
    return res(ctx.json({ proximo_numero: 4 }));
  })
);

describe('LivroForm - Proximo Numero', () => {
  it('TC-FE-03: deve sugerir proximo numero ao selecionar serie', async () => {
    const user = userEvent.setup();
    render(<LivroForm />);

    // Aguardar carregamento
    await waitFor(() => {
      expect(screen.getByLabelText(/serie/i)).toBeInTheDocument();
    });

    // Selecionar serie
    await user.selectOptions(screen.getByLabelText(/serie/i), 'uuid-sede');

    // Verificar sugestao
    await waitFor(() => {
      expect(screen.getByText(/proximo numero sugerido: 4/i)).toBeInTheDocument();
    });

    // Verificar campo preenchido
    expect(screen.getByLabelText(/numero/i)).toHaveValue(4);
  });
});
```

---

## TC-FE-09 - Exibir alerta quando nenhuma serie disponivel

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-09 |
| **Cenario** | CN-FE-09 |
| **Massa** | MT-FE-MOCK-EMPTY-SERIES |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
const server = setupServer(
  rest.get('/api/series', (req, res, ctx) => {
    return res(ctx.json({ items: [], totalCount: 0 }));
  })
);

describe('LivroForm - Sem Series', () => {
  it('TC-FE-09: deve exibir alerta quando sem series', async () => {
    render(<LivroForm />);

    await waitFor(() => {
      expect(screen.getByRole('alert')).toHaveTextContent(/nenhuma serie ativa/i);
    });

    // Botao "Criar Serie" deve estar visivel
    expect(screen.getByRole('button', { name: /criar serie/i })).toBeInTheDocument();

    // Botao "Salvar" deve estar desabilitado
    expect(screen.getByRole('button', { name: /salvar/i })).toBeDisabled();
  });
});
```

---

## TC-FE-10 - Exibir erro para numero duplicado

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-10 |
| **Cenario** | CN-FE-10 |
| **Massa** | MT-FE-MOCK-409-DUPLICADO |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
const server = setupServer(
  rest.post('/api/livros', (req, res, ctx) => {
    return res(
      ctx.status(409),
      ctx.json({
        error: 'conflict',
        message: 'Numero ja utilizado nesta serie'
      })
    );
  })
);

describe('LivroForm - Numero Duplicado', () => {
  it('TC-FE-10: deve exibir erro para numero duplicado', async () => {
    const user = userEvent.setup();
    render(<LivroForm />);

    // Preencher formulario
    await user.selectOptions(screen.getByLabelText(/serie/i), 'uuid-sede');
    await user.type(screen.getByLabelText(/numero/i), '1');
    await user.click(screen.getByRole('button', { name: /salvar/i }));

    // Verificar toast de erro
    await waitFor(() => {
      expect(screen.getByRole('alert')).toHaveTextContent(/numero ja utilizado/i);
    });

    // Campo numero deve estar destacado
    expect(screen.getByLabelText(/numero/i)).toHaveAttribute('aria-invalid', 'true');
  });
});
```

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | UC |
|---------------|---------|-------|-----|
| TC-FE-01 | CN-FE-01 | MT-FE-MOCK-SERIES | UC01 |
| TC-FE-02 | CN-FE-02 | MT-FE-MOCK-SERIES | UC01 |
| TC-FE-03 | CN-FE-03 | MT-FE-MOCK-PROXIMO | UC01 |
| TC-FE-09 | CN-FE-09 | MT-FE-MOCK-EMPTY | UC01 |
| TC-FE-10 | CN-FE-10 | MT-FE-MOCK-409 | UC02 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
