# Massa de Teste - Frontend - RF051

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF051 - Consulta de Logs
**Framework:** MSW (Mock Service Worker)

---

## Indice

- [Configuracao MSW](#configuracao-msw)
- [Handlers de API](#handlers-de-api)
- [Mocks de Dados](#mocks-de-dados)
- [Cenarios de Teste](#cenarios-de-teste)

---

## Configuracao MSW

### Setup do MSW

```typescript
// src/test/mocks/server.ts
import { setupServer } from 'msw/node';
import { handlers } from './handlers';

export const server = setupServer(...handlers);
```

### Setup no Browser (para Storybook)

```typescript
// src/test/mocks/browser.ts
import { setupWorker } from 'msw';
import { handlers } from './handlers';

export const worker = setupWorker(...handlers);
```

---

## Handlers de API

### Handler de Consulta de Logs

```typescript
// src/test/mocks/handlers/audit-logs.handlers.ts
import { rest } from 'msw';
import { mockLogs, mockLogsPaginated } from '../data/audit-logs.data';

export const auditLogsHandlers = [
  // GET /api/v1/audit/logs - Consulta de logs
  rest.get('/api/v1/audit/logs', (req, res, ctx) => {
    const page = Number(req.url.searchParams.get('page')) || 1;
    const pageSize = Number(req.url.searchParams.get('page_size')) || 20;
    const userId = req.url.searchParams.get('user_id');
    const status = req.url.searchParams.get('status');
    const actions = req.url.searchParams.get('actions')?.split(',');
    const resourceType = req.url.searchParams.get('resource_type');
    const search = req.url.searchParams.get('search');

    let filteredLogs = [...mockLogs];

    // Aplica filtros
    if (userId) {
      filteredLogs = filteredLogs.filter(log => log.user_id === userId);
    }

    if (status) {
      filteredLogs = filteredLogs.filter(log => log.status === status);
    }

    if (actions) {
      filteredLogs = filteredLogs.filter(log => actions.includes(log.action));
    }

    if (resourceType) {
      filteredLogs = filteredLogs.filter(log => log.resource_type === resourceType);
    }

    if (search) {
      const searchLower = search.toLowerCase();
      filteredLogs = filteredLogs.filter(log =>
        log.user_name.toLowerCase().includes(searchLower) ||
        log.user_email.toLowerCase().includes(searchLower) ||
        log.ip_address.includes(searchLower)
      );
    }

    // Paginacao
    const totalRecords = filteredLogs.length;
    const totalPages = Math.ceil(totalRecords / pageSize);
    const start = (page - 1) * pageSize;
    const end = start + pageSize;
    const paginatedLogs = filteredLogs.slice(start, end);

    return res(
      ctx.status(200),
      ctx.json({
        data: paginatedLogs,
        pagination: {
          page,
          page_size: pageSize,
          total_records: totalRecords,
          total_pages: totalPages
        },
        filters_applied: {
          date_from: req.url.searchParams.get('date_from') || new Date(Date.now() - 24 * 60 * 60 * 1000).toISOString(),
          date_to: req.url.searchParams.get('date_to') || new Date().toISOString()
        }
      })
    );
  }),

  // GET /api/v1/audit/logs/:id - Detalhe do log
  rest.get('/api/v1/audit/logs/:id', (req, res, ctx) => {
    const { id } = req.params;
    const log = mockLogs.find(l => l.id === id);

    if (!log) {
      return res(
        ctx.status(404),
        ctx.json({
          error: {
            code: 'LOG_NOT_FOUND',
            message: 'Log de auditoria nao encontrado'
          }
        })
      );
    }

    return res(
      ctx.status(200),
      ctx.json({
        ...log,
        session: {
          id: log.session_id,
          ip_address: log.ip_address,
          user_agent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0.0.0',
          device: 'Desktop - Chrome 120'
        },
        changes: {
          old_values: log.old_values,
          new_values: log.new_values
        },
        metadata: {
          request_id: log.request_id,
          duration_ms: log.duration_ms,
          hash: log.hash,
          signature_valid: log.hash !== 'invalid-hash'
        },
        warnings: log.hash === 'invalid-hash' ? [
          {
            code: 'INTEGRITY_CHECK_FAILED',
            message: 'Hash de integridade nao confere',
            severity: 'CRITICAL'
          }
        ] : []
      })
    );
  }),

  // POST /api/v1/audit/logs/export - Exportacao
  rest.post('/api/v1/audit/logs/export', async (req, res, ctx) => {
    const body = await req.json();
    const { filters } = body;

    // Simula estimativa de registros
    const estimatedRecords = mockLogs.length;

    // Verifica limite
    if (estimatedRecords > 100000) {
      return res(
        ctx.status(400),
        ctx.json({
          error: {
            code: 'EXPORT_LIMIT_EXCEEDED',
            message: 'Exportacao excede limite de 100.000 registros',
            limit: 100000,
            estimated: estimatedRecords
          }
        })
      );
    }

    const exportId = `export-${Date.now()}`;

    return res(
      ctx.status(202),
      ctx.json({
        export_id: exportId,
        status: 'PROCESSING',
        format: body.format || 'csv',
        estimated_records: estimatedRecords,
        estimated_time_seconds: Math.ceil(estimatedRecords / 100),
        status_url: `/api/v1/audit/exports/${exportId}/status`,
        download_url: null
      })
    );
  }),

  // GET /api/v1/audit/exports/:id/status - Status da exportacao
  rest.get('/api/v1/audit/exports/:id/status', (req, res, ctx) => {
    const { id } = req.params;

    return res(
      ctx.status(200),
      ctx.json({
        export_id: id,
        status: 'COMPLETED',
        format: 'csv',
        total_records: 150,
        file_size_bytes: 25000,
        created_at: new Date(Date.now() - 60000).toISOString(),
        completed_at: new Date().toISOString(),
        download_url: `/api/v1/audit/exports/${id}/download`,
        expires_at: new Date(Date.now() + 24 * 60 * 60 * 1000).toISOString()
      })
    );
  }),

  // GET /api/v1/audit/exports/:id/download - Download
  rest.get('/api/v1/audit/exports/:id/download', (req, res, ctx) => {
    const csvContent = mockLogs
      .map(log => `${log.id},${log.timestamp},${log.user_name},${log.action},${log.status}`)
      .join('\n');

    return res(
      ctx.status(200),
      ctx.set('Content-Type', 'text/csv'),
      ctx.set('Content-Disposition', `attachment; filename="logs-export-${Date.now()}.csv"`),
      ctx.body(csvContent)
    );
  }),

  // GET /api/v1/audit/logs/resource/:type/:id/history - Historico
  rest.get('/api/v1/audit/logs/resource/:type/:id/history', (req, res, ctx) => {
    const { type, id } = req.params;

    const history = mockLogs.filter(
      log => log.resource_type === type && log.resource_id === id
    );

    return res(
      ctx.status(200),
      ctx.json({
        resource: {
          type,
          id,
          deleted: history.some(h => h.action === 'DELETE'),
          deleted_at: history.find(h => h.action === 'DELETE')?.timestamp
        },
        history: history.sort((a, b) =>
          new Date(a.timestamp).getTime() - new Date(b.timestamp).getTime()
        ),
        total_changes: history.length
      })
    );
  }),

  // GET /api/v1/audit/saved-filters - Listar filtros salvos
  rest.get('/api/v1/audit/saved-filters', (req, res, ctx) => {
    return res(
      ctx.status(200),
      ctx.json({
        data: [
          {
            id: 'filter-1',
            name: 'Meus Erros',
            description: 'Logs de erro das minhas acoes',
            filters: {
              status: 'ERROR',
              user_id: 'current-user'
            },
            shared: false,
            color: '#FF0000',
            owner_id: 'current-user',
            owner: 'current'
          },
          {
            id: 'filter-2',
            name: 'Alteracoes Criticas',
            description: 'Updates em configuracoes',
            filters: {
              action: ['UPDATE', 'DELETE'],
              severity: 'WARNING'
            },
            shared: true,
            color: '#FFA500',
            owner_id: 'admin-user',
            owner: 'admin@email.com'
          }
        ]
      })
    );
  }),

  // POST /api/v1/audit/saved-filters - Salvar filtro
  rest.post('/api/v1/audit/saved-filters', async (req, res, ctx) => {
    const body = await req.json();

    return res(
      ctx.status(201),
      ctx.json({
        id: `filter-${Date.now()}`,
        ...body,
        owner_id: 'current-user',
        created_at: new Date().toISOString()
      })
    );
  }),

  // PUT /api/v1/audit/saved-filters/:id - Atualizar filtro
  rest.put('/api/v1/audit/saved-filters/:id', async (req, res, ctx) => {
    const { id } = req.params;
    const body = await req.json();

    return res(
      ctx.status(200),
      ctx.json({
        id,
        ...body,
        updated_at: new Date().toISOString()
      })
    );
  }),

  // DELETE /api/v1/audit/saved-filters/:id - Deletar filtro
  rest.delete('/api/v1/audit/saved-filters/:id', (req, res, ctx) => {
    return res(
      ctx.status(200),
      ctx.json({
        message: 'Filtro deletado com sucesso'
      })
    );
  })
];
```

---

## Mocks de Dados

### Mock de Logs

```typescript
// src/test/mocks/data/audit-logs.data.ts
import { AuditLog } from '@/types/audit-log.types';

export const mockLogs: AuditLog[] = [
  {
    id: 'log-1',
    timestamp: new Date().toISOString(),
    user_id: 'user-123',
    user_name: 'Joao Silva',
    user_email: 'joao@cartorio.com',
    user_profile: 'Tabeliao',
    session_id: 'session-1',
    ip_address: '192.168.1.100',
    action: 'UPDATE',
    resource_type: 'livro',
    resource_id: 'livro-1',
    resource_name: 'Livro de Notas 001',
    status: 'SUCCESS',
    severity: 'INFO',
    old_values: {
      status: 'ABERTO',
      folhas_usadas: 150
    },
    new_values: {
      status: 'ENCERRADO',
      folhas_usadas: 200
    },
    request_id: 'req-1',
    duration_ms: 120,
    hash: 'sha256-hash-1'
  },
  {
    id: 'log-2',
    timestamp: new Date(Date.now() - 3600000).toISOString(),
    user_id: 'user-456',
    user_name: 'Maria Santos',
    user_email: 'maria@cartorio.com',
    user_profile: 'Escrevente',
    session_id: 'session-2',
    ip_address: '192.168.1.101',
    action: 'CREATE',
    resource_type: 'ato',
    resource_id: 'ato-1',
    resource_name: 'Ato 001/2025',
    status: 'SUCCESS',
    severity: 'INFO',
    old_values: null,
    new_values: {
      tipo: 'ESCRITURA',
      numero: '001/2025'
    },
    request_id: 'req-2',
    duration_ms: 85,
    hash: 'sha256-hash-2'
  },
  {
    id: 'log-3',
    timestamp: new Date(Date.now() - 7200000).toISOString(),
    user_id: 'user-789',
    user_name: 'Pedro Costa',
    user_email: 'pedro@cartorio.com',
    user_profile: 'Auxiliar',
    session_id: 'session-3',
    ip_address: '192.168.1.102',
    action: 'UPDATE',
    resource_type: 'livro',
    resource_id: 'livro-2',
    resource_name: 'Livro de Notas 002',
    status: 'ERROR',
    severity: 'ERROR',
    old_values: {
      status: 'ABERTO'
    },
    new_values: null,
    request_id: 'req-3',
    duration_ms: 250,
    hash: 'sha256-hash-3',
    error_message: 'Falha ao atualizar livro'
  },
  {
    id: 'log-4',
    timestamp: new Date(Date.now() - 10800000).toISOString(),
    user_id: 'user-123',
    user_name: 'Joao Silva',
    user_email: 'joao@cartorio.com',
    user_profile: 'Tabeliao',
    session_id: 'session-1',
    ip_address: '192.168.1.100',
    action: 'DELETE',
    resource_type: 'documento',
    resource_id: 'doc-1',
    resource_name: 'Documento Temporario',
    status: 'SUCCESS',
    severity: 'WARNING',
    old_values: {
      nome: 'Documento Temporario',
      status: 'RASCUNHO'
    },
    new_values: null,
    request_id: 'req-4',
    duration_ms: 95,
    hash: 'sha256-hash-4'
  },
  {
    id: 'log-5',
    timestamp: new Date(Date.now() - 14400000).toISOString(),
    user_id: 'user-456',
    user_name: 'Maria Santos',
    user_email: 'maria@cartorio.com',
    user_profile: 'Escrevente',
    session_id: 'session-2',
    ip_address: '192.168.1.101',
    action: 'LOGIN',
    resource_type: 'usuario',
    resource_id: 'user-456',
    resource_name: 'Maria Santos',
    status: 'SUCCESS',
    severity: 'INFO',
    old_values: null,
    new_values: null,
    request_id: 'req-5',
    duration_ms: 45,
    hash: 'sha256-hash-5'
  },
  {
    id: 'log-6',
    timestamp: new Date(Date.now() - 18000000).toISOString(),
    user_id: 'user-999',
    user_name: 'Usuario Desconhecido',
    user_email: 'unknown@test.com',
    user_profile: 'Guest',
    session_id: 'session-99',
    ip_address: '10.0.0.1',
    action: 'LOGIN',
    resource_type: 'usuario',
    resource_id: 'user-999',
    resource_name: 'Usuario Desconhecido',
    status: 'DENIED',
    severity: 'WARNING',
    old_values: null,
    new_values: null,
    request_id: 'req-6',
    duration_ms: 15,
    hash: 'sha256-hash-6',
    error_message: 'Credenciais invalidas'
  }
];

// Gera logs adicionais para paginacao
export function generateMockLogs(count: number): AuditLog[] {
  const actions = ['CREATE', 'READ', 'UPDATE', 'DELETE', 'LOGIN'];
  const resourceTypes = ['livro', 'ato', 'documento', 'usuario'];
  const statuses = ['SUCCESS', 'ERROR', 'DENIED'];
  const severities = ['INFO', 'WARNING', 'ERROR', 'CRITICAL'];

  return Array.from({ length: count }, (_, i) => ({
    id: `log-generated-${i}`,
    timestamp: new Date(Date.now() - i * 60000).toISOString(),
    user_id: `user-${i % 3}`,
    user_name: ['Joao Silva', 'Maria Santos', 'Pedro Costa'][i % 3],
    user_email: ['joao@cartorio.com', 'maria@cartorio.com', 'pedro@cartorio.com'][i % 3],
    user_profile: ['Tabeliao', 'Escrevente', 'Auxiliar'][i % 3],
    session_id: `session-${i}`,
    ip_address: `192.168.1.${100 + (i % 50)}`,
    action: actions[i % actions.length],
    resource_type: resourceTypes[i % resourceTypes.length],
    resource_id: `resource-${i}`,
    resource_name: `Recurso ${i}`,
    status: statuses[i % statuses.length],
    severity: severities[i % severities.length],
    old_values: i % 2 === 0 ? { campo: 'valor_antigo' } : null,
    new_values: { campo: 'valor_novo' },
    request_id: `req-${i}`,
    duration_ms: 50 + (i % 200),
    hash: `sha256-hash-${i}`
  }));
}

export const mockLogsPaginated = generateMockLogs(150);
```

### Mock de Historico

```typescript
// src/test/mocks/data/history.data.ts
export const mockHistory = [
  {
    id: 'history-1',
    timestamp: '2025-11-01T09:00:00Z',
    action: 'CREATE',
    user_name: 'Admin Sistema',
    changes: {
      new_values: {
        nome: 'Livro de Notas 1',
        status: 'ABERTO',
        folhas_usadas: 0
      }
    }
  },
  {
    id: 'history-2',
    timestamp: '2025-11-15T14:30:00Z',
    action: 'UPDATE',
    user_name: 'Maria Santos',
    changes: {
      old_values: { nome: 'Livro de Notas 1' },
      new_values: { nome: 'Livro de Notas 001' }
    }
  },
  {
    id: 'history-3',
    timestamp: '2025-12-01T10:00:00Z',
    action: 'UPDATE',
    user_name: 'Joao Silva',
    changes: {
      old_values: { status: 'ABERTO', folhas_usadas: 150 },
      new_values: { status: 'ENCERRADO', folhas_usadas: 200 }
    }
  }
];
```

---

## Cenarios de Teste

### Cenario: Erro de Autenticacao (401)

```typescript
// src/test/mocks/scenarios/auth-error.scenario.ts
import { rest } from 'msw';

export const authErrorScenario = [
  rest.get('/api/v1/audit/logs', (req, res, ctx) => {
    return res(
      ctx.status(401),
      ctx.json({
        error: {
          code: 'UNAUTHORIZED',
          message: 'Token de autenticacao nao fornecido'
        }
      })
    );
  })
];
```

### Cenario: Erro de Permissao (403)

```typescript
// src/test/mocks/scenarios/permission-error.scenario.ts
import { rest } from 'msw';

export const permissionErrorScenario = [
  rest.get('/api/v1/audit/logs', (req, res, ctx) => {
    return res(
      ctx.status(403),
      ctx.json({
        error: {
          code: 'FORBIDDEN',
          message: 'Usuario nao possui permissao para consultar logs de auditoria',
          required_permission: 'AUDIT_READ'
        }
      })
    );
  })
];
```

### Cenario: Sem Resultados

```typescript
// src/test/mocks/scenarios/empty-results.scenario.ts
import { rest } from 'msw';

export const emptyResultsScenario = [
  rest.get('/api/v1/audit/logs', (req, res, ctx) => {
    return res(
      ctx.status(200),
      ctx.json({
        data: [],
        pagination: {
          page: 1,
          page_size: 20,
          total_records: 0,
          total_pages: 0
        }
      })
    );
  })
];
```

### Cenario: Muitos Resultados

```typescript
// src/test/mocks/scenarios/many-results.scenario.ts
import { rest } from 'msw';
import { generateMockLogs } from '../data/audit-logs.data';

export const manyResultsScenario = [
  rest.get('/api/v1/audit/logs', (req, res, ctx) => {
    const logs = generateMockLogs(15000);

    return res(
      ctx.status(200),
      ctx.json({
        data: logs.slice(0, 20),
        pagination: {
          page: 1,
          page_size: 20,
          total_records: logs.length,
          total_pages: Math.ceil(logs.length / 20)
        },
        warnings: [
          {
            code: 'RESULT_TRUNCATED',
            message: 'Consulta retornou mais de 10.000 registros. Resultado limitado.'
          }
        ]
      })
    );
  })
];
```

### Cenario: Periodo Muito Amplo

```typescript
// src/test/mocks/scenarios/period-too-large.scenario.ts
import { rest } from 'msw';

export const periodTooLargeScenario = [
  rest.get('/api/v1/audit/logs', (req, res, ctx) => {
    const dateFrom = req.url.searchParams.get('date_from');
    const dateTo = req.url.searchParams.get('date_to');

    if (dateFrom && dateTo) {
      const diffDays = Math.ceil(
        (new Date(dateTo).getTime() - new Date(dateFrom).getTime()) / (1000 * 60 * 60 * 24)
      );

      if (diffDays > 90) {
        return res(
          ctx.status(400),
          ctx.json({
            error: {
              code: 'PERIOD_TOO_LARGE',
              message: 'Periodo maximo de consulta e 90 dias',
              max_days: 90,
              requested_days: diffDays
            }
          })
        );
      }
    }

    return res(ctx.status(200), ctx.json({ data: [], pagination: {} }));
  })
];
```

### Cenario: Hash Invalido

```typescript
// src/test/mocks/scenarios/invalid-hash.scenario.ts
import { rest } from 'msw';

export const invalidHashScenario = [
  rest.get('/api/v1/audit/logs/:id', (req, res, ctx) => {
    return res(
      ctx.status(200),
      ctx.json({
        id: req.params.id,
        timestamp: new Date().toISOString(),
        user_name: 'Joao Silva',
        action: 'UPDATE',
        status: 'SUCCESS',
        metadata: {
          hash: 'invalid-hash',
          hash_calculated: 'correct-hash',
          signature_valid: false
        },
        warnings: [
          {
            code: 'INTEGRITY_CHECK_FAILED',
            message: 'Hash de integridade nao confere. Possivel adulteracao.',
            severity: 'CRITICAL'
          }
        ]
      })
    );
  })
];
```

### Cenario: Exportacao com Limite Excedido

```typescript
// src/test/mocks/scenarios/export-limit-exceeded.scenario.ts
import { rest } from 'msw';

export const exportLimitExceededScenario = [
  rest.post('/api/v1/audit/logs/export', (req, res, ctx) => {
    return res(
      ctx.status(400),
      ctx.json({
        error: {
          code: 'EXPORT_LIMIT_EXCEEDED',
          message: 'Exportacao excede limite de 100.000 registros',
          limit: 100000,
          estimated: 150000
        }
      })
    );
  })
];
```

---

## Uso dos Cenarios

### Aplicar Cenario Especifico em Teste

```typescript
import { server } from '@/test/mocks/server';
import { authErrorScenario } from '@/test/mocks/scenarios/auth-error.scenario';

describe('Teste com cenario especifico', () => {
  it('deve exibir erro de autenticacao', async () => {
    // Aplica cenario
    server.use(...authErrorScenario);

    // Renderiza componente
    render(<AuditLogsPage />);

    // Assertions...
  });
});
```

### Resetar para Cenario Default

```typescript
afterEach(() => {
  server.resetHandlers();
});
```

---

## Fixtures para Storybook

### Story com Loading

```typescript
// src/pages/AuditLogs/AuditLogsPage.stories.tsx
import { AuditLogsPage } from './AuditLogsPage';
import { rest } from 'msw';

export default {
  title: 'Pages/AuditLogsPage',
  component: AuditLogsPage
};

export const Loading = {
  parameters: {
    msw: {
      handlers: [
        rest.get('/api/v1/audit/logs', (req, res, ctx) => {
          return res(ctx.delay('infinite'));
        })
      ]
    }
  }
};
```

### Story com Erro

```typescript
export const Error = {
  parameters: {
    msw: {
      handlers: [
        rest.get('/api/v1/audit/logs', (req, res, ctx) => {
          return res(ctx.status(500), ctx.json({ error: 'Internal Server Error' }));
        })
      ]
    }
  }
};
```

### Story com Dados

```typescript
import { mockLogs } from '@/test/mocks/data/audit-logs.data';

export const WithData = {
  parameters: {
    msw: {
      handlers: [
        rest.get('/api/v1/audit/logs', (req, res, ctx) => {
          return res(
            ctx.json({
              data: mockLogs,
              pagination: {
                page: 1,
                page_size: 20,
                total_records: mockLogs.length,
                total_pages: 1
              }
            })
          );
        })
      ]
    }
  }
};
```

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial - Massa de Teste Frontend (MSW) |
