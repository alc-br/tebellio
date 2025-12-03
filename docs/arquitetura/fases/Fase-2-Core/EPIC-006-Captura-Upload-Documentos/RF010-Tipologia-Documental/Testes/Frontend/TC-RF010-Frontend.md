# Casos de Teste Frontend - RF010

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF010 - Tipologia Documental
**CN Relacionado:** CN-RF010-Frontend
**MT Relacionado:** MT-RF010-Frontend
**Tipo:** Frontend (Componentes/UI)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Selecao de Tipologia | 8 | TC-FE-01 a TC-FE-08 |
| Metadados Dinamicos | 6 | TC-FE-09 a TC-FE-14 |
| Admin - CRUD Tipologias | 6 | TC-FE-15 a TC-FE-20 |
| Acessibilidade | 2 | TC-FE-21 a TC-FE-22 |
| **TOTAL** | **22** | - |

---

## Principio de Teste Frontend

> **API sempre MOCKADA com MSW.**
> Testamos COMO a interface REAGE a diferentes respostas.

---

## Testes de Selecao de Tipologia

### TC-FE-01 - Renderizar dropdown de tipologias

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-01 |
| **Cenario** | CN-FE-01 |
| **Massa** | MT-FE-MOCK-TIPOLOGIAS |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Framework** | Jest + RTL + MSW |
| **Status** | Pendente |

#### Pre-condicoes
- MSW configurado para retornar lista de tipologias

#### Codigo de Teste

```typescript
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { rest } from 'msw';
import { setupServer } from 'msw/node';
import { UploadForm } from './UploadForm';

const server = setupServer(
  rest.get('/api/tipologias', (req, res, ctx) => {
    return res(ctx.json({
      items: [
        { id: '1', codigo: 'ATO_NASCIMENTO', nome: 'Ato de Nascimento', categoria: 'ATO_LIVRO' },
        { id: '2', codigo: 'DOC_IDENTIDADE', nome: 'Documento de Identidade', categoria: 'DOCUMENTO_PASTA' }
      ]
    }));
  })
);

beforeAll(() => server.listen());
afterEach(() => server.resetHandlers());
afterAll(() => server.close());

describe('UploadForm - Tipologia Dropdown', () => {
  it('TC-FE-01: deve renderizar dropdown de tipologias', async () => {
    render(<UploadForm />);

    // Aguardar carregamento
    await screen.findByLabelText(/tipo de documento/i);

    // Verificar dropdown
    const select = screen.getByLabelText(/tipo de documento/i);
    expect(select).toBeInTheDocument();

    // Abrir dropdown
    await userEvent.click(select);

    // Verificar opcoes
    expect(screen.getByText('Ato de Nascimento')).toBeInTheDocument();
    expect(screen.getByText('Documento de Identidade')).toBeInTheDocument();
  });
});
```

#### Criterios de Aprovacao
- [ ] Dropdown renderizado
- [ ] Opcoes carregadas da API mockada
- [ ] Placeholder visivel

---

