# Casos de Teste Frontend - RF072

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF072 - Validacao de Paginacao
**CN Relacionado:** CN-RF072-Frontend
**MT Relacionado:** MT-RF072-Frontend
**Tipo:** Frontend (Componentes/UI)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Upload Simplex | 3 | TC-FE-01 a TC-FE-03 |
| Upload Duplex | 4 | TC-FE-04 a TC-FE-07 |
| Relatorio Integridade | 3 | TC-FE-08 a TC-FE-10 |
| Correcao de Lacunas | 2 | TC-FE-11, TC-FE-12 |
| Tratamento de Erros | 3 | TC-FE-13 a TC-FE-15 |
| Acessibilidade | 2 | TC-FE-16, TC-FE-17 |
| **TOTAL** | **17** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 17 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Principio de Teste Frontend

> **API sempre MOCKADA com MSW.** Testamos COMO a interface REAGE a diferentes respostas.

---

## Testes de Upload Simplex (UC01)

### TC-FE-01 - Renderizacao completa do formulario simplex

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-01 |
| **Cenario** | CN-FE-01 |
| **Massa** | MT-FE-MOCK-LIVRO-SIMPLEX |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { render, screen } from '@testing-library/react';
import { FormularioUploadPagina } from './FormularioUploadPagina';
import { server } from '@/mocks/server';
import { rest } from 'msw';

describe('FormularioUploadPagina - Simplex', () => {
  it('TC-FE-01: deve renderizar formulario para livro simplex', async () => {
    // Mock API retorna livro simplex
    server.use(
      rest.get('/api/livros/:id', (req, res, ctx) => {
        return res(
          ctx.json({
            id: '550e8400-e29b-41d4-a716-446655440101',
            paginacao: 'SIMPLEX',
            proxima_pagina: 4
          })
        );
      })
    );

    render(<FormularioUploadPagina livroId="550e8400-e29b-41d4-a716-446655440101" />);

    expect(await screen.findByText(/Proxima pagina: 4/i)).toBeInTheDocument();
    expect(screen.getByText(/Livro simplex - apenas frente/i)).toBeInTheDocument();
    expect(screen.queryByLabelText(/Verso/i)).not.toBeInTheDocument();
    expect(screen.getByRole('button', { name: /Inserir Pagina/i })).toBeEnabled();
  });
});
```

---

### TC-FE-02 - Upload de pagina simplex com sucesso

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-02 |
| **Cenario** | CN-FE-02 |
| **Massa** | MT-FE-MOCK-UPLOAD-SUCCESS |
| **Prioridade** | Critica |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { FormularioUploadPagina } from './FormularioUploadPagina';
import { server } from '@/mocks/server';
import { rest } from 'msw';

describe('FormularioUploadPagina - Simplex', () => {
  it('TC-FE-02: deve fazer upload de pagina simplex com sucesso', async () => {
    const user = userEvent.setup();

    server.use(
      rest.post('/api/paginas', (req, res, ctx) => {
        return res(
          ctx.status(201),
          ctx.json({
            id: 'new-page-id',
            numero_pagina: 4,
            numero_folha: 4,
            lado: 'FRENTE'
          })
        );
      })
    );

    render(<FormularioUploadPagina livroId="livro-simplex" />);

    // Simular upload de arquivo
    const file = new File(['dummy content'], 'page-4.jpg', { type: 'image/jpeg' });
    const input = screen.getByLabelText(/Selecione a imagem/i);
    await user.upload(input, file);

    // Verificar preview
    expect(await screen.findByText('page-4.jpg')).toBeInTheDocument();

    // Submeter
    const submitButton = screen.getByRole('button', { name: /Inserir Pagina/i });
    await user.click(submitButton);

    // Verificar loading
    expect(submitButton).toBeDisabled();
    expect(screen.getByRole('progressbar')).toBeInTheDocument();

    // Verificar sucesso
    await waitFor(() => {
      expect(screen.getByText(/Pagina 4 inserida com sucesso/i)).toBeInTheDocument();
    });
  });
});
```

