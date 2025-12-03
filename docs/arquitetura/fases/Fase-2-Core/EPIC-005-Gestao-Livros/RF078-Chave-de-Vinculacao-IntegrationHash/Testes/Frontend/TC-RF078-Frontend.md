# Casos de Teste Frontend - RF078

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF078 - Chave de Vinculacao (IntegrationHash)
**CN Relacionado:** CN-RF078-Frontend
**MT Relacionado:** MT-RF078-Frontend
**Tipo:** Frontend (Componentes/UI)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Formulario de Livro | 6 | TC-FE-01 a TC-FE-06 |
| Busca e Listagem | 4 | TC-FE-07 a TC-FE-10 |
| Validacoes Client-side | 4 | TC-FE-11 a TC-FE-14 |
| Interacoes de Usuario | 3 | TC-FE-15 a TC-FE-17 |
| **TOTAL** | **17** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 17 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Testes de Formulario de Livro (UC01)

### TC-FE-01 - Renderizar campo integration_hash

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-01 |
| **Cenario** | CN-FE-01 |
| **Massa** | N/A |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste (Jest + RTL)

```typescript
import { render, screen } from '@testing-library/react';
import { LivroForm } from '@/components/livros/LivroForm';

describe('LivroForm - Integration Hash', () => {
  it('deve renderizar campo integration_hash', () => {
    render(<LivroForm />);

    const hashInput = screen.getByLabelText(/chave de integracao/i);
    expect(hashInput).toBeInTheDocument();
    expect(hashInput).toHaveAttribute('placeholder');

    const hint = screen.getByText(/UUID para sincronizacao/i);
    expect(hint).toBeInTheDocument();
  });
});
```

#### Criterios de Aprovacao
- [ ] Campo integration_hash visivel
- [ ] Label correta
- [ ] Placeholder exibido
- [ ] Hint text presente

---

### TC-FE-02 - Gerar hash automaticamente

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-02 |
| **Cenario** | CN-FE-02 |
| **Massa** | N/A |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { LivroForm } from '@/components/livros/LivroForm';

it('deve gerar hash automaticamente ao clicar no botao', async () => {
  const user = userEvent.setup();
  render(<LivroForm />);

  const gerarButton = screen.getByRole('button', { name: /gerar hash/i });
  await user.click(gerarButton);

  const hashInput = screen.getByLabelText(/chave de integracao/i);
  const hashValue = hashInput.value;

  // Validar formato UUID v4
  const uuidRegex = /^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i;
  expect(hashValue).toMatch(uuidRegex);
});
```

#### Criterios de Aprovacao
- [ ] Botao "Gerar Hash" visivel
- [ ] Click gera UUID v4 valido
- [ ] Campo preenchido automaticamente
- [ ] Hash editavel apos geracao

---

### TC-FE-03 - Visualizar hash em livro existente

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-03 |
| **Cenario** | CN-FE-03 |
| **Massa** | MT-LIVRO-MOCK-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Mock MSW

```typescript
import { rest } from 'msw';

export const handlers = [
  rest.get('/api/livros/:id', (req, res, ctx) => {
    return res(
      ctx.json({
        id: 'uuid-livro',
        numero: '001',
        integration_hash: 'a1b2c3d4-e5f6-4789-a012-345678901234',
      })
    );
  }),
];
```

#### Codigo de Teste

```typescript
it('deve exibir hash de livro existente', async () => {
  render(<LivroDetalhes id="uuid-livro" />);

  const hashField = await screen.findByLabelText(/chave de integracao/i);
  expect(hashField).toHaveValue('a1b2c3d4-e5f6-4789-a012-345678901234');

  const copyButton = screen.getByRole('button', { name: /copiar/i });
  expect(copyButton).toBeInTheDocument();
});
```

#### Criterios de Aprovacao
- [ ] Hash exibido corretamente
- [ ] Botao "Copiar" visivel
- [ ] Fonte monoespaco aplicada

---

### TC-FE-04 - Submeter formulario sem hash (opcional)

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-04 |
| **Cenario** | CN-FE-04 |
| **Massa** | MT-LIVRO-FORM-DATA |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Mock MSW

```typescript
rest.post('/api/livros', async (req, res, ctx) => {
  const body = await req.json();
  expect(body.integration_hash).toBeUndefined(); // ou null

  return res(ctx.status(201), ctx.json({ id: 'uuid-novo' }));
}),
```

#### Criterios de Aprovacao
- [ ] Formulario aceita campo vazio
- [ ] Nenhum erro de validacao
- [ ] Livro criado com sucesso
- [ ] Hash nao enviado ou null

---

### TC-FE-05 - Validacao visual de formato UUID

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-05 |
| **Cenario** | CN-FE-06 |
| **Massa** | MT-HASH-VALID |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('deve validar formato UUID em tempo real', async () => {
  const user = userEvent.setup();
  render(<LivroForm />);

  const hashInput = screen.getByLabelText(/chave de integracao/i);

  // Hash valido
  await user.type(hashInput, 'a1b2c3d4-e5f6-4789-a012-345678901234');
  await user.tab(); // blur

  expect(hashInput).toHaveClass('border-green-500'); // ou classe de sucesso
  expect(screen.queryByText(/formato invalido/i)).not.toBeInTheDocument();
});
```

