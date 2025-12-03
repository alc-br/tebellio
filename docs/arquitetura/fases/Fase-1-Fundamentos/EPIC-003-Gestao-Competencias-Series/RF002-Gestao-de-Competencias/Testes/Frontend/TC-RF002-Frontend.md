# Casos de Teste Frontend - RF002

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF002 - Gestao de Competencias
**CN Relacionado:** CN-RF002-Frontend
**MT Relacionado:** MT-RF002-Frontend
**Tipo:** Frontend (Componentes/UI)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Listagem | 5 | TC-FE-01 a TC-FE-05 |
| Formulario Criacao | 8 | TC-FE-06 a TC-FE-13 |
| Formulario Edicao | 4 | TC-FE-14 a TC-FE-17 |
| Modal Desativar | 3 | TC-FE-18 a TC-FE-20 |
| **TOTAL** | **20** | - |

---

## TC-FE-01 - Renderizar lista de competencias

```typescript
import { render, screen } from '@testing-library/react';
import { CompetenciasListagem } from './CompetenciasListagem';

describe('CompetenciasListagem', () => {
  it('deve renderizar lista de competencias', async () => {
    // Mock API
    server.use(
      rest.get('/api/competencias', (req, res, ctx) => {
        return res(ctx.json({
          items: [
            { id: '1', tipo: 'NOTAS', nome: 'Tabelionato', status: 'ATIVO' },
            { id: '2', tipo: 'CIVIL', nome: 'Registro Civil', status: 'ATIVO' }
          ]
        }));
      })
    );

    render(<CompetenciasListagem />);

    // Verificar cards
    expect(await screen.findByText('Tabelionato')).toBeInTheDocument();
    expect(screen.getByText('Registro Civil')).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /adicionar/i })).toBeInTheDocument();
  });
});
```

---

## TC-FE-06 - Abrir formulario de criacao

```typescript
describe('FormularioCompetencia', () => {
  it('deve abrir modal ao clicar em adicionar', async () => {
    const user = userEvent.setup();
    render(<CompetenciasPage />);

    await user.click(screen.getByRole('button', { name: /adicionar/i }));

    expect(screen.getByRole('dialog')).toBeInTheDocument();
    expect(screen.getByLabelText(/tipo/i)).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /salvar/i })).toBeInTheDocument();
  });
});
```

---

## TC-FE-07 - Campos dinamicos por tipo

```typescript
it('deve mostrar campos especificos ao selecionar tipo', async () => {
  const user = userEvent.setup();
  render(<FormularioCompetencia />);

  // Selecionar tipo NOTAS
  await user.selectOptions(screen.getByLabelText(/tipo/i), 'NOTAS');

  // Verificar campos especificos
  expect(screen.getByLabelText(/numero do tabelionato/i)).toBeInTheDocument();
  expect(screen.getByLabelText(/comarca/i)).toBeInTheDocument();
});
```

---

## TC-FE-08 - Submeter formulario com sucesso

```typescript
it('deve criar competencia com sucesso', async () => {
  const user = userEvent.setup();

  server.use(
    rest.post('/api/competencias', (req, res, ctx) => {
      return res(ctx.status(201), ctx.json({ id: 'novo-id' }));
    })
  );

  render(<FormularioCompetencia />);

  await user.selectOptions(screen.getByLabelText(/tipo/i), 'NOTAS');
  await user.type(screen.getByLabelText(/numero/i), '1o');
  await user.click(screen.getByRole('button', { name: /salvar/i }));

  // Verificar loading
  expect(screen.getByRole('button', { name: /salvando/i })).toBeDisabled();

  // Verificar sucesso
  await waitFor(() => {
    expect(screen.getByRole('alert')).toHaveTextContent(/sucesso/i);
  });
});
```

---

## TC-FE-11 - Erro: Competencia duplicada

```typescript
it('deve exibir erro para competencia duplicada', async () => {
  server.use(
    rest.post('/api/competencias', (req, res, ctx) => {
      return res(
        ctx.status(409),
        ctx.json({ message: 'Esta competencia ja existe' })
      );
    })
  );

  // ... preencher e submeter

  await waitFor(() => {
    expect(screen.getByRole('alert')).toHaveTextContent(/ja existe/i);
  });

  // Formulario permanece aberto
  expect(screen.getByRole('dialog')).toBeInTheDocument();
});
```

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