---

### TC-FE-03 - Preview de imagem antes do upload

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-03 |
| **Cenario** | CN-FE-03 |
| **Massa** | N/A |
| **Prioridade** | Alta |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('TC-FE-03: deve exibir preview da imagem selecionada', async () => {
  const user = userEvent.setup();

  render(<FormularioUploadPagina livroId="livro-simplex" />);

  const file = new File(['dummy'], 'test-page.jpg', { type: 'image/jpeg' });
  const input = screen.getByLabelText(/Selecione a imagem/i);

  await user.upload(input, file);

  expect(await screen.findByAltText(/Preview/i)).toBeInTheDocument();
  expect(screen.getByText('test-page.jpg')).toBeInTheDocument();
  expect(screen.getByText(/~0 KB/i)).toBeInTheDocument();
  expect(screen.getByRole('button', { name: /Remover/i })).toBeInTheDocument();
});
```

---

## Testes de Upload Duplex (UC02)

### TC-FE-04 - Renderizacao completa do formulario duplex

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-04 |
| **Cenario** | CN-FE-04 |
| **Massa** | MT-FE-MOCK-LIVRO-DUPLEX |
| **Prioridade** | Critica |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('TC-FE-04: deve renderizar formulario para livro duplex', async () => {
  server.use(
    rest.get('/api/livros/:id', (req, res, ctx) => {
      return res(
        ctx.json({
          id: 'livro-duplex',
          paginacao: 'DUPLEX',
          proxima_pagina: { numero: 5, lado: 'FRENTE', folha: 3 }
        })
      );
    })
  );

  render(<FormularioUploadPagina livroId="livro-duplex" />);

  expect(await screen.findByLabelText(/Frente/i)).toBeInTheDocument();
  expect(screen.getByLabelText(/Verso/i)).toBeInTheDocument();
  expect(screen.getByLabelText(/Frente/i)).toBeChecked();
  expect(screen.getByText(/Proxima pagina esperada: Frente \(pag 5\)/i)).toBeInTheDocument();
  expect(screen.getByLabelText(/Verso em branco/i)).toBeInTheDocument();
});
```

---

### TC-FE-05 - Upload de verso completando folha

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-05 |
| **Cenario** | CN-FE-05 |
| **Massa** | MT-FE-MOCK-UPLOAD-VERSO |
| **Prioridade** | Alta |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('TC-FE-05: deve inserir verso e completar folha', async () => {
  const user = userEvent.setup();

  server.use(
    rest.post('/api/paginas', async (req, res, ctx) => {
      const body = await req.json();
      expect(body.lado).toBe('VERSO');

      return res(
        ctx.status(201),
        ctx.json({
          numero_pagina: 6,
          numero_folha: 3,
          lado: 'VERSO',
          estado_folha: 'COMPLETA'
        })
      );
    })
  );

  render(<FormularioUploadPagina livroId="livro-duplex" />);

  // Selecionar verso
  const radioVerso = await screen.findByLabelText(/Verso/i);
  await user.click(radioVerso);

  // Upload
  const file = new File(['dummy'], 'verso.jpg', { type: 'image/jpeg' });
  await user.upload(screen.getByLabelText(/Selecione a imagem/i), file);

  await user.click(screen.getByRole('button', { name: /Inserir Pagina/i }));

  await waitFor(() => {
    expect(screen.getByText(/Verso inserido - Folha 3 completa/i)).toBeInTheDocument();
  });
});
```

---

### TC-FE-06 - Marcar verso como em branco

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-06 |
| **Cenario** | CN-FE-06 |
| **Massa** | MT-FE-MOCK-VERSO-BRANCO |
| **Prioridade** | Alta |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('TC-FE-06: deve marcar verso como em branco', async () => {
  const user = userEvent.setup();

  render(<FormularioUploadPagina livroId="livro-duplex" />);

  // Selecionar verso
  await user.click(await screen.findByLabelText(/Verso/i));

  // Marcar como branco
  const checkboxBranco = screen.getByLabelText(/Verso em branco/i);
  await user.click(checkboxBranco);

  expect(screen.getByLabelText(/Selecione a imagem/i)).toBeDisabled();
  expect(screen.getByText(/Verso sera marcado como em branco/i)).toBeInTheDocument();
  expect(screen.getByRole('button', { name: /Marcar como Branco/i })).toBeInTheDocument();
});
```

