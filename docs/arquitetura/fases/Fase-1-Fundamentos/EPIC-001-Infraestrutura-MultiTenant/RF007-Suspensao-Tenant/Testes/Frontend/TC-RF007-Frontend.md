# Casos de Teste Frontend - RF007

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF007 - Suspensao de Tenant
**CN Relacionado:** CN-RF007-Frontend
**MT Relacionado:** MT-RF007-Frontend
**Tipo:** Frontend (Jest + React Testing Library)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade |
|---------------|------------|
| Dialogo de Suspensao | 6 |
| Dialogo de Reativacao | 3 |
| Bloqueio de Login | 2 |
| **TOTAL** | **11** |

---

## TC-FE-01 - Renderizar modal de suspensao

```typescript
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { SuspendTenantModal } from './SuspendTenantModal';

describe('TC-FE-01 - Modal de Suspensao', () => {
  const mockTenant = {
    id: 'tenant-123',
    nome: 'Cartorio Teste',
    cnpj: '12.345.678/0001-01',
    status: 'ACTIVE'
  };

  it('deve renderizar modal com todos os elementos', () => {
    render(
      <SuspendTenantModal
        tenant={mockTenant}
        isOpen={true}
        onClose={jest.fn()}
        onConfirm={jest.fn()}
      />
    );

    expect(screen.getByText('Suspender Cartorio')).toBeInTheDocument();
    expect(screen.getByLabelText(/motivo/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/observa/i)).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /suspender/i })).toBeDisabled();
    expect(screen.getByRole('button', { name: /cancelar/i })).toBeEnabled();
  });

  it('deve exibir informacoes do tenant', () => {
    render(<SuspendTenantModal tenant={mockTenant} isOpen={true} />);

    expect(screen.getByText('Cartorio Teste')).toBeInTheDocument();
    expect(screen.getByText(/12\.345\.678/)).toBeInTheDocument();
  });
});
```

---

## TC-FE-02 - Selecionar motivo e habilitar botao

```typescript
describe('TC-FE-02 - Selecionar motivo', () => {
  it('deve habilitar botao ao selecionar motivo e marcar checkbox', async () => {
    const user = userEvent.setup();
    render(<SuspendTenantModal tenant={mockTenant} isOpen={true} />);

    const selectMotivo = screen.getByLabelText(/motivo/i);
    const checkbox = screen.getByRole('checkbox', { name: /confirmo/i });
    const botaoSuspender = screen.getByRole('button', { name: /suspender/i });

    // Botao inicialmente desabilitado
    expect(botaoSuspender).toBeDisabled();

    // Selecionar motivo
    await user.selectOptions(selectMotivo, 'Inadimplencia');
    expect(botaoSuspender).toBeDisabled(); // Ainda desabilitado

    // Marcar checkbox
    await user.click(checkbox);
    expect(botaoSuspender).toBeEnabled(); // Agora habilitado
  });
});
```

---

## TC-FE-03 - Motivo "Outro" requer observacao

```typescript
describe('TC-FE-03 - Motivo Outro', () => {
  it('deve tornar observacao obrigatoria ao selecionar Outro', async () => {
    const user = userEvent.setup();
    render(<SuspendTenantModal tenant={mockTenant} isOpen={true} />);

    const selectMotivo = screen.getByLabelText(/motivo/i);
    const observacoes = screen.getByLabelText(/observa/i);

    // Inicialmente opcional
    expect(observacoes).not.toBeRequired();

    // Selecionar "Outro"
    await user.selectOptions(selectMotivo, 'Outro');

    // Agora obrigatorio
    expect(observacoes).toBeRequired();
    expect(screen.getByText(/obrigat/i)).toBeInTheDocument();
  });

  it('deve validar observacao vazia com motivo Outro', async () => {
    const user = userEvent.setup();
    const mockOnConfirm = jest.fn();

    render(
      <SuspendTenantModal
        tenant={mockTenant}
        isOpen={true}
        onConfirm={mockOnConfirm}
      />
    );

    await user.selectOptions(screen.getByLabelText(/motivo/i), 'Outro');
    await user.click(screen.getByRole('checkbox', { name: /confirmo/i }));
    await user.click(screen.getByRole('button', { name: /suspender/i }));

    // Nao deve chamar onConfirm
    expect(mockOnConfirm).not.toHaveBeenCalled();
    expect(screen.getByText(/observa.*obrigat/i)).toBeInTheDocument();
  });
});
```

