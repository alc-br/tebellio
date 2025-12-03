# Massa de Teste Frontend - RF001

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF001 - Isolamento de Tenant
**TC Relacionado:** TC-RF001-Frontend
**Tipo:** Frontend (Componentes/UI)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Mocks de API | 6 | MT-FE-MOCK-* |
| Contextos React | 2 | MT-FE-CONTEXT-* |
| Dados de Formulario | 4 | MT-FE-FORM-* |
| Tokens de Teste | 2 | MT-FE-TOKEN-* |

---

## Principio de Massa Frontend

> **API sempre MOCKADA.** Usamos MSW (Mock Service Worker) para simular respostas da API.
> Os dados de massa sao para configurar os mocks, nao para inserir no banco.

---

## Mocks de API

### MT-FE-MOCK-SUCCESS - Login bem-sucedido

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-SUCCESS |
| **Endpoint** | POST /auth/login |
| **Status** | 200 OK |
| **Delay** | 0ms |

#### Request Esperado

```json
{
  "email": "admin@cartorio-a.com.br",
  "password": "Admin@123"
}
```

#### Response

```json
{
  "access_token": "eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiI1NTBlODQwMC1lMjliLTQxZDQtYTcxNi00NDY2NTU0NDAwMTAiLCJ0ZW5hbnRfaWQiOiI1NTBlODQwMC1lMjliLTQxZDQtYTcxNi00NDY2NTU0NDAwMDAiLCJlbWFpbCI6ImFkbWluQGNhcnRvcmlvLWEuY29tLmJyIiwicm9sZXMiOlsiQWRtaW4iLCJPcGVyYWRvciJdLCJpYXQiOjE3MzMwNTA4MDAsImV4cCI6MTczMzA1NDQwMH0.signature",
  "refresh_token": "eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "Bearer",
  "expires_in": 3600,
  "user": {
    "id": "550e8400-e29b-41d4-a716-446655440010",
    "email": "admin@cartorio-a.com.br",
    "nome": "Administrador Cartorio A",
    "roles": ["Admin", "Operador"]
  },
  "tenant": {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "nome": "Cartorio do 1o Oficio de Notas",
    "logo": "/tenants/cartorio-a/logo.png"
  }
}
```

#### Configuracao MSW

```typescript
// mocks/handlers.ts
import { rest } from 'msw';

export const handlers = [
  rest.post('/auth/login', (req, res, ctx) => {
    const { email, password } = req.body as { email: string; password: string };

    if (email === 'admin@cartorio-a.com.br' && password === 'Admin@123') {
      return res(
        ctx.status(200),
        ctx.json({
          access_token: 'eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9...',
          refresh_token: 'eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9...',
          token_type: 'Bearer',
          expires_in: 3600,
          user: {
            id: '550e8400-e29b-41d4-a716-446655440010',
            email: 'admin@cartorio-a.com.br',
            nome: 'Administrador Cartorio A',
            roles: ['Admin', 'Operador']
          },
          tenant: {
            id: '550e8400-e29b-41d4-a716-446655440000',
            nome: 'Cartorio do 1o Oficio de Notas',
            logo: '/tenants/cartorio-a/logo.png'
          }
        })
      );
    }

    return res(ctx.status(401), ctx.json({ message: 'Credenciais invalidas' }));
  })
];
```

---

### MT-FE-MOCK-SUCCESS-SLOW - Login bem-sucedido com delay

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-SUCCESS-SLOW |
| **Endpoint** | POST /auth/login |
| **Status** | 200 OK |
| **Delay** | 1000ms |

#### Configuracao MSW

```typescript
rest.post('/auth/login', async (req, res, ctx) => {
  // Simula latencia de rede
  await new Promise(resolve => setTimeout(resolve, 1000));

  return res(
    ctx.status(200),
    ctx.json({
      access_token: 'eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9...',
      // ... mesmo response do MT-FE-MOCK-SUCCESS
    })
  );
})
```

**Uso:** Testar estados de loading (spinner, botao desabilitado)

---