---

### TC-FE-07 - Indicador visual de folha parcial

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-07 |
| **Cenario** | CN-FE-07 |
| **Massa** | MT-FE-MOCK-FOLHA-PARCIAL |
| **Prioridade** | Media |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('TC-FE-07: deve exibir badge PARCIAL para folha incompleta', async () => {
  server.use(
    rest.get('/api/paginas', (req, res, ctx) => {
      return res(
        ctx.json({
          items: [
            { numero_folha: 5, frente: true, verso: false, estado: 'PARCIAL' }
          ]
        })
      );
    })
  );

  render(<ListagemPaginas livroId="livro-duplex" />);

  const badge = await screen.findByText('PARCIAL');
  expect(badge).toHaveClass('badge-warning');

  const link = screen.getByText(/Inserir verso/i);
  expect(link).toBeInTheDocument();
});
```

---

## Testes de Relatorio de Integridade (UC03)

### TC-FE-08 - Exibicao de relatorio com lacunas

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-08 |
| **Cenario** | CN-FE-08 |
| **Massa** | MT-FE-MOCK-RELATORIO-LACUNAS |
| **Prioridade** | Critica |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('TC-FE-08: deve exibir relatorio de integridade com lacunas', async () => {
  const user = userEvent.setup();

  server.use(
    rest.get('/api/livros/:id/verificar-integridade', (req, res, ctx) => {
      return res(
        ctx.json({
          status: 'INCONSISTENCIAS',
          lacunas: [
            { tipo: 'PAGINA_FALTANTE', numero: 4, severidade: 'ALTA' },
            { tipo: 'VERSO_FALTANTE', numero: 10, folha: 5, severidade: 'MEDIA' }
          ]
        })
      );
    })
  );

  render(<DetalhesLivro livroId="livro-id" />);

  await user.click(screen.getByRole('button', { name: /Verificar Integridade/i }));

  expect(await screen.findByText(/Relatorio de Integridade/i)).toBeInTheDocument();
  expect(screen.getByText(/INCONSISTENCIAS ENCONTRADAS/i)).toBeInTheDocument();
  expect(screen.getByText(/Pagina 4/i)).toBeInTheDocument();
  expect(screen.getByText(/PAGINA_FALTANTE/i)).toBeInTheDocument();

  const badgeAlta = screen.getByText(/ALTA/i);
  expect(badgeAlta).toHaveClass('badge-danger');
});
```

---

### TC-FE-09 - Visualizacao de lacuna na timeline

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-09 |
| **Cenario** | CN-FE-09 |
| **Massa** | MT-FE-MOCK-TIMELINE-LACUNA |
| **Prioridade** | Alta |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('TC-FE-09: deve exibir card vazio para lacuna na timeline', async () => {
  server.use(
    rest.get('/api/paginas', (req, res, ctx) => {
      return res(
        ctx.json({
          items: [
            { numero_pagina: 1, imagem_url: '/page-1.jpg' },
            { numero_pagina: 2, imagem_url: '/page-2.jpg' },
            { numero_pagina: 4, imagem_url: '/page-4.jpg' }
          ],
          lacunas: [{ numero_pagina: 3 }]
        })
      );
    })
  );

  render(<TimelinePaginas livroId="livro-id" />);

  const cards = await screen.findAllByTestId('page-card');
  expect(cards).toHaveLength(4);

  const lacunaCard = screen.getByTestId('lacuna-card-3');
  expect(lacunaCard).toHaveClass('border-dashed', 'border-red-500');
  expect(screen.getByText(/Pagina 3 faltante/i)).toBeInTheDocument();
  expect(screen.getByRole('button', { name: /Inserir Pagina Faltante/i })).toBeInTheDocument();
});
```

---

### TC-FE-10 - Filtro de integridade na listagem

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-10 |
| **Cenario** | CN-FE-10 |
| **Massa** | MT-FE-MOCK-LISTA-INCONSISTENCIAS |
| **Prioridade** | Media |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('TC-FE-10: deve filtrar livros com inconsistencias', async () => {
  const user = userEvent.setup();

  server.use(
    rest.get('/api/livros', (req, res, ctx) => {
      const temLacunas = req.url.searchParams.get('tem_lacunas');

      if (temLacunas === 'true') {
        return res(
          ctx.json({
            items: [
              { id: '1', numero: 5, inconsistencias_count: 3 }
            ]
          })
        );
      }

      return res(ctx.json({ items: [] }));
    })
  );

  render(<ListagemLivros />);

  await user.click(await screen.findByLabelText(/Com Inconsistencias/i));

  await waitFor(() => {
    expect(screen.getByText(/3 inconsistencias/i)).toBeInTheDocument();
  });
});
```

