# Massa de Teste Frontend - RF003

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF003 - Controle de Acesso Granular (RBAC)
**TC Relacionado:** TC-RF003-Frontend
**Tipo:** Frontend (Mocks MSW)

---

## Resumo dos Mocks

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Handlers MSW | 8 | GET /api/roles, POST /api/roles, etc |
| Mocks de Dados | 6 | MOCK-ROLES-LIST, MOCK-PERMISSIONS, etc |
| Mocks de Erro | 4 | MOCK-API-ERROR, MOCK-DUPLICATE-ERROR, etc |

---

## Handlers MSW (Mock Service Worker)

### Setup do MSW

```typescript
// src/mocks/server.ts
import { setupServer } from 'msw/node';
import { handlers } from './handlers';

export const server = setupServer(...handlers);

// src/mocks/browser.ts
import { setupWorker } from 'msw';
import { handlers } from './handlers';

export const worker = setupWorker(...handlers);

// src/mocks/handlers/index.ts
import { rolesHandlers } from './roles';
import { permissionsHandlers } from './permissions';
import { userRolesHandlers } from './userRoles';

export const handlers = [
  ...rolesHandlers,
  ...permissionsHandlers,
  ...userRolesHandlers,
];
```

---

## Mocks de Perfis (Roles)

### MOCK-ROLES-LIST - Lista de Perfis

```typescript
// src/mocks/data/roles.ts
export const mockRolesList = {
  items: [
    {
      id: '550e8400-e29b-41d4-a716-446655440200',
      tenant_id: '550e8400-e29b-41d4-a716-446655440000',
      nome: 'Administrador',
      descricao: 'Acesso total ao sistema',
      is_system: true,
      status: 'ATIVO',
      usuarios_count: 2,
      permissions_count: 18,
      created_at: '2024-01-01T00:00:00Z'
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440201',
      tenant_id: '550e8400-e29b-41d4-a716-446655440000',
      nome: 'Escrevente',
      descricao: 'Operacoes de lavratura',
      is_system: true,
      status: 'ATIVO',
      usuarios_count: 5,
      permissions_count: 9,
      created_at: '2024-01-01T00:00:00Z'
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440202',
      tenant_id: '550e8400-e29b-41d4-a716-446655440000',
      nome: 'Atendente',
      descricao: 'Consultas e atendimento',
      is_system: true,
      status: 'ATIVO',
      usuarios_count: 3,
      permissions_count: 5,
      created_at: '2024-01-01T00:00:00Z'
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440203',
      tenant_id: '550e8400-e29b-41d4-a716-446655440000',
      nome: 'Consulta',
      descricao: 'Somente leitura',
      is_system: true,
      status: 'ATIVO',
      usuarios_count: 2,
      permissions_count: 4,
      created_at: '2024-01-01T00:00:00Z'
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440204',
      tenant_id: '550e8400-e29b-41d4-a716-446655440000',
      nome: 'Financeiro',
      descricao: 'Gestao financeira',
      is_system: true,
      status: 'ATIVO',
      usuarios_count: 1,
      permissions_count: 6,
      created_at: '2024-01-01T00:00:00Z'
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440210',
      tenant_id: '550e8400-e29b-41d4-a716-446655440000',
      nome: 'Auxiliar Operacional',
      descricao: 'Suporte operacional',
      is_system: false,
      status: 'ATIVO',
      usuarios_count: 3,
      permissions_count: 4,
      created_at: '2024-06-01T00:00:00Z'
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440211',
      tenant_id: '550e8400-e29b-41d4-a716-446655440000',
      nome: 'Perfil Teste Exclusao',
      descricao: 'Para testes',
      is_system: false,
      status: 'ATIVO',
      usuarios_count: 0,
      permissions_count: 1,
      created_at: '2024-06-15T00:00:00Z'
    }
  ],
  totalCount: 7,
  page: 1,
  pageSize: 20
};
```

---

