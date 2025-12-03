# Casos de Teste Frontend - RF052

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF052 - Relatorios de Atividade
**CN Relacionado:** CN-RF052-Frontend
**MT Relacionado:** MT-RF052-Frontend
**Tipo:** Frontend (Componentes/UI)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Componente Configuracao | 6 | TC-FE-01 a TC-FE-06 |
| Componente Geracao | 7 | TC-FE-07 a TC-FE-13 |
| Dashboard | 5 | TC-FE-14 a TC-FE-18 |
| Tratamento de Erros | 4 | TC-FE-19 a TC-FE-22 |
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

> **API sempre MOCKADA com MSW.** Frontend nao testa regras de negocio do backend.
> Testamos COMO a interface REAGE a diferentes respostas.

---

## Testes do Componente de Configuracao (UC01)

### TC-FE-01 - Renderizacao inicial do formulario de configuracao

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-01 |
| **Cenario** | CN-FE-01 |
| **Massa** | N/A |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Framework** | Jest + React Testing Library |
| **Status** | Pendente |

#### Pre-condicoes
- Componente RelatorioConfigForm disponivel

#### Codigo de Teste

```typescript
import { render, screen } from '@testing-library/react';
import { RelatorioConfigForm } from './RelatorioConfigForm';

describe('RelatorioConfigForm', () => {
  it('TC-FE-01: deve renderizar formulario completo', () => {
    render(<RelatorioConfigForm />);

    expect(screen.getByLabelText(/tipo de relatorio/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/periodicidade/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/horario/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/formato/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/destinatarios/i)).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /salvar/i })).toBeEnabled();
  });
});
```

#### Criterios de Aprovacao
- [ ] Todos os campos visiveis
- [ ] Botao "Salvar" habilitado
- [ ] Teste executa em < 100ms

---

### TC-FE-02 - Submissao de configuracao com sucesso

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-02 |
| **Cenario** | CN-FE-03 |
| **Massa** | MT-FE-MOCK-CONFIG-SUCCESS |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Framework** | Jest + MSW |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { rest } from 'msw';
import { server } from '../mocks/server';

describe('RelatorioConfigForm - Submit', () => {
  it('TC-FE-02: deve submeter configuracao com sucesso', async () => {
    const user = userEvent.setup();

    server.use(
      rest.post('/api/relatorios/configuracoes', (req, res, ctx) => {
        return res(ctx.status(201), ctx.json({
          id: 'uuid-config-123',
          mensagem: 'Configuracao salva com sucesso'
        }));
      })
    );

    render(<RelatorioConfigForm />);

    // Preencher formulario
    await user.selectOptions(screen.getByLabelText(/tipo/i), 'ATIVIDADE_DIARIA');
    await user.selectOptions(screen.getByLabelText(/periodicidade/i), 'DIARIO');
    await user.type(screen.getByLabelText(/destinatarios/i), 'admin@cartorio.com.br{enter}');
    await user.click(screen.getByRole('button', { name: /salvar/i }));

    // Verificar feedback
    await waitFor(() => {
      expect(screen.getByRole('alert')).toHaveTextContent(/salva com sucesso/i);
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] Toast de sucesso visivel
- [ ] Formulario limpo ou redirect
- [ ] Loading state funcionando

---

### TC-FE-03 - Erro ao submeter configuracao

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-03 |
| **Cenario** | CN-FE-13 |
| **Massa** | MT-FE-MOCK-400 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Framework** | Jest + MSW |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
server.use(
  rest.post('/api/relatorios/configuracoes', (req, res, ctx) => {
    return res(ctx.status(400), ctx.json({
      error: 'validation_error',
      message: 'Email invalido: email-invalido',
      field: 'destinatarios'
    }));
  })
);

// ... resto do teste
await waitFor(() => {
  expect(screen.getByRole('alert')).toHaveTextContent(/email invalido/i);
});
```

---

## Testes do Componente de Geracao (UC02)

### TC-FE-07 - Renderizar formulario de geracao

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-07 |
| **Cenario** | CN-FE-06 |
| **Massa** | N/A |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Framework** | Jest + React Testing Library |
| **Status** | Pendente |

---

### TC-FE-08 - Estado de loading durante geracao

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-08 |
| **Cenario** | CN-FE-07 |
| **Massa** | MT-FE-MOCK-GERAR-DELAY |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Framework** | Jest + MSW |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
server.use(
  rest.post('/api/relatorios/gerar', async (req, res, ctx) => {
    await new Promise(r => setTimeout(r, 2000)); // 2s delay
    return res(ctx.json({ id: 'uuid-rel', status: 'CONCLUIDO' }));
  })
);

// ... preencher e submeter
expect(screen.getByRole('button')).toBeDisabled();
expect(screen.getByText(/gerando relatorio/i)).toBeInTheDocument();
expect(screen.getByRole('progressbar')).toBeInTheDocument();
```

---

### TC-FE-09 - Exibir preview do relatorio gerado

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-09 |
| **Cenario** | CN-FE-08 |
| **Massa** | MT-FE-MOCK-RELATORIO |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

---

### TC-FE-10 - Download de relatorio

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-10 |
| **Cenario** | CN-FE-09 |
| **Massa** | MT-FE-MOCK-RELATORIO |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

---

## Testes do Dashboard (UC03)

### TC-FE-14 - Carregar dashboard com metricas

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-14 |
| **Cenario** | CN-FE-11 |
| **Massa** | MT-FE-MOCK-DASHBOARD |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
server.use(
  rest.get('/api/relatorios/dashboard/metricas', (req, res, ctx) => {
    return res(ctx.json({
      kpis: {
        atos_hoje: { valor: 45, comparativo: '+12%' },
        usuarios_online: { valor: 3, comparativo: '=' },
        uploads_hoje: { valor: 123, comparativo: '-5%' },
        erros_24h: { valor: 2, comparativo: '-50%' }
      }
    }));
  })
);

render(<Dashboard />);

await waitFor(() => {
  expect(screen.getByText('45')).toBeInTheDocument(); // Atos
  expect(screen.getByText('+12%')).toBeInTheDocument();
  expect(screen.getByText('3')).toBeInTheDocument(); // Usuarios online
});
```

---

### TC-FE-15 - Renderizar grafico de tendencia

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-15 |
| **Cenario** | CN-FE-12 |
| **Massa** | MT-FE-MOCK-GRAFICO |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

---

## Testes de Tratamento de Erros

### TC-FE-19 - Erro 403 sem permissao

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-19 |
| **Cenario** | CN-FE-14 |
| **Massa** | MT-FE-MOCK-403 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

---

### TC-FE-20 - Relatorio sem dados (aviso)

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-20 |
| **Cenario** | CN-FE-15 |
| **Massa** | MT-FE-MOCK-EMPTY |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

---

### TC-FE-21 - Geracao em background (202)

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-21 |
| **Cenario** | CN-FE-17 |
| **Massa** | MT-FE-MOCK-202 |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | UC |
|---------------|---------|-------|-----|
| TC-FE-01 | CN-FE-01 | N/A | UC01 |
| TC-FE-02 | CN-FE-03 | MT-FE-MOCK-CONFIG-SUCCESS | UC01 |
| TC-FE-03 | CN-FE-13 | MT-FE-MOCK-400 | UC01 |
| TC-FE-08 | CN-FE-07 | MT-FE-MOCK-GERAR-DELAY | UC02 |
| TC-FE-14 | CN-FE-11 | MT-FE-MOCK-DASHBOARD | UC03 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
