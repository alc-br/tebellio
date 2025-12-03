# Casos de Teste Frontend - RF016

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF016 - Controle de Paginacao (Frente/Verso)
**CN Relacionado:** CN-RF016-Frontend
**MT Relacionado:** MT-RF016-Frontend
**Tipo:** Frontend (Componentes/UI)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Formulario de Modo | 3 | TC-FE-01 a TC-FE-03 |
| Upload com Face | 8 | TC-FE-04 a TC-FE-11 |
| Grid de Paginas | 6 | TC-FE-12 a TC-FE-17 |
| Drag and Drop | 3 | TC-FE-18 a TC-FE-20 |
| Acessibilidade | 2 | TC-FE-21 a TC-FE-22 |
| **TOTAL** | **22** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 22 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Principio de Teste Frontend

> **API sempre MOCKADA com MSW.** Testamos COMO a interface REAGE.

---

## Testes de Formulario de Modo (UC01)

### TC-FE-01 - Renderizar opcoes de modo de paginacao

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-01 |
| **Cenario** | CN-FE-01 |
| **Massa** | N/A |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Framework** | Jest + React Testing Library |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { render, screen } from '@testing-library/react';
import { LivroForm } from './LivroForm';

describe('LivroForm - Modo Paginacao', () => {
  it('deve renderizar opcoes de modo de paginacao', () => {
    render(<LivroForm />);

    expect(screen.getByLabelText(/simplex/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/duplex/i)).toBeInTheDocument();
    expect(screen.getByText(/1 folha = 1 pagina/i)).toBeInTheDocument();
  });
});
```

#### Criterios de Aprovacao
- [ ] Opcoes SIMPLEX e DUPLEX visiveis
- [ ] Texto explicativo presente
- [ ] Radio buttons funcionando

---

### TC-FE-02 - Exibir explicacao ao selecionar DUPLEX

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-02 |
| **Cenario** | CN-FE-03 |
| **Massa** | N/A |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
describe('LivroForm - Explicacao DUPLEX', () => {
  it('deve mostrar explicacao ao selecionar DUPLEX', async () => {
    const user = userEvent.setup();
    render(<LivroForm />);

    await user.click(screen.getByLabelText(/duplex/i));

    expect(screen.getByText(/1 folha = 2 paginas/i)).toBeInTheDocument();
    expect(screen.getByText(/frente e verso/i)).toBeInTheDocument();
  });
});
```

---

## Testes de Upload com Face (UC02)

### TC-FE-04 - Exibir campo Face para livro DUPLEX

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-04 |
| **Cenario** | CN-FE-04 |
| **Massa** | MT-FE-LIVRO-DUPLEX |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { UploadPaginaForm } from './UploadPaginaForm';

const mockLivroDuplex = {
  id: 'livro-1',
  modo_paginacao: 'DUPLEX'
};

describe('UploadPaginaForm - DUPLEX', () => {
  it('deve exibir campo Face para livro DUPLEX', () => {
    render(<UploadPaginaForm livro={mockLivroDuplex} />);

    expect(screen.getByLabelText(/frente/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/verso/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/folha/i)).toBeInTheDocument();
  });
});
```

---

### TC-FE-05 - Ocultar campo Face para livro SIMPLEX

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-05 |
| **Cenario** | CN-FE-05 |
| **Massa** | MT-FE-LIVRO-SIMPLEX |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
const mockLivroSimplex = {
  id: 'livro-1',
  modo_paginacao: 'SIMPLEX'
};

describe('UploadPaginaForm - SIMPLEX', () => {
  it('nao deve exibir campo Face para SIMPLEX', () => {
    render(<UploadPaginaForm livro={mockLivroSimplex} />);

    expect(screen.queryByLabelText(/frente/i)).not.toBeInTheDocument();
    expect(screen.queryByLabelText(/verso/i)).not.toBeInTheDocument();
    expect(screen.getByLabelText(/folha/i)).toBeInTheDocument();
  });
});
```

---