### MOCK-ROLE-DETAIL - Detalhes de um Perfil

```typescript
export const mockRoleDetail = {
  id: '550e8400-e29b-41d4-a716-446655440201',
  tenant_id: '550e8400-e29b-41d4-a716-446655440000',
  nome: 'Escrevente',
  descricao: 'Operacoes de lavratura de atos',
  is_system: true,
  status: 'ATIVO',
  usuarios_count: 5,
  permissions: [
    {
      id: '550e8400-e29b-41d4-a716-446655440300',
      code: 'livros.visualizar',
      modulo: 'Livros',
      descricao: 'Visualizar livros'
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440301',
      code: 'livros.criar',
      modulo: 'Livros',
      descricao: 'Criar novos livros'
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440302',
      code: 'livros.editar',
      modulo: 'Livros',
      descricao: 'Editar livros'
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440304',
      code: 'atos.visualizar',
      modulo: 'Atos',
      descricao: 'Visualizar atos'
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440305',
      code: 'atos.lavrar',
      modulo: 'Atos',
      descricao: 'Lavrar novos atos'
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440306',
      code: 'atos.editar',
      modulo: 'Atos',
      descricao: 'Editar atos'
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440308',
      code: 'documentos.visualizar',
      modulo: 'Documentos',
      descricao: 'Visualizar documentos'
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440309',
      code: 'documentos.upload',
      modulo: 'Documentos',
      descricao: 'Upload de documentos'
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440310',
      code: 'documentos.download',
      modulo: 'Documentos',
      descricao: 'Download de documentos'
    }
  ],
  usuarios: [
    { id: 'user-1', nome: 'João Silva' },
    { id: 'user-2', nome: 'Maria Santos' },
    { id: 'user-3', nome: 'Pedro Costa' },
    { id: 'user-4', nome: 'Ana Oliveira' },
    { id: 'user-5', nome: 'Carlos Souza' }
  ],
  created_at: '2024-01-01T00:00:00Z',
  updated_at: '2024-01-01T00:00:00Z'
};
```

---

### MOCK-ROLE-WITH-USERS - Perfil com Usuarios (Para Edicao)

```typescript
export const mockRoleWithUsers = {
  id: '550e8400-e29b-41d4-a716-446655440210',
  tenant_id: '550e8400-e29b-41d4-a716-446655440000',
  nome: 'Auxiliar Operacional',
  descricao: 'Suporte operacional com acesso limitado',
  is_system: false,
  status: 'ATIVO',
  usuarios_count: 3,
  permissions: [
    {
      id: '550e8400-e29b-41d4-a716-446655440300',
      code: 'livros.visualizar',
      modulo: 'Livros',
      descricao: 'Visualizar livros'
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440304',
      code: 'atos.visualizar',
      modulo: 'Atos',
      descricao: 'Visualizar atos'
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440308',
      code: 'documentos.visualizar',
      modulo: 'Documentos',
      descricao: 'Visualizar documentos'
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440309',
      code: 'documentos.upload',
      modulo: 'Documentos',
      descricao: 'Upload de documentos'
    }
  ],
  usuarios: [
    { id: 'user-6', nome: 'Auxiliar 01' },
    { id: 'user-7', nome: 'Auxiliar 02' },
    { id: 'user-8', nome: 'Auxiliar 03' }
  ],
  created_at: '2024-06-01T00:00:00Z',
  updated_at: '2024-06-01T00:00:00Z'
};
```

---

## Mocks de Permissoes

### MOCK-PERMISSIONS - Lista de Permissoes Disponiveis