---

## Testes de Correcao de Lacunas (UC04)

### TC-FE-11 - Wizard de correcao completo

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-11 |
| **Cenario** | CN-FE-16, CN-FE-17 |
| **Massa** | MT-FE-MOCK-CORRECAO |
| **Prioridade** | Alta |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('TC-FE-11: deve abrir wizard e corrigir lacuna', async () => {
  const user = userEvent.setup();

  server.use(
    rest.post('/api/paginas', (req, res, ctx) => {
      return res(
        ctx.status(201),
        ctx.json({ id: 'new-page', numero_pagina: 15 })
      );
    })
  );

  render(<TimelinePaginas livroId="livro-id" />);

  // Click em "Corrigir" no card de lacuna
  await user.click(await screen.findByRole('button', { name: /Corrigir/i }));

  // Verificar wizard
  expect(screen.getByText(/Correcao de Paginacao/i)).toBeInTheDocument();
  expect(screen.getByLabelText(/Inserir imagem da pagina/i)).toBeInTheDocument();
  expect(screen.getByLabelText(/Marcar como em branco/i)).toBeInTheDocument();

  // Selecionar opcao "Inserir"
  await user.click(screen.getByLabelText(/Inserir imagem da pagina/i));

  // Preencher justificativa
  const justificativa = screen.getByLabelText(/Justificativa/i);
  await user.type(justificativa, 'Pagina encontrada no arquivo fisico');

  // Upload imagem
  const file = new File(['dummy'], 'page-15.jpg', { type: 'image/jpeg' });
  await user.upload(screen.getByLabelText(/Selecione a imagem/i), file);

  // Aplicar correcao
  await user.click(screen.getByRole('button', { name: /Aplicar Correcao/i }));

  await waitFor(() => {
    expect(screen.getByText(/Pagina 15 inserida - lacuna resolvida/i)).toBeInTheDocument();
  });
});
```

---

### TC-FE-12 - Validacao de justificativa obrigatoria

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-12 |
| **Cenario** | CN-FE-18 |
| **Massa** | N/A |
| **Prioridade** | Alta |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('TC-FE-12: deve exigir justificativa para correcao', async () => {
  const user = userEvent.setup();

  render(<WizardCorrecaoPaginacao lacuna={{ numero: 15 }} />);

  const submitButton = screen.getByRole('button', { name: /Aplicar Correcao/i });
  expect(submitButton).toBeDisabled();

  const justificativa = screen.getByLabelText(/Justificativa/i);
  await user.type(justificativa, 'J'); // Apenas 1 caractere
  await user.clear(justificativa); // Limpar

  await user.click(submitButton);

  expect(screen.getByText(/Justificativa obrigatoria/i)).toBeInTheDocument();
  expect(justificativa).toHaveClass('border-red-500');
});
```

---

## Testes de Tratamento de Erros