---

## TC-FE-04 - Estado de loading

```typescript
import { rest } from 'msw';
import { setupServer } from 'msw/node';

const server = setupServer(
  rest.post('/admin/tenants/:id/suspend', async (req, res, ctx) => {
    await new Promise(resolve => setTimeout(resolve, 1000)); // Delay
    return res(ctx.status(200), ctx.json({ status: 'SUSPENDED' }));
  })
);

beforeAll(() => server.listen());
afterEach(() => server.resetHandlers());
afterAll(() => server.close());

describe('TC-FE-04 - Loading state', () => {
  it('deve exibir loading ao submeter', async () => {
    const user = userEvent.setup();
    render(<SuspendTenantModal tenant={mockTenant} isOpen={true} />);

    await user.selectOptions(screen.getByLabelText(/motivo/i), 'Inadimplencia');
    await user.click(screen.getByRole('checkbox', { name: /confirmo/i }));

    const botao = screen.getByRole('button', { name: /suspender/i });
    await user.click(botao);

    // Verificar loading
    expect(screen.getByText(/suspendendo/i)).toBeInTheDocument();
    expect(screen.getByRole('progressbar')).toBeInTheDocument();
    expect(botao).toBeDisabled();
  });
});
```

---

## TC-FE-05 - Sucesso na suspensao

```typescript
import { toast } from 'react-toastify';

jest.mock('react-toastify');

describe('TC-FE-05 - Suspensao bem-sucedida', () => {
  it('deve exibir toast de sucesso e fechar modal', async () => {
    server.use(
      rest.post('/admin/tenants/:id/suspend', (req, res, ctx) => {
        return res(
          ctx.status(200),
          ctx.json({
            id: 'tenant-123',
            status: 'SUSPENDED',
            message: 'Tenant suspenso com sucesso'
          })
        );
      })
    );

    const mockOnClose = jest.fn();
    const user = userEvent.setup();

    render(
      <SuspendTenantModal
        tenant={mockTenant}
        isOpen={true}
        onClose={mockOnClose}
      />
    );

    await user.selectOptions(screen.getByLabelText(/motivo/i), 'Inadimplencia');
    await user.click(screen.getByRole('checkbox', { name: /confirmo/i }));
    await user.click(screen.getByRole('button', { name: /suspender/i }));

    // Aguardar resposta
    await waitFor(() => {
      expect(toast.success).toHaveBeenCalledWith(
        expect.stringContaining('sucesso')
      );
    });

    expect(mockOnClose).toHaveBeenCalled();
  });
});
```

---

## TC-FE-06 - Erro na suspensao

```typescript
describe('TC-FE-06 - Erro ao suspender', () => {
  it('deve exibir toast de erro e manter modal aberto', async () => {
    server.use(
      rest.post('/admin/tenants/:id/suspend', (req, res, ctx) => {
        return res(
          ctx.status(400),
          ctx.json({
            error: 'invalid_operation',
            message: 'Tenant ja esta suspenso'
          })
        );
      })
    );

    const mockOnClose = jest.fn();
    const user = userEvent.setup();

    render(
      <SuspendTenantModal
        tenant={mockTenant}
        isOpen={true}
        onClose={mockOnClose}
      />
    );

    await user.selectOptions(screen.getByLabelText(/motivo/i), 'Inadimplencia');
    await user.click(screen.getByRole('checkbox', { name: /confirmo/i }));
    await user.click(screen.getByRole('button', { name: /suspender/i }));

    await waitFor(() => {
      expect(toast.error).toHaveBeenCalledWith(
        expect.stringContaining('ja esta suspenso')
      );
    });

    // Modal permanece aberto
    expect(mockOnClose).not.toHaveBeenCalled();
    expect(screen.getByText('Suspender Cartorio')).toBeInTheDocument();
  });
});
```

