# Massa de Teste Frontend - RF007

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF007 - Suspensao de Tenant
**TC Relacionado:** TC-RF007-Frontend
**Tipo:** Frontend (Mocks MSW)

---

## Resumo dos Dados

| Categoria | Quantidade |
|-----------|------------|
| Mocks de API Success | 3 |
| Mocks de API Error | 4 |
| Fixtures de Tenant | 3 |
| Handlers MSW | 7 |

---

## Fixtures de Tenants

### MT-TENANT-ACTIVE - Tenant Ativo

```typescript
export const mockTenantActive = {
  id: '550e8400-e29b-41d4-a716-446655440001',
  nome: 'Cartorio do 1o Oficio de Notas',
  cnpj: '12.345.678/0001-01',
  status: 'ACTIVE',
  plano: 'PREMIUM',
  created_at: '2024-01-01T00:00:00Z',
  active_users_count: 5
};
```

---

### MT-TENANT-SUSPENDED - Tenant Suspenso

```typescript
export const mockTenantSuspended = {
  id: '550e8400-e29b-41d4-a716-446655440010',
  nome: 'Cartorio Suspenso Teste',
  cnpj: '44.555.666/0001-04',
  status: 'SUSPENDED',
  plano: 'BASICO',
  suspended_at: '2025-10-15T10:00:00Z',
  suspended_by: '550e8400-e29b-41d4-a716-446655440100',
  suspension_reason: 'Inadimplencia',
  suspension_notes: 'Pagamento em atraso ha 90 dias',
  days_suspended: 47,
  days_until_archival: 43,
  created_at: '2024-03-01T00:00:00Z'
};
```

---

### MT-TENANT-NEAR-ARCHIVAL - Tenant Proximo ao Arquivamento

```typescript
export const mockTenantNearArchival = {
  id: '550e8400-e29b-41d4-a716-446655440021',
  nome: 'Cartorio Proximo Arquivamento',
  cnpj: '77.888.999/0001-07',
  status: 'SUSPENDED',
  plano: 'BASICO',
  suspended_at: '2025-02-15T10:00:00Z',
  suspension_reason: 'Solicitacao do Cliente',
  days_suspended: 289,
  days_until_archival: 1,
  archival_notified_at: '2025-11-24T10:00:00Z',
  created_at: '2023-02-01T00:00:00Z'
};
```

---

## MSW Handlers - Suspensao

### Handler: Suspensao Bem-Sucedida

```typescript
import { rest } from 'msw';

export const suspendTenantSuccess = rest.post(
  '/admin/tenants/:id/suspend',
  (req, res, ctx) => {
    const { id } = req.params;
    const body = req.body as {
      reason: string;
      notes?: string;
    };

    return res(
      ctx.status(200),
      ctx.json({
        id,
        status: 'SUSPENDED',
        suspended_at: new Date().toISOString(),
        suspended_by: '550e8400-e29b-41d4-a716-446655440100',
        suspension_reason: body.reason,
        suspension_notes: body.notes || '',
        days_until_archival: 90,
        message: 'Tenant suspenso com sucesso'
      })
    );
  }
);
```

---

### Handler: Suspensao - Tenant Ja Suspenso

```typescript
export const suspendTenantAlreadySuspended = rest.post(
  '/admin/tenants/:id/suspend',
  (req, res, ctx) => {
    return res(
      ctx.status(400),
      ctx.json({
        error: 'invalid_operation',
        message: 'Tenant ja esta suspenso',
        current_status: 'SUSPENDED',
        suspended_since: '2025-10-15T10:00:00Z'
      })
    );
  }
);
```

---

### Handler: Suspensao - Motivo Ausente

```typescript
export const suspendTenantMissingReason = rest.post(
  '/admin/tenants/:id/suspend',
  (req, res, ctx) => {
    const body = req.body as any;

    if (!body.reason) {
      return res(
        ctx.status(400),
        ctx.json({
          error: 'validation_error',
          message: 'Campo reason e obrigatorio',
          field: 'reason'
        })
      );
    }

    return res(ctx.status(200), ctx.json({ status: 'SUSPENDED' }));
  }
);
```

---

### Handler: Suspensao - Motivo "Outro" Sem Observacao

```typescript
export const suspendTenantOtherWithoutNotes = rest.post(
  '/admin/tenants/:id/suspend',
  (req, res, ctx) => {
    const body = req.body as any;

    if (body.reason === 'Outro' && !body.notes) {
      return res(
        ctx.status(400),
        ctx.json({
          error: 'validation_error',
          message: 'Observacao obrigatoria quando motivo e Outro',
          field: 'notes'
        })
      );
    }

    return res(ctx.status(200), ctx.json({ status: 'SUSPENDED' }));
  }
);
```

---

## MSW Handlers - Reativacao

### Handler: Reativacao Bem-Sucedida

```typescript
export const reactivateTenantSuccess = rest.post(
  '/admin/tenants/:id/reactivate',
  (req, res, ctx) => {
    const { id } = req.params;
    const body = req.body as { notes?: string };

    return res(
      ctx.status(200),
      ctx.json({
        id,
        status: 'ACTIVE',
        reactivated_at: new Date().toISOString(),
        reactivated_by: '550e8400-e29b-41d4-a716-446655440100',
        reactivation_notes: body.notes || '',
        days_suspended: 47,
        message: 'Tenant reativado com sucesso'
      })
    );
  }
);
```