### MT-FE-MOCK-401 - Credenciais invalidas

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-401 |
| **Endpoint** | POST /auth/login |
| **Status** | 401 Unauthorized |
| **Delay** | 0ms |

#### Response

```json
{
  "error": "unauthorized",
  "message": "Credenciais invalidas",
  "code": "AUTH_001"
}
```

#### Configuracao MSW

```typescript
rest.post('/auth/login', (req, res, ctx) => {
  return res(
    ctx.status(401),
    ctx.json({
      error: 'unauthorized',
      message: 'Credenciais invalidas',
      code: 'AUTH_001'
    })
  );
})
```

---

### MT-FE-MOCK-403-TENANT - Tenant suspenso

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-403-TENANT |
| **Endpoint** | POST /auth/login |
| **Status** | 403 Forbidden |
| **Delay** | 0ms |

#### Response

```json
{
  "error": "forbidden",
  "message": "Cartorio suspenso. Entre em contato com o suporte.",
  "code": "TENANT_SUSPENDED",
  "support": {
    "email": "suporte@sistema.com.br",
    "phone": "(11) 99999-9999"
  }
}
```

#### Configuracao MSW

```typescript
rest.post('/auth/login', (req, res, ctx) => {
  return res(
    ctx.status(403),
    ctx.json({
      error: 'forbidden',
      message: 'Cartorio suspenso. Entre em contato com o suporte.',
      code: 'TENANT_SUSPENDED',
      support: {
        email: 'suporte@sistema.com.br',
        phone: '(11) 99999-9999'
      }
    })
  );
})
```

---