#### Criterios de Aprovacao
- [ ] Borda verde para hash valido
- [ ] Icone de check aparece
- [ ] Nenhuma mensagem de erro

---

### TC-FE-06 - Erro visual para hash invalido

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-06 |
| **Cenario** | CN-FE-11 |
| **Massa** | MT-HASH-INVALID |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('deve exibir erro para hash invalido', async () => {
  const user = userEvent.setup();
  render(<LivroForm />);

  const hashInput = screen.getByLabelText(/chave de integracao/i);

  await user.type(hashInput, 'abc-123-invalido');
  await user.tab();

  expect(hashInput).toHaveClass('border-red-500');
  expect(screen.getByText(/formato invalido/i)).toBeInTheDocument();

  const submitButton = screen.getByRole('button', { name: /salvar/i });
  expect(submitButton).toBeDisabled();
});
```

#### Criterios de Aprovacao
- [ ] Borda vermelha
- [ ] Mensagem de erro visivel
- [ ] Botao submit desabilitado

---

## Testes de Busca e Listagem (UC02)

### TC-FE-07 - Renderizar campo de busca por hash

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-07 |
| **Cenario** | CN-FE-07 |
| **Massa** | N/A |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('deve renderizar campo de busca por hash', () => {
  render(<LivrosListagem />);

  const searchInput = screen.getByPlaceholderText(/buscar por hash/i);
  expect(searchInput).toBeInTheDocument();

  const searchIcon = screen.getByTestId('search-icon');
  expect(searchIcon).toBeInTheDocument();
});
```

#### Criterios de Aprovacao
- [ ] Campo de busca visivel
- [ ] Placeholder adequado
- [ ] Icone de lupa presente

---

### TC-FE-08 - Exibir hash na listagem

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-08 |
| **Cenario** | CN-FE-08 |
| **Massa** | MT-LIVROS-LIST-MOCK |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Mock MSW

```typescript
rest.get('/api/livros', (req, res, ctx) => {
  return res(
    ctx.json({
      items: [
        { id: '1', numero: '001', integration_hash: 'a1b2c3d4-e5f6-4789-a012-345678901234' },
        { id: '2', numero: '002', integration_hash: null },
      ],
    })
  );
}),
```

#### Codigo de Teste

```typescript
it('deve exibir hash truncado na listagem', async () => {
  render(<LivrosListagem />);

  const hashCell1 = await screen.findByText(/a1b2c3d4.../i);
  expect(hashCell1).toBeInTheDocument();

  const hashCell2 = await screen.findByText(/N\/A/i);
  expect(hashCell2).toBeInTheDocument();
});
```

#### Criterios de Aprovacao
- [ ] Hash truncado exibido
- [ ] Livros sem hash mostram "N/A"
- [ ] Tooltip ao hover (opcional)

---