### TC-FE-06 - Calcular numero de pagina automaticamente

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-06 |
| **Cenario** | CN-FE-06 |
| **Massa** | MT-FE-LIVRO-DUPLEX |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
describe('UploadPaginaForm - Calculo Pagina', () => {
  it('deve calcular numero da pagina (folha 15, FRENTE)', async () => {
    const user = userEvent.setup();
    render(<UploadPaginaForm livro={mockLivroDuplex} />);

    await user.type(screen.getByLabelText(/folha/i), '15');
    await user.click(screen.getByLabelText(/frente/i));

    expect(screen.getByText(/pagina 29/i)).toBeInTheDocument();
  });

  it('deve calcular numero da pagina (folha 15, VERSO)', async () => {
    const user = userEvent.setup();
    render(<UploadPaginaForm livro={mockLivroDuplex} />);

    await user.type(screen.getByLabelText(/folha/i), '15');
    await user.click(screen.getByLabelText(/verso/i));

    expect(screen.getByText(/pagina 30/i)).toBeInTheDocument();
  });
});
```

---

### TC-FE-07 - Preview de imagem antes do upload

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-07 |
| **Cenario** | CN-FE-07 |
| **Massa** | MT-FE-FILE-IMG |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
describe('UploadPaginaForm - Preview', () => {
  it('deve mostrar preview da imagem selecionada', async () => {
    const user = userEvent.setup();
    const file = new File(['image'], 'pagina.jpg', { type: 'image/jpeg' });

    render(<UploadPaginaForm livro={mockLivroDuplex} />);

    const input = screen.getByLabelText(/selecionar arquivo/i);
    await user.upload(input, file);

    expect(screen.getByAltText(/preview/i)).toBeInTheDocument();
    expect(screen.getByText(/pagina.jpg/i)).toBeInTheDocument();
  });
});
```

---

### TC-FE-08 - Exibir erro para face nao selecionada

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-08 |
| **Cenario** | CN-FE-11 |
| **Massa** | MT-FE-LIVRO-DUPLEX |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
describe('UploadPaginaForm - Validacao Face', () => {
  it('deve mostrar erro se Face nao selecionada em DUPLEX', async () => {
    const user = userEvent.setup();
    render(<UploadPaginaForm livro={mockLivroDuplex} />);

    // Preencher folha mas nao selecionar face
    await user.type(screen.getByLabelText(/folha/i), '1');
    await user.click(screen.getByRole('button', { name: /enviar/i }));

    expect(screen.getByText(/selecione frente ou verso/i)).toBeInTheDocument();
  });
});
```

---

### TC-FE-09 - Exibir erro de API: VERSO sem FRENTE

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-09 |
| **Cenario** | CN-FE-13 |
| **Massa** | MT-FE-MOCK-400-VERSO |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Framework** | Jest + MSW |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { rest } from 'msw';
import { setupServer } from 'msw/node';

const server = setupServer(
  rest.post('/api/livros/:id/paginas', (req, res, ctx) => {
    return res(
      ctx.status(400),
      ctx.json({ error: 'bad_request', message: 'Insira a frente primeiro' })
    );
  })
);

beforeAll(() => server.listen());
afterEach(() => server.resetHandlers());
afterAll(() => server.close());

describe('UploadPaginaForm - Erro API', () => {
  it('deve exibir erro VERSO sem FRENTE', async () => {
    const user = userEvent.setup();
    const file = new File(['img'], 'test.jpg', { type: 'image/jpeg' });

    render(<UploadPaginaForm livro={mockLivroDuplex} />);

    await user.type(screen.getByLabelText(/folha/i), '1');
    await user.click(screen.getByLabelText(/verso/i));
    await user.upload(screen.getByLabelText(/arquivo/i), file);
    await user.click(screen.getByRole('button', { name: /enviar/i }));

    await waitFor(() => {
      expect(screen.getByRole('alert')).toHaveTextContent('Insira a frente primeiro');
    });
  });
});
```

---

### TC-FE-10 - Indicador de progresso de upload

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-10 |
| **Cenario** | CN-FE-08 |
| **Massa** | MT-FE-MOCK-UPLOAD-PROGRESS |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Criterios de Aprovacao
- [ ] Barra de progresso visivel
- [ ] Percentual exibido
- [ ] Spinner durante processamento

---