```typescript
// src/mocks/data/permissions.ts
export const mockPermissions = {
  items: [
    // Livros
    {
      id: '550e8400-e29b-41d4-a716-446655440300',
      code: 'livros.visualizar',
      modulo: 'Livros',
      descricao: 'Visualizar livros',
      ordem: 1
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440301',
      code: 'livros.criar',
      modulo: 'Livros',
      descricao: 'Criar novos livros',
      ordem: 2
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440302',
      code: 'livros.editar',
      modulo: 'Livros',
      descricao: 'Editar livros',
      ordem: 3
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440303',
      code: 'livros.excluir',
      modulo: 'Livros',
      descricao: 'Excluir livros',
      ordem: 4
    },
    // Atos
    {
      id: '550e8400-e29b-41d4-a716-446655440304',
      code: 'atos.visualizar',
      modulo: 'Atos',
      descricao: 'Visualizar atos',
      ordem: 1
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440305',
      code: 'atos.lavrar',
      modulo: 'Atos',
      descricao: 'Lavrar novos atos',
      ordem: 2
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440306',
      code: 'atos.editar',
      modulo: 'Atos',
      descricao: 'Editar atos',
      ordem: 3
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440307',
      code: 'atos.cancelar',
      modulo: 'Atos',
      descricao: 'Cancelar atos',
      ordem: 4
    },
    // Documentos
    {
      id: '550e8400-e29b-41d4-a716-446655440308',
      code: 'documentos.visualizar',
      modulo: 'Documentos',
      descricao: 'Visualizar documentos',
      ordem: 1
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440309',
      code: 'documentos.upload',
      modulo: 'Documentos',
      descricao: 'Upload de documentos',
      ordem: 2
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440310',
      code: 'documentos.download',
      modulo: 'Documentos',
      descricao: 'Download de documentos',
      ordem: 3
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440311',
      code: 'documentos.excluir',
      modulo: 'Documentos',
      descricao: 'Excluir documentos',
      ordem: 4
    },
    // Usuarios
    {
      id: '550e8400-e29b-41d4-a716-446655440312',
      code: 'usuarios.visualizar',
      modulo: 'Usuarios',
      descricao: 'Visualizar usuarios',
      ordem: 1
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440313',
      code: 'usuarios.criar',
      modulo: 'Usuarios',
      descricao: 'Criar usuarios',
      ordem: 2
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440314',
      code: 'usuarios.editar',
      modulo: 'Usuarios',
      descricao: 'Editar usuarios',
      ordem: 3
    },
    // Configuracoes
    {
      id: '550e8400-e29b-41d4-a716-446655440315',
      code: 'config.visualizar',
      modulo: 'Configuracoes',
      descricao: 'Visualizar configuracoes',
      ordem: 1
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440316',
      code: 'config.editar',
      modulo: 'Configuracoes',
      descricao: 'Editar configuracoes',
      ordem: 2
    },
    // Relatorios
    {
      id: '550e8400-e29b-41d4-a716-446655440317',
      code: 'relatorios.exportar',
      modulo: 'Relatorios',
      descricao: 'Exportar relatorios',
      ordem: 1
    }
  ],
  totalCount: 18
};
```

---

## Handlers MSW

### rolesHandlers - Handlers de Perfis

