# Massa de Teste - RF050 Frontend

**Versão:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF050 - Trilha de Auditoria Completa
**Categoria:** MSW Mocks & Test Data
**Status:** Em Desenvolvimento

---

## Índice

1. [Mock Service Worker Setup](#mock-service-worker-setup)
2. [Mock Data - Logs de Auditoria](#mock-data---logs-de-auditoria)
3. [Mock Data - Usuários](#mock-data---usuários)
4. [Handlers de API](#handlers-de-api)
5. [Cenários de Teste Específicos](#cenários-de-teste-específicos)
6. [Storybook Stories](#storybook-stories)

---

## Mock Service Worker Setup

### Configuração Inicial

```typescript
// src/mocks/browser.ts
import { setupWorker } from 'msw';
import { handlers } from './handlers';

// Para desenvolvimento e Storybook
export const worker = setupWorker(...handlers);
```

```typescript
// src/mocks/server.ts
import { setupServer } from 'msw/node';
import { handlers } from './handlers';

// Para testes com Jest
export const server = setupServer(...handlers);
```

### Inicialização no Browser

```typescript
// src/main.tsx
async function enableMocking() {
  if (process.env.NODE_ENV !== 'development') {
    return;
  }

  const { worker } = await import('./mocks/browser');

  return worker.start({
    onUnhandledRequest: 'warn',
  });
}

enableMocking().then(() => {
  ReactDOM.createRoot(document.getElementById('root')!).render(
    <React.StrictMode>
      <App />
    </React.StrictMode>
  );
});
```

---

## Mock Data - Logs de Auditoria

### Tipos TypeScript

```typescript
// src/types/audit.ts
export type AuditAction =
  | 'CREATE'
  | 'READ'
  | 'UPDATE'
  | 'DELETE'
  | 'LOGIN'
  | 'LOGOUT'
  | 'LOGIN_FAILED'
  | 'ACCESS_DENIED'
  | 'CONFIG_CHANGE'
  | 'BACKUP';

export type AuditStatus = 'SUCCESS' | 'ERROR' | 'DENIED';

export interface User {
  id: string;
  name: string;
  email: string;
  avatar?: string;
  role: string;
}

export interface AuditLog {
  id: string;
  timestamp: string;
  tenant_id: string;
  user_id: string;
  user: User;
  session_id?: string;
  action: AuditAction;
  resource_type?: string;
  resource_id?: string;
  old_values?: Record<string, any>;
  new_values?: Record<string, any>;
  ip_address: string;
  user_agent: string;
  request_id?: string;
  duration_ms?: number;
  status: AuditStatus;
  error_message?: string;
  hash: string;
  previous_hash?: string;
}

export interface AuditLogListResponse {
  data: AuditLog[];
  pagination: {
    total: number;
    limit: number;
    offset: number;
    pages: number;
  };
}
```

### Dados Mock Completos

```typescript
// src/mocks/data/users.mock.ts
import { User } from '@/types/audit';

export const mockUsers: User[] = [
  {
    id: '789e4567-e89b-12d3-a456-426614174111',
    name: 'João Silva',
    email: 'joao@example.com',
    avatar: 'https://i.pravatar.cc/150?u=joao',
    role: 'ADMIN',
  },
  {
    id: '789e4567-e89b-12d3-a456-426614174112',
    name: 'Maria Santos',
    email: 'maria@example.com',
    avatar: 'https://i.pravatar.cc/150?u=maria',
    role: 'USER',
  },
  {
    id: '789e4567-e89b-12d3-a456-426614174113',
    name: 'Pedro Oliveira',
    email: 'pedro@example.com',
    avatar: 'https://i.pravatar.cc/150?u=pedro',
    role: 'USER',
  },
  {
    id: '789e4567-e89b-12d3-a456-426614174114',
    name: 'Ana Costa',
    email: 'ana@example.com',
    avatar: 'https://i.pravatar.cc/150?u=ana',
    role: 'EDITOR',
  },
  {
    id: '00000000-0000-0000-0000-000000000000',
    name: 'SYSTEM',
    email: 'system@ged.com',
    role: 'SYSTEM',
  },
];

export function getUserById(id: string): User | undefined {
  return mockUsers.find((u) => u.id === id);
}
```

```typescript
// src/mocks/data/audit-logs.mock.ts
import { AuditLog } from '@/types/audit';
import { mockUsers } from './users.mock';

const now = new Date();

export const mockAuditLogs: AuditLog[] = [
  // Log 1: CREATE - Livro
  {
    id: '550e8400-e29b-41d4-a716-446655440001',
    timestamp: new Date(now.getTime() - 24 * 60 * 60 * 1000).toISOString(), // 1 dia atrás
    tenant_id: '123e4567-e89b-12d3-a456-426614174000',
    user_id: mockUsers[0].id,
    user: mockUsers[0],
    session_id: '999e4567-e89b-12d3-a456-426614174221',
    action: 'CREATE',
    resource_type: 'livro',
    resource_id: '550e8400-e29b-41d4-a716-446655440000',
    new_values: {
      nome: 'Livro de Notas 1',
      numero: 1,
      status: 'ABERTO',
      data_abertura: '2025-01-01',
    },
    status: 'SUCCESS',
    ip_address: '192.168.1.100',
    user_agent:
      'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    request_id: 'req-001',
    duration_ms: 145,
    hash: 'a3c5f7e9d1b2c4a6f8e0d2b4c6a8f0e2d4b6c8a0f2e4d6b8c0a2f4e6d8b0c2a4',
    previous_hash: 'genesis',
  },

  // Log 2: UPDATE - Livro
  {
    id: '550e8400-e29b-41d4-a716-446655440002',
    timestamp: new Date(now.getTime() - 12 * 60 * 60 * 1000).toISOString(), // 12 horas atrás
    tenant_id: '123e4567-e89b-12d3-a456-426614174000',
    user_id: mockUsers[0].id,
    user: mockUsers[0],
    session_id: '999e4567-e89b-12d3-a456-426614174221',
    action: 'UPDATE',
    resource_type: 'livro',
    resource_id: '550e8400-e29b-41d4-a716-446655440000',
    old_values: {
      nome: 'Livro de Notas 1',
      status: 'ABERTO',
    },
    new_values: {
      nome: 'Livro de Notas 001',
      status: 'ABERTO',
    },
    status: 'SUCCESS',
    ip_address: '192.168.1.100',
    user_agent:
      'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    request_id: 'req-002',
    duration_ms: 89,
    hash: 'b4d6f8e0d2b4c6a8f0e2d4b6c8a0f2e4d6b8c0a2f4e6d8b0c2a4f6e8d0b2c4a6',
    previous_hash: 'a3c5f7e9d1b2c4a6f8e0d2b4c6a8f0e2d4b6c8a0f2e4d6b8c0a2f4e6d8b0c2a4',
  },

  // Log 3: UPDATE - Encerrar Livro
  {
    id: '550e8400-e29b-41d4-a716-446655440003',
    timestamp: new Date(now.getTime() - 6 * 60 * 60 * 1000).toISOString(), // 6 horas atrás
    tenant_id: '123e4567-e89b-12d3-a456-426614174000',
    user_id: mockUsers[0].id,
    user: mockUsers[0],
    session_id: '999e4567-e89b-12d3-a456-426614174221',
    action: 'UPDATE',
    resource_type: 'livro',
    resource_id: '550e8400-e29b-41d4-a716-446655440000',
    old_values: {
      status: 'ABERTO',
      data_encerramento: null,
    },
    new_values: {
      status: 'ENCERRADO',
      data_encerramento: '2025-12-01',
    },
    status: 'SUCCESS',
    ip_address: '192.168.1.100',
    user_agent:
      'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    request_id: 'req-003',
    duration_ms: 112,
    hash: 'c5e7f9e1d3b5c7a9f1e3d5b7c9a1f3e5d7b9c1a3f5e7d9b1c3a5f7e9d1b3c5a7',
    previous_hash: 'b4d6f8e0d2b4c6a8f0e2d4b6c8a0f2e4d6b8c0a2f4e6d8b0c2a4f6e8d0b2c4a6',
  },

  // Log 4: DELETE (DENIED) - Ato
  {
    id: '550e8400-e29b-41d4-a716-446655440004',
    timestamp: new Date(now.getTime() - 3 * 60 * 60 * 1000).toISOString(), // 3 horas atrás
    tenant_id: '123e4567-e89b-12d3-a456-426614174000',
    user_id: mockUsers[1].id,
    user: mockUsers[1],
    session_id: '999e4567-e89b-12d3-a456-426614174222',
    action: 'DELETE',
    resource_type: 'ato',
    resource_id: '550e8400-e29b-41d4-a716-446655440099',
    old_values: {
      numero: 123,
      tipo: 'PORTARIA',
      ano: 2025,
    },
    status: 'DENIED',
    error_message: 'Usuário não tem permissão para excluir atos',
    ip_address: '192.168.1.101',
    user_agent:
      'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    request_id: 'req-004',
    duration_ms: 23,
    hash: 'd6f8e0d2b4c6a8f0e2d4b6c8a0f2e4d6b8c0a2f4e6d8b0c2a4f6e8d0b2c4a6f8',
    previous_hash: 'c5e7f9e1d3b5c7a9f1e3d5b7c9a1f3e5d7b9c1a3f5e7d9b1c3a5f7e9d1b3c5a7',
  },

  // Log 5: LOGIN
  {
    id: '550e8400-e29b-41d4-a716-446655440005',
    timestamp: new Date(now.getTime() - 2 * 60 * 60 * 1000).toISOString(), // 2 horas atrás
    tenant_id: '123e4567-e89b-12d3-a456-426614174000',
    user_id: mockUsers[2].id,
    user: mockUsers[2],
    session_id: '999e4567-e89b-12d3-a456-426614174223',
    action: 'LOGIN',
    resource_type: 'auth',
    new_values: {
      auth_method: 'password',
      device_type: 'desktop',
      browser: 'Firefox',
      os: 'Linux',
    },
    status: 'SUCCESS',
    ip_address: '192.168.1.102',
    user_agent:
      'Mozilla/5.0 (X11; Linux x86_64; rv:120.0) Gecko/20100101 Firefox/120.0',
    request_id: 'req-005',
    duration_ms: 567,
    hash: 'e7f9e1d3b5c7a9f1e3d5b7c9a1f3e5d7b9c1a3f5e7d9b1c3a5f7e9d1b3c5a7f9',
    previous_hash: 'd6f8e0d2b4c6a8f0e2d4b6c8a0f2e4d6b8c0a2f4e6d8b0c2a4f6e8d0b2c4a6f8',
  },

  // Log 6: LOGIN_FAILED
  {
    id: '550e8400-e29b-41d4-a716-446655440006',
    timestamp: new Date(now.getTime() - 1 * 60 * 60 * 1000).toISOString(), // 1 hora atrás
    tenant_id: '123e4567-e89b-12d3-a456-426614174000',
    user_id: mockUsers[3].id,
    user: mockUsers[3],
    action: 'LOGIN_FAILED',
    resource_type: 'auth',
    new_values: {
      failure_reason: 'invalid_password',
      attempt_count: 1,
    },
    status: 'ERROR',
    error_message: 'Credenciais inválidas',
    ip_address: '192.168.1.103',
    user_agent:
      'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1',
    request_id: 'req-006',
    duration_ms: 234,
    hash: 'f8e0d2b4c6a8f0e2d4b6c8a0f2e4d6b8c0a2f4e6d8b0c2a4f6e8d0b2c4a6f8e0',
    previous_hash: 'e7f9e1d3b5c7a9f1e3d5b7c9a1f3e5d7b9c1a3f5e7d9b1c3a5f7e9d1b3c5a7f9',
  },

  // Log 7: BACKUP (SYSTEM)
  {
    id: '550e8400-e29b-41d4-a716-446655440007',
    timestamp: new Date(now.getTime() - 30 * 60 * 1000).toISOString(), // 30 minutos atrás
    tenant_id: '123e4567-e89b-12d3-a456-426614174000',
    user_id: mockUsers[4].id,
    user: mockUsers[4],
    action: 'BACKUP',
    resource_type: 'system',
    new_values: {
      job_name: 'daily_backup',
      backup_size_mb: 2048,
      files_count: 15234,
    },
    status: 'SUCCESS',
    ip_address: '127.0.0.1',
    user_agent: 'Node.js/20.0.0 (Internal)',
    request_id: 'job-001',
    duration_ms: 45000,
    hash: 'a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2',
    previous_hash: 'f8e0d2b4c6a8f0e2d4b6c8a0f2e4d6b8c0a2f4e6d8b0c2a4f6e8d0b2c4a6f8e0',
  },

  // Log 8: CONFIG_CHANGE
  {
    id: '550e8400-e29b-41d4-a716-446655440008',
    timestamp: new Date(now.getTime() - 15 * 60 * 1000).toISOString(), // 15 minutos atrás
    tenant_id: '123e4567-e89b-12d3-a456-426614174000',
    user_id: mockUsers[0].id,
    user: mockUsers[0],
    session_id: '999e4567-e89b-12d3-a456-426614174221',
    action: 'CONFIG_CHANGE',
    resource_type: 'tenant_config',
    resource_id: '123e4567-e89b-12d3-a456-426614174000',
    old_values: {
      audit_retention_days: 1825,
      enable_two_factor: false,
    },
    new_values: {
      audit_retention_days: 2555,
      enable_two_factor: true,
    },
    status: 'SUCCESS',
    ip_address: '192.168.1.100',
    user_agent:
      'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    request_id: 'req-008',
    duration_ms: 178,
    hash: 'b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3',
    previous_hash: 'a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2',
  },

  // Log 9: ACCESS_DENIED (Cross-tenant)
  {
    id: '550e8400-e29b-41d4-a716-446655440009',
    timestamp: new Date(now.getTime() - 5 * 60 * 1000).toISOString(), // 5 minutos atrás
    tenant_id: '123e4567-e89b-12d3-a456-426614174000',
    user_id: mockUsers[1].id,
    user: mockUsers[1],
    session_id: '999e4567-e89b-12d3-a456-426614174222',
    action: 'READ',
    resource_type: 'documento',
    resource_id: '550e8400-e29b-41d4-a716-446655440088',
    new_values: {
      violation_type: 'cross_tenant_access',
      user_tenant: '123e4567-e89b-12d3-a456-426614174000',
      resource_tenant: '223e4567-e89b-12d3-a456-426614174000',
    },
    status: 'DENIED',
    error_message: 'Tentativa de acesso cross-tenant bloqueada',
    ip_address: '192.168.1.101',
    user_agent:
      'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    request_id: 'req-009',
    duration_ms: 12,
    hash: 'c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4',
    previous_hash: 'b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3',
  },

  // Log 10: LOGOUT
  {
    id: '550e8400-e29b-41d4-a716-446655440010',
    timestamp: new Date(now.getTime() - 1 * 60 * 1000).toISOString(), // 1 minuto atrás
    tenant_id: '123e4567-e89b-12d3-a456-426614174000',
    user_id: mockUsers[2].id,
    user: mockUsers[2],
    session_id: '999e4567-e89b-12d3-a456-426614174223',
    action: 'LOGOUT',
    resource_type: 'auth',
    new_values: {
      session_duration_minutes: 118,
      logout_type: 'explicit',
    },
    status: 'SUCCESS',
    ip_address: '192.168.1.102',
    user_agent:
      'Mozilla/5.0 (X11; Linux x86_64; rv:120.0) Gecko/20100101 Firefox/120.0',
    request_id: 'req-010',
    duration_ms: 45,
    hash: 'd4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e5',
    previous_hash: 'c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4',
  },
];

// Gerar mais logs para teste de paginação
export function generateMockLogs(count: number): AuditLog[] {
  const logs: AuditLog[] = [...mockAuditLogs];

  for (let i = 11; i <= count; i++) {
    const randomUser = mockUsers[Math.floor(Math.random() * (mockUsers.length - 1))];
    const actions: AuditAction[] = ['CREATE', 'READ', 'UPDATE', 'DELETE'];
    const statuses: AuditStatus[] = ['SUCCESS', 'ERROR', 'DENIED'];
    const resources = ['livro', 'ato', 'documento'];

    logs.push({
      id: `550e8400-e29b-41d4-a716-${String(i).padStart(12, '0')}`,
      timestamp: new Date(
        now.getTime() - Math.random() * 30 * 24 * 60 * 60 * 1000
      ).toISOString(),
      tenant_id: '123e4567-e89b-12d3-a456-426614174000',
      user_id: randomUser.id,
      user: randomUser,
      action: actions[Math.floor(Math.random() * actions.length)],
      resource_type: resources[Math.floor(Math.random() * resources.length)],
      resource_id: `550e8400-e29b-41d4-a716-${String(Math.floor(Math.random() * 1000)).padStart(12, '0')}`,
      status: statuses[Math.floor(Math.random() * statuses.length)],
      ip_address: `192.168.1.${Math.floor(Math.random() * 255)}`,
      user_agent: 'Mozilla/5.0 (Test User Agent)',
      hash: `hash-${i}`,
      previous_hash: `hash-${i - 1}`,
    });
  }

  return logs;
}
```

---

## Handlers de API

```typescript
// src/mocks/handlers/audit.handlers.ts
import { rest } from 'msw';
import { mockAuditLogs, generateMockLogs } from '../data/audit-logs.mock';
import { AuditLog, AuditLogListResponse } from '@/types/audit';

// Gerar 150 logs para testar paginação
const allLogs = generateMockLogs(150);

export const auditHandlers = [
  // GET /api/audit-logs - Lista com filtros e paginação
  rest.get('/api/audit-logs', (req, res, ctx) => {
    const url = req.url;
    const limit = Number(url.searchParams.get('limit')) || 20;
    const offset = Number(url.searchParams.get('offset')) || 0;

    // Filtros
    const userId = url.searchParams.get('user_id');
    const action = url.searchParams.get('action');
    const actions = url.searchParams.get('actions')?.split(',');
    const status = url.searchParams.get('status');
    const statuses = url.searchParams.get('statuses')?.split(',');
    const resourceType = url.searchParams.get('resource_type');
    const startDate = url.searchParams.get('start_date');
    const endDate = url.searchParams.get('end_date');

    let filteredLogs = [...allLogs];

    // Aplicar filtros
    if (userId) {
      filteredLogs = filteredLogs.filter((log) => log.user_id === userId);
    }

    if (action) {
      filteredLogs = filteredLogs.filter((log) => log.action === action);
    }

    if (actions) {
      filteredLogs = filteredLogs.filter((log) => actions.includes(log.action));
    }

    if (status) {
      filteredLogs = filteredLogs.filter((log) => log.status === status);
    }

    if (statuses) {
      filteredLogs = filteredLogs.filter((log) => statuses.includes(log.status));
    }

    if (resourceType) {
      filteredLogs = filteredLogs.filter(
        (log) => log.resource_type === resourceType
      );
    }

    if (startDate) {
      filteredLogs = filteredLogs.filter(
        (log) => new Date(log.timestamp) >= new Date(startDate)
      );
    }

    if (endDate) {
      filteredLogs = filteredLogs.filter(
        (log) => new Date(log.timestamp) <= new Date(endDate)
      );
    }

    // Ordenar por timestamp descendente
    filteredLogs.sort(
      (a, b) =>
        new Date(b.timestamp).getTime() - new Date(a.timestamp).getTime()
    );

    // Paginar
    const paginatedLogs = filteredLogs.slice(offset, offset + limit);

    const response: AuditLogListResponse = {
      data: paginatedLogs,
      pagination: {
        total: filteredLogs.length,
        limit,
        offset,
        pages: Math.ceil(filteredLogs.length / limit),
      },
    };

    return res(ctx.delay(300), ctx.status(200), ctx.json(response));
  }),

  // GET /api/audit-logs/:id - Detalhes de um log
  rest.get('/api/audit-logs/:id', (req, res, ctx) => {
    const { id } = req.params;
    const log = allLogs.find((l) => l.id === id);

    if (!log) {
      return res(
        ctx.delay(100),
        ctx.status(404),
        ctx.json({ error: 'Log not found' })
      );
    }

    return res(ctx.delay(200), ctx.status(200), ctx.json(log));
  }),

  // GET /api/audit-logs/resource/:resourceType/:resourceId - Timeline de recurso
  rest.get(
    '/api/audit-logs/resource/:resourceType/:resourceId',
    (req, res, ctx) => {
      const { resourceType, resourceId } = req.params;

      const resourceLogs = allLogs
        .filter(
          (log) =>
            log.resource_type === resourceType && log.resource_id === resourceId
        )
        .sort(
          (a, b) =>
            new Date(b.timestamp).getTime() - new Date(a.timestamp).getTime()
        );

      return res(ctx.delay(300), ctx.status(200), ctx.json(resourceLogs));
    }
  ),

  // POST /api/audit-logs/:id/verify-integrity - Verificar integridade
  rest.post('/api/audit-logs/:id/verify-integrity', (req, res, ctx) => {
    const { id } = req.params;
    const log = allLogs.find((l) => l.id === id);

    if (!log) {
      return res(
        ctx.delay(100),
        ctx.status(404),
        ctx.json({ error: 'Log not found' })
      );
    }

    // Simular verificação de integridade
    const isValid = !log.hash.includes('tampered');

    return res(
      ctx.delay(500),
      ctx.status(200),
      ctx.json({
        log_id: log.id,
        integrity: isValid ? 'VALID' : 'INVALID',
        stored_hash: log.hash,
        calculated_hash: log.hash,
        match: isValid,
        verified_at: new Date().toISOString(),
      })
    );
  }),

  // POST /api/audit-logs/export - Exportar logs
  rest.post('/api/audit-logs/export', async (req, res, ctx) => {
    const body = await req.json();
    const { format, filters } = body;

    // Simular processamento
    await new Promise((resolve) => setTimeout(resolve, 2000));

    if (format === 'csv') {
      return res(
        ctx.status(200),
        ctx.set('Content-Type', 'text/csv'),
        ctx.set(
          'Content-Disposition',
          `attachment; filename="audit-logs-${new Date().toISOString()}.csv"`
        ),
        ctx.body('ID,Data,Usuário,Ação,Recurso,Status\n...')
      );
    }

    return res(
      ctx.status(200),
      ctx.json({
        url: '/downloads/audit-logs-export.csv',
        expires_at: new Date(Date.now() + 3600000).toISOString(),
      })
    );
  }),
];
```

---

## Cenários de Teste Específicos

### Erro 401 - Não Autorizado

```typescript
// src/mocks/handlers/error-scenarios.ts
import { rest } from 'msw';

export const unauthorizedScenario = [
  rest.get('/api/audit-logs', (req, res, ctx) => {
    return res(
      ctx.delay(200),
      ctx.status(401),
      ctx.json({
        error: 'Unauthorized',
        message: 'Sessão expirada. Faça login novamente.',
      })
    );
  }),
];
```

### Erro 403 - Sem Permissão

```typescript
export const forbiddenScenario = [
  rest.get('/api/audit-logs', (req, res, ctx) => {
    return res(
      ctx.delay(200),
      ctx.status(403),
      ctx.json({
        error: 'Forbidden',
        message: 'Você não tem permissão para visualizar logs de auditoria.',
      })
    );
  }),
];
```

### Erro 500 - Erro do Servidor

```typescript
export const serverErrorScenario = [
  rest.get('/api/audit-logs', (req, res, ctx) => {
    return res(
      ctx.delay(200),
      ctx.status(500),
      ctx.json({
        error: 'Internal Server Error',
        message: 'Erro ao carregar logs. Tente novamente.',
      })
    );
  }),
];
```

### Erro de Rede

```typescript
export const networkErrorScenario = [
  rest.get('/api/audit-logs', (req, res) => {
    return res.networkError('Failed to connect');
  }),
];
```

### Resposta Lenta (Timeout)

```typescript
export const slowResponseScenario = [
  rest.get('/api/audit-logs', (req, res, ctx) => {
    return res(
      ctx.delay(35000), // 35 segundos - excede timeout típico
      ctx.status(200),
      ctx.json({ data: [], pagination: {} })
    );
  }),
];
```

---

## Storybook Stories

### Lista de Logs - Estados

```typescript
// src/components/audit/AuditLogList.stories.tsx
import type { Meta, StoryObj } from '@storybook/react';
import { AuditLogList } from './AuditLogList';
import { rest } from 'msw';
import { mockAuditLogs } from '@/mocks/data/audit-logs.mock';

const meta: Meta<typeof AuditLogList> = {
  title: 'Audit/AuditLogList',
  component: AuditLogList,
  parameters: {
    layout: 'fullscreen',
  },
};

export default meta;
type Story = StoryObj<typeof AuditLogList>;

// Estado padrão com dados
export const Default: Story = {
  parameters: {
    msw: {
      handlers: [
        rest.get('/api/audit-logs', (req, res, ctx) => {
          return res(
            ctx.json({
              data: mockAuditLogs,
              pagination: {
                total: mockAuditLogs.length,
                limit: 20,
                offset: 0,
                pages: 1,
              },
            })
          );
        }),
      ],
    },
  },
};

// Estado de loading
export const Loading: Story = {
  parameters: {
    msw: {
      handlers: [
        rest.get('/api/audit-logs', (req, res, ctx) => {
          return res(ctx.delay('infinite'));
        }),
      ],
    },
  },
};

// Estado vazio
export const Empty: Story = {
  parameters: {
    msw: {
      handlers: [
        rest.get('/api/audit-logs', (req, res, ctx) => {
          return res(
            ctx.json({
              data: [],
              pagination: {
                total: 0,
                limit: 20,
                offset: 0,
                pages: 0,
              },
            })
          );
        }),
      ],
    },
  },
};

// Erro 401
export const Unauthorized: Story = {
  parameters: {
    msw: {
      handlers: [
        rest.get('/api/audit-logs', (req, res, ctx) => {
          return res(
            ctx.status(401),
            ctx.json({ error: 'Unauthorized' })
          );
        }),
      ],
    },
  },
};

// Erro 500
export const ServerError: Story = {
  parameters: {
    msw: {
      handlers: [
        rest.get('/api/audit-logs', (req, res, ctx) => {
          return res(
            ctx.status(500),
            ctx.json({ error: 'Internal Server Error' })
          );
        }),
      ],
    },
  },
};

// Apenas logs de sucesso
export const OnlySuccess: Story = {
  parameters: {
    msw: {
      handlers: [
        rest.get('/api/audit-logs', (req, res, ctx) => {
          const successLogs = mockAuditLogs.filter(
            (log) => log.status === 'SUCCESS'
          );
          return res(
            ctx.json({
              data: successLogs,
              pagination: {
                total: successLogs.length,
                limit: 20,
                offset: 0,
                pages: 1,
              },
            })
          );
        }),
      ],
    },
  },
};

// Apenas logs de erro/negados
export const ErrorsAndDenied: Story = {
  parameters: {
    msw: {
      handlers: [
        rest.get('/api/audit-logs', (req, res, ctx) => {
          const errorLogs = mockAuditLogs.filter(
            (log) => log.status !== 'SUCCESS'
          );
          return res(
            ctx.json({
              data: errorLogs,
              pagination: {
                total: errorLogs.length,
                limit: 20,
                offset: 0,
                pages: 1,
              },
            })
          );
        }),
      ],
    },
  },
};
```

### Timeline de Recurso

```typescript
// src/components/audit/ResourceTimeline.stories.tsx
import type { Meta, StoryObj } from '@storybook/react';
import { ResourceTimeline } from './ResourceTimeline';
import { rest } from 'msw';
import { mockAuditLogs } from '@/mocks/data/audit-logs.mock';

const meta: Meta<typeof ResourceTimeline> = {
  title: 'Audit/ResourceTimeline',
  component: ResourceTimeline,
};

export default meta;
type Story = StoryObj<typeof ResourceTimeline>;

export const LivroTimeline: Story = {
  args: {
    resourceType: 'livro',
    resourceId: '550e8400-e29b-41d4-a716-446655440000',
  },
  parameters: {
    msw: {
      handlers: [
        rest.get(
          '/api/audit-logs/resource/livro/550e8400-e29b-41d4-a716-446655440000',
          (req, res, ctx) => {
            const livroLogs = mockAuditLogs.filter(
              (log) =>
                log.resource_type === 'livro' &&
                log.resource_id === '550e8400-e29b-41d4-a716-446655440000'
            );
            return res(ctx.json(livroLogs));
          }
        ),
      ],
    },
  },
};
```

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Sistema | Criação inicial dos mocks MSW |