### TC-FE-11 - Validacao de tipo de arquivo

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-11 |
| **Cenario** | CN-FE-16 |
| **Massa** | MT-FE-FILE-INVALID |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
describe('UploadPaginaForm - Validacao Arquivo', () => {
  it('deve rejeitar tipo de arquivo invalido', async () => {
    const user = userEvent.setup();
    const file = new File(['exe'], 'malware.exe', { type: 'application/x-msdownload' });

    render(<UploadPaginaForm livro={mockLivroDuplex} />);

    const input = screen.getByLabelText(/arquivo/i);
    await user.upload(input, file);

    expect(screen.getByText(/apenas imagens/i)).toBeInTheDocument();
  });
});
```

---

## Testes de Grid de Paginas (UC05)

### TC-FE-12 - Exibir grid de paginas SIMPLEX

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-12 |
| **Cenario** | CN-FE-09 |
| **Massa** | MT-FE-PAGINAS-SIMPLEX |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { PaginasGrid } from './PaginasGrid';

const mockPaginasSimplex = [
  { id: '1', numero_pagina: 1, folha: 1, face: null },
  { id: '2', numero_pagina: 2, folha: 2, face: null },
  { id: '3', numero_pagina: 3, folha: 3, face: null },
];

describe('PaginasGrid - SIMPLEX', () => {
  it('deve exibir 3 cards de pagina', () => {
    render(<PaginasGrid paginas={mockPaginasSimplex} modo="SIMPLEX" />);

    expect(screen.getByText(/pagina 1/i)).toBeInTheDocument();
    expect(screen.getByText(/pagina 2/i)).toBeInTheDocument();
    expect(screen.getByText(/pagina 3/i)).toBeInTheDocument();
  });
});
```

---

### TC-FE-13 - Exibir grid de paginas DUPLEX (agrupado)

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-13 |
| **Cenario** | CN-FE-10 |
| **Massa** | MT-FE-PAGINAS-DUPLEX |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
const mockFolhas = [
  {
    folha: 1,
    frente: { numero_pagina: 1, arquivo_url: '/p1.jpg' },
    verso: { numero_pagina: 2, arquivo_url: '/p2.jpg' }
  },
  {
    folha: 2,
    frente: { numero_pagina: 3, arquivo_url: '/p3.jpg' },
    verso: { numero_pagina: 4, arquivo_url: '/p4.jpg' }
  }
];

describe('PaginasGrid - DUPLEX', () => {
  it('deve exibir folhas agrupadas com frente e verso', () => {
    render(<PaginasGrid folhas={mockFolhas} modo="DUPLEX" />);

    expect(screen.getByText(/folha 1/i)).toBeInTheDocument();
    expect(screen.getByText(/frente.*1/i)).toBeInTheDocument();
    expect(screen.getByText(/verso.*2/i)).toBeInTheDocument();
  });
});
```

---

### TC-FE-14 - Estado de loading ao carregar paginas

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-14 |
| **Cenario** | CN-FE-18 |
| **Massa** | MT-FE-MOCK-LOADING |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

---

## Testes de Drag and Drop (UC05)

### TC-FE-18 - Reordenar paginas via drag and drop

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-18 |
| **Cenario** | CN-FE-19 |
| **Massa** | MT-FE-PAGINAS-SIMPLEX |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Framework** | Jest + dnd-kit |
| **Status** | Pendente |

---

### TC-FE-19 - Confirmar nova ordem de paginas

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-19 |
| **Cenario** | CN-FE-20 |
| **Massa** | MT-FE-MOCK-REORDER |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

---

### TC-FE-20 - Marcar verso em branco via UI

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-20 |
| **Cenario** | CN-FE-23 |
| **Massa** | MT-FE-FOLHA-PARCIAL |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

---

## Testes de Acessibilidade

### TC-FE-21 - Navegacao por teclado

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-21 |
| **Cenario** | CN-FE-24 |
| **Massa** | N/A |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

---

### TC-FE-22 - Atributos ARIA corretos

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-22 |
| **Cenario** | CN-FE-25 |
| **Massa** | N/A |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Framework** | jest-axe |
| **Status** | Pendente |

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | UC |
|---------------|---------|-------|-----|
| TC-FE-01 | CN-FE-01 | N/A | UC01 |
| TC-FE-04 | CN-FE-04 | MT-FE-LIVRO-DUPLEX | UC02 |
| TC-FE-08 | CN-FE-11 | MT-FE-LIVRO-DUPLEX | UC02 |
| TC-FE-09 | CN-FE-13 | MT-FE-MOCK-400-VERSO | UC02 |
| TC-FE-12 | CN-FE-09 | MT-FE-PAGINAS-SIMPLEX | UC05 |
| TC-FE-18 | CN-FE-19 | MT-FE-PAGINAS-SIMPLEX | UC05 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