---

## TC-FE-07 - Modal de reativacao

```typescript
describe('TC-FE-07 - Modal de Reativacao', () => {
  const suspendedTenant = {
    ...mockTenant,
    status: 'SUSPENDED',
    suspended_at: '2025-10-15T10:00:00Z',
    suspension_reason: 'Inadimplencia',
    days_suspended: 47
  };

  it('deve exibir informacoes de suspensao', () => {
    render(<ReactivateTenantModal tenant={suspendedTenant} isOpen={true} />);

    expect(screen.getByText('Reativar Cartorio')).toBeInTheDocument();
    expect(screen.getByText(/47 dias/i)).toBeInTheDocument();
    expect(screen.getByText(/Inadimplencia/i)).toBeInTheDocument();
    expect(screen.getByText(/43 dias.*arquivamento/i)).toBeInTheDocument();
  });

  it('deve reativar com sucesso', async () => {
    server.use(
      rest.post('/admin/tenants/:id/reactivate', (req, res, ctx) => {
        return res(
          ctx.status(200),
          ctx.json({ status: 'ACTIVE', message: 'Reativado' })
        );
      })
    );

    const user = userEvent.setup();
    render(<ReactivateTenantModal tenant={suspendedTenant} isOpen={true} />);

    await user.click(screen.getByRole('button', { name: /reativar/i }));

    await waitFor(() => {
      expect(toast.success).toHaveBeenCalledWith(
        expect.stringContaining('reativado')
      );
    });
  });
});
```

---

## TC-FE-08 - Bloqueio de login (tenant suspenso)

```typescript
describe('TC-FE-08 - Bloqueio de login', () => {
  it('deve exibir modal especial de tenant suspenso', async () => {
    server.use(
      rest.post('/auth/login', (req, res, ctx) => {
        return res(
          ctx.status(403),
          ctx.json({
            error: 'tenant_suspended',
            message: 'Seu cartorio esta temporariamente suspenso',
            support: {
              email: 'suporte@gednotarial.com.br',
              phone: '(11) 9999-9999'
            }
          })
        );
      })
    );

    const user = userEvent.setup();
    render(<LoginPage />);

    await user.type(screen.getByLabelText(/email/i), 'admin@suspenso.com.br');
    await user.type(screen.getByLabelText(/senha/i), 'Senha@123');
    await user.click(screen.getByRole('button', { name: /entrar/i }));

    await waitFor(() => {
      expect(screen.getByText('Acesso Bloqueado')).toBeInTheDocument();
      expect(
        screen.getByText(/cartorio.*temporariamente suspenso/i)
      ).toBeInTheDocument();
      expect(screen.getByText('suporte@gednotarial.com.br')).toBeInTheDocument();
    });
  });
});
```

---

## TC-FE-09 - Badge de status suspenso

```typescript
describe('TC-FE-09 - Badge de status', () => {
  it('deve exibir badge vermelho para tenant suspenso', () => {
    const suspendedTenant = { ...mockTenant, status: 'SUSPENDED' };

    render(<TenantStatusBadge tenant={suspendedTenant} />);

    const badge = screen.getByText('SUSPENSO');
    expect(badge).toHaveClass('badge-danger');
    expect(badge).toHaveStyle({ backgroundColor: 'red' });
  });

  it('deve exibir badge verde para tenant ativo', () => {
    render(<TenantStatusBadge tenant={mockTenant} />);

    const badge = screen.getByText('ATIVO');
    expect(badge).toHaveClass('badge-success');
    expect(badge).toHaveStyle({ backgroundColor: 'green' });
  });
});
```

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