---

### Handler: Reativacao - Tenant Nao Suspenso

```typescript
export const reactivateTenantNotSuspended = rest.post(
  '/admin/tenants/:id/reactivate',
  (req, res, ctx) => {
    return res(
      ctx.status(400),
      ctx.json({
        error: 'invalid_operation',
        message: 'Apenas tenants suspensos podem ser reativados',
        current_status: 'ACTIVE'
      })
    );
  }
);
```

---

## MSW Handlers - Login

### Handler: Login Bloqueado (Tenant Suspenso)

```typescript
export const loginBlockedSuspendedTenant = rest.post(
  '/auth/login',
  (req, res, ctx) => {
    const body = req.body as { email: string; password: string };

    if (body.email === 'admin@suspenso.com.br') {
      return res(
        ctx.status(403),
        ctx.json({
          error: 'tenant_suspended',
          message: 'Acesso bloqueado. Seu cartorio esta temporariamente suspenso.',
          support: {
            email: 'suporte@gednotarial.com.br',
            phone: '(11) 9999-9999'
          },
          suspended_since: '2025-10-15T10:00:00Z',
          suspension_reason: 'Inadimplencia'
        })
      );
    }

    return res(
      ctx.status(200),
      ctx.json({
        access_token: 'fake-jwt-token',
        user: { name: 'Usuario Teste' }
      })
    );
  }
);
```

---

## Setup dos Handlers MSW

### server.ts (Para testes)

```typescript
import { setupServer } from 'msw/node';
import {
  suspendTenantSuccess,
  suspendTenantAlreadySuspended,
  reactivateTenantSuccess,
  loginBlockedSuspendedTenant
} from './handlers';

export const server = setupServer(
  suspendTenantSuccess,
  reactivateTenantSuccess,
  loginBlockedSuspendedTenant
);

// Configuracao global para testes
beforeAll(() => server.listen());
afterEach(() => server.resetHandlers());
afterAll(() => server.close());
```

---

### Uso em Testes

```typescript
import { server } from './mocks/server';
import { suspendTenantAlreadySuspended } from './mocks/handlers';

describe('Teste com mock especifico', () => {
  it('deve lidar com tenant ja suspenso', async () => {
    // Sobrescrever handler padrao para este teste
    server.use(suspendTenantAlreadySuspended);

    // Executar teste...
  });
});
```

---

## Payloads de Request

### Payload: Suspensao por Inadimplencia

```typescript
export const suspendPayloadInadimplencia = {
  reason: 'Inadimplencia',
  notes: 'Pagamento em atraso ha 90 dias. Notificado via email.'
};
```

---

### Payload: Suspensao por Violacao

```typescript
export const suspendPayloadViolacao = {
  reason: 'Violacao de Termos',
  notes: 'Uso indevido da plataforma detectado em auditoria.'
};
```

---

### Payload: Suspensao Outro

```typescript
export const suspendPayloadOutro = {
  reason: 'Outro',
  notes: 'Intervencao tecnica necessaria para migracao de dados. Previsao: 48h.'
};
```

---

### Payload: Reativacao

```typescript
export const reactivatePayload = {
  notes: 'Pagamento regularizado. Acesso liberado imediatamente.'
};
```

---

## Responses Mockados

### Response: Suspensao 200 OK

```typescript
export const suspendResponse200 = {
  id: '550e8400-e29b-41d4-a716-446655440001',
  status: 'SUSPENDED',
  suspended_at: '2025-12-01T14:30:00Z',
  suspended_by: '550e8400-e29b-41d4-a716-446655440100',
  suspension_reason: 'Inadimplencia',
  suspension_notes: 'Pagamento em atraso ha 90 dias',
  days_until_archival: 90,
  message: 'Tenant suspenso com sucesso'
};
```

---

### Response: Suspensao 400 (Ja Suspenso)

```typescript
export const suspendResponse400AlreadySuspended = {
  error: 'invalid_operation',
  message: 'Tenant ja esta suspenso',
  current_status: 'SUSPENDED',
  suspended_since: '2025-10-15T10:00:00Z'
};
```

---

### Response: Reativacao 200 OK

```typescript
export const reactivateResponse200 = {
  id: '550e8400-e29b-41d4-a716-446655440010',
  status: 'ACTIVE',
  reactivated_at: '2025-12-01T15:00:00Z',
  reactivated_by: '550e8400-e29b-41d4-a716-446655440100',
  days_suspended: 47,
  message: 'Tenant reativado com sucesso'
};
```

---

## Matriz de Rastreabilidade

| Mock/Handler | Usado em TC | Proposito |
|--------------|-------------|-----------|
| suspendTenantSuccess | TC-FE-05 | Suspensao bem-sucedida |
| suspendTenantAlreadySuspended | TC-FE-06 | Erro: ja suspenso |
| suspendTenantMissingReason | TC-FE-02 | Validacao: motivo ausente |
| reactivateTenantSuccess | TC-FE-07 | Reativacao bem-sucedida |
| loginBlockedSuspendedTenant | TC-FE-08 | Bloqueio de login |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