### MT-FE-MOCK-401-EXPIRED - Token expirado

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-401-EXPIRED |
| **Endpoint** | GET /api/* |
| **Status** | 401 Unauthorized |
| **Delay** | 0ms |

#### Response

```json
{
  "error": "unauthorized",
  "message": "Token expirado",
  "code": "TOKEN_EXPIRED"
}
```

#### Configuracao MSW

```typescript
rest.get('/api/*', (req, res, ctx) => {
  return res(
    ctx.status(401),
    ctx.json({
      error: 'unauthorized',
      message: 'Token expirado',
      code: 'TOKEN_EXPIRED'
    })
  );
})
```

---

### MT-FE-MOCK-TIMEOUT - Timeout de rede

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-TIMEOUT |
| **Endpoint** | POST /auth/login |
| **Status** | Network Error |
| **Delay** | 30000ms (timeout) |

#### Configuracao MSW

```typescript
rest.post('/auth/login', async (req, res, ctx) => {
  // Simula timeout de rede
  await new Promise(resolve => setTimeout(resolve, 30000));

  // Nunca retorna (ou retorna erro de rede)
  return res.networkError('Connection timed out');
})
```

---

## Contextos React

### MT-FE-CONTEXT-AUTH - Contexto de autenticacao

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-CONTEXT-AUTH |
| **Tipo** | React Context |

#### Valor do Contexto

```typescript
// contexts/AuthContext.tsx

interface AuthContextValue {
  user: {
    id: string;
    email: string;
    nome: string;
    roles: string[];
  } | null;
  tenant: {
    id: string;
    nome: string;
    logo: string | null;
  } | null;
  isAuthenticated: boolean;
  isLoading: boolean;
  login: (email: string, password: string) => Promise<void>;
  logout: () => void;
  refreshToken: () => Promise<void>;
}

// Mock para testes
export const mockAuthContext: AuthContextValue = {
  user: {
    id: '550e8400-e29b-41d4-a716-446655440010',
    email: 'admin@cartorio-a.com.br',
    nome: 'Administrador Cartorio A',
    roles: ['Admin', 'Operador']
  },
  tenant: {
    id: '550e8400-e29b-41d4-a716-446655440000',
    nome: 'Cartorio do 1o Oficio de Notas',
    logo: '/tenants/cartorio-a/logo.png'
  },
  isAuthenticated: true,
  isLoading: false,
  login: jest.fn(),
  logout: jest.fn(),
  refreshToken: jest.fn()
};
```

#### Uso em Testes

```typescript
import { AuthContext, mockAuthContext } from '../contexts/AuthContext';

const renderWithAuth = (ui: React.ReactElement, contextValue = mockAuthContext) => {
  return render(
    <AuthContext.Provider value={contextValue}>
      {ui}
    </AuthContext.Provider>
  );
};

// No teste:
it('deve exibir nome do usuario', () => {
  renderWithAuth(<Header />);
  expect(screen.getByText('Administrador Cartorio A')).toBeInTheDocument();
});
```

---

### MT-FE-CONTEXT-TENANT - Contexto de tenant

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-CONTEXT-TENANT |
| **Tipo** | React Context |

#### Valor do Contexto

```typescript
// contexts/TenantContext.tsx

interface TenantContextValue {
  tenant: {
    id: string;
    nome: string;
    cnpj: string;
    logo: string | null;
    status: 'ATIVO' | 'SUSPENSO';
    plano: 'BASICO' | 'PREMIUM';
    configuracoes: {
      corPrimaria: string;
      corSecundaria: string;
    };
  } | null;
}

// Mock para testes
export const mockTenantContext: TenantContextValue = {
  tenant: {
    id: '550e8400-e29b-41d4-a716-446655440000',
    nome: 'Cartorio do 1o Oficio de Notas',
    cnpj: '12.345.678/0001-01',
    logo: '/tenants/cartorio-a/logo.png',
    status: 'ATIVO',
    plano: 'PREMIUM',
    configuracoes: {
      corPrimaria: '#1976d2',
      corSecundaria: '#dc004e'
    }
  }
};
```

---

## Dados de Formulario

### MT-FE-FORM-VALID - Dados de login validos

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-FORM-VALID |
| **Tipo** | Formulario |

```typescript
export const formDataValid = {
  email: 'admin@cartorio-a.com.br',
  password: 'Admin@123',
  rememberMe: false
};
```

---

### MT-FE-FORM-INVALID-EMAIL - Email invalido

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-FORM-INVALID-EMAIL |
| **Tipo** | Formulario |

```typescript
export const formDataInvalidEmail = {
  email: 'email-invalido',
  password: 'Admin@123',
  rememberMe: false
};

// Variacoes para testes de validacao
export const invalidEmails = [
  'email-sem-arroba',
  '@sem-usuario.com',
  'usuario@',
  'usuario@.com',
  'usuario@dominio',
  ' usuario@cartorio.com.br', // espaco no inicio
  'usuario@cartorio.com.br ', // espaco no fim
  'usuario @cartorio.com.br', // espaco no meio
];
```

---

### MT-FE-FORM-EMPTY - Formulario vazio

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-FORM-EMPTY |
| **Tipo** | Formulario |

```typescript
export const formDataEmpty = {
  email: '',
  password: '',
  rememberMe: false
};
```

---

### MT-FE-FORM-LONG - Dados com tamanho maximo

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-FORM-LONG |
| **Tipo** | Formulario |

```typescript
export const formDataLong = {
  email: 'a'.repeat(240) + '@cartorio.com.br', // 255 caracteres (limite)
  password: 'A'.repeat(100) + '@123', // 104 caracteres
  rememberMe: true
};
```

---

## Tokens de Teste

### MT-FE-TOKEN-VALID - Token valido decodificado

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-TOKEN-VALID |
| **Tipo** | JWT |

#### Token

```
eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiI1NTBlODQwMC1lMjliLTQxZDQtYTcxNi00NDY2NTU0NDAwMTAiLCJ0ZW5hbnRfaWQiOiI1NTBlODQwMC1lMjliLTQxZDQtYTcxNi00NDY2NTU0NDAwMDAiLCJlbWFpbCI6ImFkbWluQGNhcnRvcmlvLWEuY29tLmJyIiwicm9sZXMiOlsiQWRtaW4iLCJPcGVyYWRvciJdLCJpYXQiOjE3MzMwNTA4MDAsImV4cCI6MTczMzA1NDQwMH0.signature
```

#### Payload Decodificado

```json
{
  "sub": "550e8400-e29b-41d4-a716-446655440010",
  "tenant_id": "550e8400-e29b-41d4-a716-446655440000",
  "email": "admin@cartorio-a.com.br",
  "roles": ["Admin", "Operador"],
  "iat": 1733050800,
  "exp": 1733054400
}
```

---

### MT-FE-TOKEN-EXPIRED - Token expirado

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-TOKEN-EXPIRED |
| **Tipo** | JWT |

#### Payload

```json
{
  "sub": "550e8400-e29b-41d4-a716-446655440010",
  "tenant_id": "550e8400-e29b-41d4-a716-446655440000",
  "email": "admin@cartorio-a.com.br",
  "roles": ["Admin", "Operador"],
  "iat": 1600000000,
  "exp": 1600003600
}
```

**Nota:** Token gerado em 2020, ja expirado. Usar para testar fluxo de sessao expirada.

---

## Setup de Testes

### Arquivo de Setup (Jest)

```typescript
// setupTests.ts
import '@testing-library/jest-dom';
import { server } from './mocks/server';

// Inicia MSW antes de todos os testes
beforeAll(() => server.listen({ onUnhandledRequest: 'error' }));

// Reseta handlers apos cada teste
afterEach(() => server.resetHandlers());

// Fecha servidor apos todos os testes
afterAll(() => server.close());

// Mock do localStorage
const localStorageMock = {
  getItem: jest.fn(),
  setItem: jest.fn(),
  removeItem: jest.fn(),
  clear: jest.fn()
};
Object.defineProperty(window, 'localStorage', { value: localStorageMock });
```

### Arquivo de Handlers (MSW)

```typescript
// mocks/handlers.ts
import { rest } from 'msw';

export const handlers = [
  // Login - Sucesso
  rest.post('/auth/login', (req, res, ctx) => {
    const { email, password } = req.body as any;

    // MT-FE-MOCK-SUCCESS
    if (email === 'admin@cartorio-a.com.br' && password === 'Admin@123') {
      return res(ctx.status(200), ctx.json({
        access_token: 'valid-token',
        user: { nome: 'Admin' },
        tenant: { nome: 'Cartorio A' }
      }));
    }

    // MT-FE-MOCK-403-TENANT
    if (email === 'admin@suspenso.com.br') {
      return res(ctx.status(403), ctx.json({
        message: 'Cartorio suspenso. Entre em contato com o suporte.'
      }));
    }

    // MT-FE-MOCK-401 (default)
    return res(ctx.status(401), ctx.json({
      message: 'Credenciais invalidas'
    }));
  }),

  // Refresh Token
  rest.post('/auth/token', (req, res, ctx) => {
    return res(ctx.status(200), ctx.json({
      access_token: 'new-valid-token'
    }));
  }),

  // Health Check
  rest.get('/health', (req, res, ctx) => {
    return res(ctx.status(200), ctx.json({ status: 'healthy' }));
  })
];
```

### Server MSW

```typescript
// mocks/server.ts
import { setupServer } from 'msw/node';
import { handlers } from './handlers';

export const server = setupServer(...handlers);
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-FE-MOCK-SUCCESS | TC-FE-05 | Login bem-sucedido |
| MT-FE-MOCK-SUCCESS-SLOW | TC-FE-03, TC-FE-07 | Testar loading |
| MT-FE-MOCK-401 | TC-FE-04 | Credenciais invalidas |
| MT-FE-MOCK-403-TENANT | TC-FE-05 | Tenant suspenso |
| MT-FE-MOCK-401-EXPIRED | TC-FE-13 | Sessao expirada |
| MT-FE-MOCK-TIMEOUT | TC-FE-12 | Timeout de rede |
| MT-FE-CONTEXT-AUTH | TC-FE-11, TC-FE-12 | Contexto de usuario |
| MT-FE-CONTEXT-TENANT | TC-FE-11, TC-FE-12 | Contexto de tenant |
| MT-FE-FORM-VALID | TC-FE-01 a TC-FE-07 | Dados de formulario |
| MT-FE-FORM-INVALID-EMAIL | TC-FE-06 | Validacao de email |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