### TC-FE-13 - Erro ao tentar inserir verso em livro simplex

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-13 |
| **Cenario** | CN-FE-11 |
| **Massa** | MT-FE-MOCK-ERRO-VERSO-SIMPLEX |
| **Prioridade** | Critica |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('TC-FE-13: deve exibir erro ao tentar marcar verso em simplex', async () => {
  server.use(
    rest.post('/api/paginas', (req, res, ctx) => {
      return res(
        ctx.status(400),
        ctx.json({ message: 'Livro simplex nao aceita verso' })
      );
    })
  );

  const user = userEvent.setup();
  render(<FormularioUploadPagina livroId="livro-simplex" />);

  // Simular erro (se toggle verso estivesse disponivel)
  const file = new File(['dummy'], 'page.jpg', { type: 'image/jpeg' });
  await user.upload(screen.getByLabelText(/Selecione a imagem/i), file);
  await user.click(screen.getByRole('button', { name: /Inserir Pagina/i }));

  await waitFor(() => {
    expect(screen.getByText(/Livro simplex nao aceita verso/i)).toBeInTheDocument();
  });
});
```

---

### TC-FE-14 - Erro de numero de pagina duplicado

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-14 |
| **Cenario** | CN-FE-12 |
| **Massa** | MT-FE-MOCK-ERRO-DUPLICADO |
| **Prioridade** | Critica |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('TC-FE-14: deve exibir modal de confirmacao para pagina duplicada', async () => {
  const user = userEvent.setup();

  server.use(
    rest.post('/api/paginas', (req, res, ctx) => {
      return res(
        ctx.status(409),
        ctx.json({ message: 'Numero de pagina ja existe' })
      );
    })
  );

  render(<FormularioUploadPagina livroId="livro-id" />);

  const file = new File(['dummy'], 'page.jpg', { type: 'image/jpeg' });
  await user.upload(screen.getByLabelText(/Selecione a imagem/i), file);
  await user.click(screen.getByRole('button', { name: /Inserir Pagina/i }));

  expect(await screen.findByText(/Pagina \d+ ja existe/i)).toBeInTheDocument();
  expect(screen.getByRole('button', { name: /Sobrescrever/i })).toBeInTheDocument();
  expect(screen.getByRole('button', { name: /Cancelar/i })).toBeInTheDocument();
});
```

---

### TC-FE-15 - Erro ao tentar inserir verso sem frente

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-15 |
| **Cenario** | CN-FE-13 |
| **Massa** | MT-FE-MOCK-ERRO-VERSO-SEM-FRENTE |
| **Prioridade** | Critica |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('TC-FE-15: deve exibir erro ao tentar inserir verso sem frente', async () => {
  const user = userEvent.setup();

  server.use(
    rest.post('/api/paginas', (req, res, ctx) => {
      return res(
        ctx.status(400),
        ctx.json({ message: 'Insira a frente primeiro' })
      );
    })
  );

  render(<FormularioUploadPagina livroId="livro-duplex" />);

  await user.click(await screen.findByLabelText(/Verso/i));

  const file = new File(['dummy'], 'verso.jpg', { type: 'image/jpeg' });
  await user.upload(screen.getByLabelText(/Selecione a imagem/i), file);
  await user.click(screen.getByRole('button', { name: /Inserir Pagina/i }));

  expect(await screen.findByText(/Insira a frente primeiro/i)).toBeInTheDocument();
});
```

---

## Testes de Acessibilidade

### TC-FE-16 - Navegacao por teclado no formulario

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-16 |
| **Cenario** | CN-FE-23 |
| **Massa** | N/A |
| **Prioridade** | Media |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('TC-FE-16: deve permitir navegacao completa por teclado', async () => {
  const user = userEvent.setup();

  render(<FormularioUploadPagina livroId="livro-duplex" />);

  // Tab para campo de upload
  await user.tab();
  expect(screen.getByLabelText(/Selecione a imagem/i)).toHaveFocus();

  // Tab para radio frente
  await user.tab();
  expect(screen.getByLabelText(/Frente/i)).toHaveFocus();

  // Tab para radio verso
  await user.tab();
  expect(screen.getByLabelText(/Verso/i)).toHaveFocus();

  // Tab para checkbox verso em branco
  await user.tab();
  expect(screen.getByLabelText(/Verso em branco/i)).toHaveFocus();
});
```