### TC-FE-02 - Exibir metadados ao selecionar tipologia

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-02 |
| **Cenario** | CN-FE-02 |
| **Massa** | MT-FE-MOCK-TIPO-METADADOS |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Framework** | Jest + RTL + MSW |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
describe('UploadForm - Metadados Dinamicos', () => {
  it('TC-FE-02: deve exibir metadados ao selecionar tipologia', async () => {
    const user = userEvent.setup();

    // Mock tipologia com metadados
    server.use(
      rest.get('/api/tipologias/:id', (req, res, ctx) => {
        return res(ctx.json({
          id: '1',
          codigo: 'ATO_NASCIMENTO',
          nome: 'Ato de Nascimento',
          metadados: [
            { campo: 'nome_nascido', tipo: 'texto', obrigatorio: true, descricao: 'Nome do Nascido' },
            { campo: 'data_nascimento', tipo: 'data', obrigatorio: true, descricao: 'Data de Nascimento' }
          ]
        }));
      })
    );

    render(<UploadForm />);

    // Selecionar tipologia
    const select = await screen.findByLabelText(/tipo de documento/i);
    await user.selectOptions(select, '1');

    // Verificar campos dinamicos apareceram
    await screen.findByLabelText(/nome do nascido/i);
    expect(screen.getByLabelText(/nome do nascido/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/data de nascimento/i)).toBeInTheDocument();

    // Verificar asterisco de obrigatorio
    expect(screen.getByText('*')).toBeInTheDocument();
  });
});
```

#### Criterios de Aprovacao
- [ ] Metadados carregados
- [ ] Campos dinamicos renderizados
- [ ] Campos obrigatorios marcados

---

### TC-FE-03 - Exibir campos de livro para ato de livro

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-03 |
| **Cenario** | CN-FE-03 |
| **Massa** | MT-FE-MOCK-ATO-LIVRO |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
describe('UploadForm - Campos de Livro', () => {
  it('TC-FE-03: deve exibir campos livro/pagina para ato de livro', async () => {
    const user = userEvent.setup();

    server.use(
      rest.get('/api/tipologias/:id', (req, res, ctx) => {
        return res(ctx.json({
          id: '1',
          categoria: 'ATO_LIVRO',
          nome: 'Ato de Nascimento'
        }));
      }),
      rest.get('/api/livros', (req, res, ctx) => {
        return res(ctx.json({
          items: [
            { id: '1', numero: 1, status: 'ABERTO' }
          ]
        }));
      })
    );

    render(<UploadForm />);

    // Selecionar ato de livro
    const select = await screen.findByLabelText(/tipo de documento/i);
    await user.selectOptions(select, '1');

    // Verificar campos de livro
    await screen.findByLabelText(/livro/i);
    expect(screen.getByLabelText(/livro/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/pagina/i)).toBeInTheDocument();
  });
});
```

#### Criterios de Aprovacao
- [ ] Campos livro/pagina aparecem
- [ ] Dropdown de livros carregado
- [ ] Validacao de categoria funciona

---

## Testes de Metadados Dinamicos

### TC-FE-09 - Renderizar campo select com opcoes

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-09 |
| **Cenario** | CN-FE-05 |
| **Massa** | MT-FE-MOCK-SELECT |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
describe('Metadados - Campo Select', () => {
  it('TC-FE-09: deve renderizar select com opcoes', async () => {
    const user = userEvent.setup();

    server.use(
      rest.get('/api/tipologias/:id', (req, res, ctx) => {
        return res(ctx.json({
          metadados: [
            {
              campo: 'estado_civil',
              tipo: 'select',
              obrigatorio: true,
              opcoes: ['Solteiro', 'Casado', 'Divorciado', 'Viuvo']
            }
          ]
        }));
      })
    );

    render(<UploadForm />);

    // Selecionar tipologia
    const tipoSelect = await screen.findByLabelText(/tipo de documento/i);
    await user.selectOptions(tipoSelect, '1');

    // Verificar campo select de estado civil
    const estadoCivilSelect = await screen.findByLabelText(/estado civil/i);
    await user.click(estadoCivilSelect);

    // Verificar opcoes
    expect(screen.getByText('Solteiro')).toBeInTheDocument();
    expect(screen.getByText('Casado')).toBeInTheDocument();
    expect(screen.getByText('Divorciado')).toBeInTheDocument();
    expect(screen.getByText('Viuvo')).toBeInTheDocument();
  });
});
```

#### Criterios de Aprovacao
- [ ] Select renderizado
- [ ] Opcoes corretas
- [ ] Placeholder visivel

---

### TC-FE-10 - Validar metadado obrigatorio vazio

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-10 |
| **Cenario** | CN-FE-12 |
| **Massa** | MT-FE-MOCK-TIPO-METADADOS |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
describe('Validacao - Metadados Obrigatorios', () => {
  it('TC-FE-10: deve exibir erro ao submeter metadado obrigatorio vazio', async () => {
    const user = userEvent.setup();

    render(<UploadForm />);

    // Selecionar tipologia com metadado obrigatorio
    const select = await screen.findByLabelText(/tipo de documento/i);
    await user.selectOptions(select, '1');

    // Campo obrigatorio aparece
    await screen.findByLabelText(/nome do nascido/i);

    // Tentar submeter sem preencher
    const submitButton = screen.getByRole('button', { name: /upload/i });
    await user.click(submitButton);

    // Verificar erro
    expect(await screen.findByText(/campo obrigatorio/i)).toBeInTheDocument();

    // Campo destacado
    const nomeField = screen.getByLabelText(/nome do nascido/i);
    expect(nomeField).toHaveAttribute('aria-invalid', 'true');
  });
});
```

