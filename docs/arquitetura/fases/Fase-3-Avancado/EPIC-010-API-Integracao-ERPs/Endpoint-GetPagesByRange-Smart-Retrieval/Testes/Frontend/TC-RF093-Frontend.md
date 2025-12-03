# Casos de Teste Frontend - RF093

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF093 - Endpoint GetPagesByRange (Smart Retrieval)
**CN Relacionado:** CN-RF093-Frontend
**MT Relacionado:** MT-RF093-Frontend
**Tipo:** Frontend (Componentes/UI)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Renderizacao | 5 | TC-FE-01 a TC-FE-05 |
| Interacoes | 6 | TC-FE-06 a TC-FE-11 |
| Estados de Erro | 4 | TC-FE-12 a TC-FE-15 |
| Acessibilidade | 3 | TC-FE-16 a TC-FE-18 |
| **TOTAL** | **18** | - |

---

## Testes de Renderizacao

### TC-FE-01 - Renderizar componente principal

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-01 |
| **Cenario** | CN-FE-01 |
| **Massa** | MT-MSW-01, MT-PROPS-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { render, screen, waitFor } from '@testing-library/react';
import { server } from './mocks/server';
import { handlers } from './mocks/RF093.handlers';
import { ComponentePrincipal } from './ComponentePrincipal';

describe('Endpoint GetPagesByRange (Smart Retrieval) - Renderizacao', () => {
  beforeAll(() => server.listen());
  afterEach(() => server.resetHandlers());
  afterAll(() => server.close());

  it('TC-FE-01: deve renderizar componente com sucesso', async () => {
    // Arrange
    server.use(...handlers);

    // Act
    render(<ComponentePrincipal {...defaultProps} />);

    // Assert
    await waitFor(() => {
      expect(screen.getByText('Elemento Principal')).toBeInTheDocument();
    });

    expect(screen.queryByTestId('loading-spinner')).not.toBeInTheDocument();
  });
});
```

#### Criterios de Aprovacao
- [ ] Componente renderiza sem erros
- [ ] Elementos principais visiveis
- [ ] MSW intercepta requisicao
- [ ] Loading state funciona

---

## Testes de Interacoes

### TC-FE-06 - Interacao com botao principal

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-06 |
| **Cenario** | CN-FE-03 |
| **Massa** | MT-MSW-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';

it('TC-FE-06: deve processar click no botao', async () => {
  const user = userEvent.setup();
  const onSuccess = jest.fn();

  render(<ComponentePrincipal onSuccess={onSuccess} />);

  const botao = screen.getByRole('button', { name: /executar acao/i });
  await user.click(botao);

  await waitFor(() => {
    expect(onSuccess).toHaveBeenCalledTimes(1);
  });
});
```

#### Criterios de Aprovacao
- [ ] Click processado
- [ ] Callback executado
- [ ] UI atualizada

---

## Testes de Estados de Erro

### TC-FE-12 - Exibir erro da API

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-12 |
| **Cenario** | CN-FE-09 |
| **Massa** | MT-MSW-02 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('TC-FE-12: deve exibir mensagem de erro', async () => {
  server.use(...errorHandlers);

  render(<ComponentePrincipal />);

  await waitFor(() => {
    expect(screen.getByText(/dados invalidos/i)).toBeInTheDocument();
  });

  expect(screen.getByRole('alert')).toBeInTheDocument();
});
```

#### Criterios de Aprovacao
- [ ] Mensagem de erro exibida
- [ ] Toast/Modal aparece
- [ ] Estado revertido

---

## Testes de Acessibilidade

### TC-FE-16 - Validar acessibilidade com axe

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-16 |
| **Cenario** | CN-FE-20 |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { axe, toHaveNoViolations } from 'jest-axe';

expect.extend(toHaveNoViolations);

it('TC-FE-16: deve passar no teste de acessibilidade', async () => {
  const { container } = render(<ComponentePrincipal />);

  const results = await axe(container);

  expect(results).toHaveNoViolations();
});
```

#### Criterios de Aprovacao
- [ ] Sem violacoes de acessibilidade
- [ ] ARIA attributes corretos
- [ ] Contraste adequado

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial - Script automatizado |