---

### TC-FE-17 - Atributos ARIA no relatorio

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-17 |
| **Cenario** | CN-FE-24 |
| **Massa** | MT-FE-MOCK-RELATORIO-LACUNAS |
| **Prioridade** | Media |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { axe, toHaveNoViolations } from 'jest-axe';
expect.extend(toHaveNoViolations);

it('TC-FE-17: deve ter atributos ARIA corretos no relatorio', async () => {
  server.use(
    rest.get('/api/livros/:id/verificar-integridade', (req, res, ctx) => {
      return res(
        ctx.json({
          status: 'INCONSISTENCIAS',
          lacunas: [{ tipo: 'PAGINA_FALTANTE', numero: 4, severidade: 'ALTA' }]
        })
      );
    })
  );

  const { container } = render(<RelatorioIntegridade livroId="livro-id" />);

  await screen.findByText(/Relatorio de Integridade/i);

  const results = await axe(container);
  expect(results).toHaveNoViolations();

  // Verificar atributos especificos
  const lista = screen.getByRole('list');
  expect(lista).toHaveAttribute('aria-label', 'Lista de lacunas');

  const badge = screen.getByText('ALTA');
  expect(badge).toHaveAttribute('aria-label');
});
```

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | UC | Framework |
|---------------|---------|-------|-----|-----------|
| TC-FE-01 | CN-FE-01 | MT-FE-MOCK-LIVRO-SIMPLEX | UC01 | Jest + RTL + MSW |
| TC-FE-02 | CN-FE-02 | MT-FE-MOCK-UPLOAD-SUCCESS | UC01 | Jest + userEvent + MSW |
| TC-FE-03 | CN-FE-03 | N/A | UC01 | Jest + RTL |
| TC-FE-04 | CN-FE-04 | MT-FE-MOCK-LIVRO-DUPLEX | UC02 | Jest + RTL + MSW |
| TC-FE-05 | CN-FE-05 | MT-FE-MOCK-UPLOAD-VERSO | UC02 | Jest + userEvent + MSW |
| TC-FE-06 | CN-FE-06 | MT-FE-MOCK-VERSO-BRANCO | UC02 | Jest + userEvent |
| TC-FE-07 | CN-FE-07 | MT-FE-MOCK-FOLHA-PARCIAL | UC02 | Jest + RTL + MSW |
| TC-FE-08 | CN-FE-08 | MT-FE-MOCK-RELATORIO-LACUNAS | UC03 | Jest + userEvent + MSW |
| TC-FE-09 | CN-FE-09 | MT-FE-MOCK-TIMELINE-LACUNA | UC03 | Jest + RTL + MSW |
| TC-FE-10 | CN-FE-10 | MT-FE-MOCK-LISTA-INCONSISTENCIAS | UC03 | Jest + userEvent + MSW |
| TC-FE-11 | CN-FE-16, CN-FE-17 | MT-FE-MOCK-CORRECAO | UC04 | Jest + userEvent + MSW |
| TC-FE-12 | CN-FE-18 | N/A | UC04 | Jest + userEvent |
| TC-FE-13 | CN-FE-11 | MT-FE-MOCK-ERRO-VERSO-SIMPLEX | UC01 | Jest + userEvent + MSW |
| TC-FE-14 | CN-FE-12 | MT-FE-MOCK-ERRO-DUPLICADO | UC01 | Jest + userEvent + MSW |
| TC-FE-15 | CN-FE-13 | MT-FE-MOCK-ERRO-VERSO-SEM-FRENTE | UC02 | Jest + userEvent + MSW |
| TC-FE-16 | CN-FE-23 | N/A | UC01, UC02 | Jest + userEvent |
| TC-FE-17 | CN-FE-24 | MT-FE-MOCK-RELATORIO-LACUNAS | UC03 | Jest + jest-axe |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