#### Criterios de Aprovacao
- [ ] Validacao frontend funciona
- [ ] Mensagem de erro exibida
- [ ] Campo destacado

---

## Testes Admin - CRUD Tipologias

### TC-FE-15 - Renderizar formulario de criacao

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-15 |
| **Cenario** | CN-FE-07 |
| **Massa** | N/A |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { TipologiaForm } from './TipologiaForm';

describe('Admin - Criar Tipologia', () => {
  it('TC-FE-15: deve renderizar formulario de criacao', () => {
    render(<TipologiaForm />);

    // Verificar campos
    expect(screen.getByLabelText(/codigo/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/nome/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/categoria/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/descricao/i)).toBeInTheDocument();

    // Verificar radio buttons de categoria
    expect(screen.getByRole('radio', { name: /ato de livro/i })).toBeInTheDocument();
    expect(screen.getByRole('radio', { name: /documento de pasta/i })).toBeInTheDocument();

    // Botoes
    expect(screen.getByRole('button', { name: /salvar/i })).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /cancelar/i })).toBeInTheDocument();
  });
});
```

#### Criterios de Aprovacao
- [ ] Formulario renderizado
- [ ] Todos os campos visiveis
- [ ] Botoes presentes

---

### TC-FE-16 - Adicionar metadado dinamico

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-16 |
| **Cenario** | CN-FE-08 |
| **Massa** | N/A |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
describe('Admin - Metadados', () => {
  it('TC-FE-16: deve permitir adicionar metadado', async () => {
    const user = userEvent.setup();
    render(<TipologiaForm />);

    // Clicar em adicionar metadado
    const addButton = screen.getByRole('button', { name: /adicionar metadado/i });
    await user.click(addButton);

    // Verificar novo bloco de metadado
    expect(screen.getByLabelText(/nome do campo/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/tipo/i)).toBeInTheDocument();
    expect(screen.getByRole('checkbox', { name: /obrigatorio/i })).toBeInTheDocument();

    // Botao remover
    expect(screen.getByRole('button', { name: /remover/i })).toBeInTheDocument();
  });
});
```

#### Criterios de Aprovacao
- [ ] Metadado adicionado
- [ ] Campos visiveis
- [ ] Botao remover funciona

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | UC |
|---------------|---------|-------|-----|
| TC-FE-01 | CN-FE-01 | MT-FE-MOCK-TIPOLOGIAS | UC01, UC02 |
| TC-FE-02 | CN-FE-02 | MT-FE-MOCK-TIPO-METADADOS | UC01 |
| TC-FE-03 | CN-FE-03 | MT-FE-MOCK-ATO-LIVRO | UC01 |
| TC-FE-09 | CN-FE-05 | MT-FE-MOCK-SELECT | UC01 |
| TC-FE-10 | CN-FE-12 | MT-FE-MOCK-TIPO-METADADOS | UC01 |
| TC-FE-15 | CN-FE-07 | N/A | UC03 |
| TC-FE-16 | CN-FE-08 | N/A | UC03 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