### TC-FE-09 - Buscar livro por hash

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-09 |
| **Cenario** | CN-FE-07 |
| **Massa** | MT-LIVRO-MOCK-01 |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('deve buscar livro por hash', async () => {
  const user = userEvent.setup();
  render(<LivrosListagem />);

  const searchInput = screen.getByPlaceholderText(/buscar por hash/i);
  await user.type(searchInput, 'a1b2c3d4-e5f6-4789-a012-345678901234');

  // Aguardar debounce
  await waitFor(() => {
    expect(screen.getByText(/Livro 001/i)).toBeInTheDocument();
  }, { timeout: 1000 });
});
```

#### Criterios de Aprovacao
- [ ] Busca com debounce 500ms
- [ ] Resultados filtrados
- [ ] Loading state exibido

---

### TC-FE-10 - Nenhum resultado na busca

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-10 |
| **Cenario** | CN-FE-13 |
| **Massa** | MT-HASH-INEXISTENTE |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Mock MSW

```typescript
rest.get('/api/livros', (req, res, ctx) => {
  const hash = req.url.searchParams.get('hash');
  if (hash === 'inexistente') {
    return res(ctx.json({ items: [] }));
  }
}),
```

#### Codigo de Teste

```typescript
it('deve exibir mensagem de nenhum resultado', async () => {
  const user = userEvent.setup();
  render(<LivrosListagem />);

  const searchInput = screen.getByPlaceholderText(/buscar por hash/i);
  await user.type(searchInput, 'inexistente');

  const emptyMessage = await screen.findByText(/nenhum livro encontrado/i);
  expect(emptyMessage).toBeInTheDocument();
});
```

#### Criterios de Aprovacao
- [ ] Mensagem "Nenhum livro encontrado"
- [ ] Icone de pasta vazia
- [ ] Botao "Limpar busca"

---

## Testes de Validacoes Client-side

### TC-FE-11 - Validar comprimento maximo

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-11 |
| **Cenario** | CN-FE-12 |
| **Massa** | MT-HASH-LONG |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('deve limitar comprimento a 36 caracteres', async () => {
  const user = userEvent.setup();
  render(<LivroForm />);

  const hashInput = screen.getByLabelText(/chave de integracao/i);

  const longText = 'a'.repeat(50);
  await user.type(hashInput, longText);

  expect(hashInput).toHaveValue(expect.stringMatching(/^.{36}$/));
});
```

#### Criterios de Aprovacao
- [ ] Maximo 36 caracteres
- [ ] Contador exibido
- [ ] Caracteres extras ignorados

---

### TC-FE-12 - Remover espacos automaticamente

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-12 |
| **Cenario** | CN-FE-15 |
| **Massa** | MT-HASH-WITH-SPACES |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('deve remover espacos ao colar hash', async () => {
  const user = userEvent.setup();
  render(<LivroForm />);

  const hashInput = screen.getByLabelText(/chave de integracao/i);

  await user.click(hashInput);
  await user.paste(' a1b2c3d4-e5f6-4789-a012-345678901234 \n');

  expect(hashInput).toHaveValue('a1b2c3d4-e5f6-4789-a012-345678901234');
});
```

#### Criterios de Aprovacao
- [ ] Espacos removidos (trim)
- [ ] Quebras de linha removidas
- [ ] Validacao aplica-se ao valor limpo

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | UC |
|---------------|---------|-------|-----|
| TC-FE-01 | CN-FE-01 | N/A | UC01 |
| TC-FE-02 | CN-FE-02 | N/A | UC01 |
| TC-FE-03 | CN-FE-03 | MT-LIVRO-MOCK-01 | UC01 |
| TC-FE-04 | CN-FE-04 | MT-LIVRO-FORM-DATA | UC01 |
| TC-FE-05 | CN-FE-06 | MT-HASH-VALID | UC01 |
| TC-FE-06 | CN-FE-11 | MT-HASH-INVALID | UC01 |
| TC-FE-07 | CN-FE-07 | N/A | UC02 |
| TC-FE-08 | CN-FE-08 | MT-LIVROS-LIST-MOCK | UC02 |
| TC-FE-09 | CN-FE-07 | MT-LIVRO-MOCK-01 | UC02 |
| TC-FE-10 | CN-FE-13 | MT-HASH-INEXISTENTE | UC02 |

---

## Resultados de Execucao

### Execucao: [DATA]

| Caso de Teste | Status | Tempo | Observacao |
|---------------|--------|-------|------------|
| TC-FE-01 | - | - | - |
| TC-FE-02 | - | - | - |
| TC-FE-03 | - | - | - |

**Resumo:**
- Total: 17
- Passou: 0
- Falhou: 0
- Bloqueado: 0

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