```typescript
// src/mocks/handlers/roles.ts
import { rest } from 'msw';
import { mockRolesList, mockRoleDetail, mockRoleWithUsers } from '../data/roles';

export const rolesHandlers = [
  // GET /api/roles - Listar perfis
  rest.get('/api/roles', (req, res, ctx) => {
    const search = req.url.searchParams.get('search');

    if (search) {
      const filtered = {
        ...mockRolesList,
        items: mockRolesList.items.filter(role =>
          role.nome.toLowerCase().includes(search.toLowerCase())
        )
      };
      filtered.totalCount = filtered.items.length;
      return res(ctx.status(200), ctx.json(filtered));
    }

    return res(ctx.status(200), ctx.json(mockRolesList));
  }),

  // GET /api/roles/:id - Detalhe do perfil
  rest.get('/api/roles/:id', (req, res, ctx) => {
    const { id } = req.params;

    if (id === '550e8400-e29b-41d4-a716-446655440201') {
      return res(ctx.status(200), ctx.json(mockRoleDetail));
    }

    if (id === '550e8400-e29b-41d4-a716-446655440210') {
      return res(ctx.status(200), ctx.json(mockRoleWithUsers));
    }

    return res(ctx.status(404), ctx.json({ message: 'Perfil nao encontrado' }));
  }),

  // POST /api/roles - Criar perfil
  rest.post('/api/roles', async (req, res, ctx) => {
    const body = await req.json();

    // Simular validacao de nome duplicado
    if (body.nome === 'Escrevente') {
      return res(
        ctx.status(409),
        ctx.json({
          error: 'conflict',
          message: 'Ja existe perfil com este nome',
          field: 'nome'
        })
      );
    }

    // Simular validacao de permissoes
    if (!body.permissions || body.permissions.length === 0) {
      return res(
        ctx.status(400),
        ctx.json({
          error: 'bad_request',
          message: 'Selecione ao menos uma permissao',
          field: 'permissions'
        })
      );
    }

    // Sucesso
    const newRole = {
      id: `new-role-${Date.now()}`,
      tenant_id: '550e8400-e29b-41d4-a716-446655440000',
      nome: body.nome,
      descricao: body.descricao || '',
      is_system: false,
      status: 'ATIVO',
      usuarios_count: 0,
      permissions_count: body.permissions.length,
      created_at: new Date().toISOString()
    };

    return res(ctx.delay(300), ctx.status(201), ctx.json(newRole));
  }),

  // PUT /api/roles/:id - Editar perfil
  rest.put('/api/roles/:id', async (req, res, ctx) => {
    const { id } = req.params;
    const body = await req.json();

    // Bloquear edicao de perfil de sistema
    if (id === '550e8400-e29b-41d4-a716-446655440200') {
      return res(
        ctx.status(403),
        ctx.json({
          error: 'forbidden',
          message: 'Perfil de sistema nao pode ser alterado'
        })
      );
    }

    // Sucesso
    const updatedRole = {
      id,
      ...mockRoleWithUsers,
      ...body,
      updated_at: new Date().toISOString()
    };

    return res(ctx.delay(300), ctx.status(200), ctx.json(updatedRole));
  }),

  // DELETE /api/roles/:id - Excluir perfil
  rest.delete('/api/roles/:id', (req, res, ctx) => {
    const { id } = req.params;

    // Bloquear exclusao de perfil de sistema
    if (id === '550e8400-e29b-41d4-a716-446655440200') {
      return res(
        ctx.status(403),
        ctx.json({
          error: 'forbidden',
          message: 'Perfil de sistema nao pode ser excluido'
        })
      );
    }

    // Bloquear exclusao de perfil em uso
    if (id === '550e8400-e29b-41d4-a716-446655440210') {
      return res(
        ctx.status(409),
        ctx.json({
          error: 'conflict',
          message: 'Perfil possui 3 usuarios vinculados. Reatribua-os antes de excluir.',
          usuarios_count: 3
        })
      );
    }

    // Sucesso
    return res(ctx.delay(300), ctx.status(204));
  })
];
```

---

### permissionsHandlers - Handlers de Permissoes

```typescript
// src/mocks/handlers/permissions.ts
import { rest } from 'msw';
import { mockPermissions } from '../data/permissions';

export const permissionsHandlers = [
  // GET /api/permissions - Listar permissoes disponiveis
  rest.get('/api/permissions', (req, res, ctx) => {
    return res(ctx.status(200), ctx.json(mockPermissions));
  })
];
```

---

### userRolesHandlers - Handlers de Atribuicao de Perfis

```typescript
// src/mocks/handlers/userRoles.ts
import { rest } from 'msw';

export const userRolesHandlers = [
  // PUT /api/users/:userId/roles - Atribuir perfis a usuario
  rest.put('/api/users/:userId/roles', async (req, res, ctx) => {
    const { userId } = req.params;
    const body = await req.json();

    // Validar pelo menos uma competencia
    if (!body.roles || Object.keys(body.roles).length === 0) {
      return res(
        ctx.status(400),
        ctx.json({
          error: 'bad_request',
          message: 'Usuario deve ter perfil em pelo menos uma competencia'
        })
      );
    }

    // Sucesso
    return res(
      ctx.delay(300),
      ctx.status(200),
      ctx.json({
        user_id: userId,
        roles: body.roles,
        updated_at: new Date().toISOString()
      })
    );
  }),

  // GET /api/users/:userId/roles - Obter perfis do usuario
  rest.get('/api/users/:userId/roles', (req, res, ctx) => {
    const { userId } = req.params;

    return res(
      ctx.status(200),
      ctx.json({
        user_id: userId,
        roles: {
          NOTAS: {
            role_id: '550e8400-e29b-41d4-a716-446655440201',
            role_name: 'Escrevente',
            permissions: ['livros.visualizar', 'atos.lavrar']
          },
          CIVIL: {
            role_id: '550e8400-e29b-41d4-a716-446655440202',
            role_name: 'Atendente',
            permissions: ['livros.visualizar', 'atos.visualizar']
          }
        }
      })
    );
  })
];
```

---

## Mocks de Erro

### MOCK-API-ERROR - Erro 500 na API

```typescript
// Para usar em testes especificos
import { server } from '@/mocks/server';
import { rest } from 'msw';

// No teste:
server.use(
  rest.get('/api/roles', (req, res, ctx) => {
    return res(ctx.status(500), ctx.json({ message: 'Erro interno do servidor' }));
  })
);
```

---

### MOCK-DUPLICATE-ERROR - Erro de Nome Duplicado

```typescript
// Ja implementado no handler POST /api/roles
// Retorna 409 quando nome === 'Escrevente'
```

---

### MOCK-FORBIDDEN-ERROR - Erro 403 Sem Permissao

```typescript
// Para usar em testes
server.use(
  rest.get('/api/roles', (req, res, ctx) => {
    return res(
      ctx.status(403),
      ctx.json({
        error: 'forbidden',
        message: 'Voce nao tem permissao para acessar esta pagina'
      })
    );
  })
);
```

---

## Setup de Testes

### setupTests.ts

```typescript
// src/setupTests.ts
import '@testing-library/jest-dom';
import { server } from './mocks/server';

// Estabelecer requests interception antes de todos os testes
beforeAll(() => server.listen());

// Resetar handlers apos cada teste
afterEach(() => server.resetHandlers());

// Limpar apos todos os testes
afterAll(() => server.close());
```

---

### TestWrapper - Provider para Testes

```typescript
// src/test-utils/TestWrapper.tsx
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { BrowserRouter } from 'react-router-dom';
import { AuthProvider } from '@/contexts/AuthContext';

const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      retry: false,
      cacheTime: 0
    }
  }
});

export const TestWrapper: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  return (
    <BrowserRouter>
      <QueryClientProvider client={queryClient}>
        <AuthProvider>
          {children}
        </AuthProvider>
      </QueryClientProvider>
    </BrowserRouter>
  );
};

// Helper customizado
export const renderWithProviders = (ui: React.ReactElement) => {
  return render(ui, { wrapper: TestWrapper });
};
```

---

## Matriz de Rastreabilidade

| Mock | Usado em TC | Proposito |
|------|-------------|-----------|
| MOCK-ROLES-LIST | TC-FE-01, TC-FE-02, TC-FE-03 | Lista de perfis |
| MOCK-ROLE-DETAIL | TC-FE-18 | Detalhe de perfil |
| MOCK-PERMISSIONS | TC-FE-09, TC-FE-10 | Lista de permissoes |
| MOCK-ROLE-WITH-USERS | TC-FE-18 | Perfil com usuarios |
| rolesHandlers | Todos os testes | Interceptar requests |
| permissionsHandlers | TC-FE-09, TC-FE-10 | Carregar permissoes |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
