# Casos de Teste Frontend - RF001

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF001 - Isolamento de Tenant
**CN Relacionado:** CN-RF001-Frontend
**MT Relacionado:** MT-RF001-Frontend
**Tipo:** Frontend (Componentes/UI)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Componente Login | 10 | TC-FE-01 a TC-FE-10 |
| Contexto de Tenant | 4 | TC-FE-11 a TC-FE-14 |
| Tratamento de Erros | 5 | TC-FE-15 a TC-FE-19 |
| Acessibilidade | 3 | TC-FE-20 a TC-FE-22 |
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

> **API sempre MOCKADA.** O frontend nao testa regras de negocio do backend.
> Testamos COMO a interface REAGE a diferentes respostas.

---

## Testes do Componente de Login (UC01)

### TC-FE-01 - Renderizacao inicial do formulario de login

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
- Componente LoginForm disponivel
- Nenhum mock de API necessario

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Renderizar componente | `<LoginForm />` | Componente monta sem erros |
| 2 | Buscar campo email | `getByLabelText('Email')` | Campo existe no DOM |
| 3 | Buscar campo senha | `getByLabelText('Senha')` | Campo existe no DOM |
| 4 | Buscar botao | `getByRole('button', { name: /entrar/i })` | Botao existe e esta habilitado |
| 5 | Buscar checkbox | `getByRole('checkbox')` | Checkbox existe e esta desmarcado |

#### Codigo de Teste

```typescript
import { render, screen } from '@testing-library/react';
import { LoginForm } from './LoginForm';

describe('LoginForm', () => {
  it('deve renderizar formulario completo', () => {
    render(<LoginForm />);

    expect(screen.getByLabelText(/email/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/senha/i)).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /entrar/i })).toBeEnabled();
    expect(screen.getByRole('checkbox')).not.toBeChecked();
    expect(screen.getByText(/esqueci minha senha/i)).toBeInTheDocument();
  });
});
```

#### Criterios de Aprovacao
- [ ] Todos os elementos do formulario visiveis
- [ ] Botao habilitado inicialmente
- [ ] Checkbox desmarcado por padrao
- [ ] Teste executa em menos de 100ms

---

### TC-FE-02 - Toggle de visibilidade da senha

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-02 |
| **Cenario** | CN-FE-03 |
| **Massa** | N/A |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Framework** | Jest + React Testing Library |
| **Status** | Pendente |

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Renderizar componente | `<LoginForm />` | Componente monta |
| 2 | Verificar tipo inicial | Campo senha | type="password" |
| 3 | Clicar no icone | Botao de toggle | Click |
| 4 | Verificar novo tipo | Campo senha | type="text" |
| 5 | Clicar novamente | Botao de toggle | type="password" |

#### Codigo de Teste

```typescript
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { LoginForm } from './LoginForm';

describe('LoginForm - Toggle Senha', () => {
  it('deve alternar visibilidade da senha', async () => {
    const user = userEvent.setup();
    render(<LoginForm />);

    const senhaInput = screen.getByLabelText(/senha/i);
    const toggleButton = screen.getByRole('button', { name: /mostrar senha/i });

    // Estado inicial: senha mascarada
    expect(senhaInput).toHaveAttribute('type', 'password');

    // Apos click: senha visivel
    await user.click(toggleButton);
    expect(senhaInput).toHaveAttribute('type', 'text');

    // Apos segundo click: senha mascarada novamente
    await user.click(toggleButton);
    expect(senhaInput).toHaveAttribute('type', 'password');
  });
});
```

#### Criterios de Aprovacao
- [ ] Campo inicia com type="password"
- [ ] Toggle alterna para type="text"
- [ ] Toggle volta para type="password"

---

### TC-FE-03 - Estado de loading durante submissao

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-03 |
| **Cenario** | CN-FE-04 |
| **Massa** | MT-FE-MOCK-SUCCESS |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Framework** | Jest + MSW |
| **Status** | Pendente |

#### Pre-condicoes
- MSW configurado para simular delay de 1 segundo
- Mock retorna sucesso apos delay

#### Codigo de Teste

```typescript
import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { rest } from 'msw';
import { setupServer } from 'msw/node';
import { LoginForm } from './LoginForm';

const server = setupServer(
  rest.post('/auth/login', async (req, res, ctx) => {
    await new Promise(r => setTimeout(r, 1000)); // Delay de 1s
    return res(ctx.json({ access_token: 'token123' }));
  })
);

beforeAll(() => server.listen());
afterEach(() => server.resetHandlers());
afterAll(() => server.close());

describe('LoginForm - Loading State', () => {
  it('deve mostrar loading durante submissao', async () => {
    const user = userEvent.setup();
    render(<LoginForm />);

    // Preencher formulario
    await user.type(screen.getByLabelText(/email/i), 'admin@cartorio.com.br');
    await user.type(screen.getByLabelText(/senha/i), 'Admin@123');

    // Submeter
    await user.click(screen.getByRole('button', { name: /entrar/i }));

    // Verificar estado de loading
    expect(screen.getByRole('button')).toBeDisabled();
    expect(screen.getByText(/entrando/i)).toBeInTheDocument();
    expect(screen.getByRole('progressbar')).toBeInTheDocument(); // Spinner

    // Aguardar conclusao
    await waitFor(() => {
      expect(screen.getByRole('button')).toBeEnabled();
    }, { timeout: 2000 });
  });
});
```

#### Criterios de Aprovacao
- [ ] Botao fica desabilitado durante loading
- [ ] Texto muda para "Entrando..."
- [ ] Spinner visivel durante loading
- [ ] Botao volta ao normal apos resposta

---

### TC-FE-04 - Exibicao de erro para credenciais invalidas

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-04 |
| **Cenario** | CN-FE-09 |
| **Massa** | MT-FE-MOCK-401 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Framework** | Jest + MSW |
| **Status** | Pendente |

#### Pre-condicoes
- MSW configurado para retornar 401

#### Codigo de Teste

```typescript
import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { rest } from 'msw';
import { setupServer } from 'msw/node';
import { LoginForm } from './LoginForm';

const server = setupServer(
  rest.post('/auth/login', (req, res, ctx) => {
    return res(
      ctx.status(401),
      ctx.json({ error: 'unauthorized', message: 'Credenciais invalidas' })
    );
  })
);

beforeAll(() => server.listen());
afterEach(() => server.resetHandlers());
afterAll(() => server.close());

describe('LoginForm - Erro 401', () => {
  it('deve exibir mensagem de credenciais invalidas', async () => {
    const user = userEvent.setup();
    render(<LoginForm />);

    // Preencher formulario
    await user.type(screen.getByLabelText(/email/i), 'admin@cartorio.com.br');
    await user.type(screen.getByLabelText(/senha/i), 'SenhaErrada');

    // Submeter
    await user.click(screen.getByRole('button', { name: /entrar/i }));

    // Verificar erro
    await waitFor(() => {
      expect(screen.getByRole('alert')).toHaveTextContent('Credenciais invalidas');
    });

    // Formulario permanece preenchido (exceto senha)
    expect(screen.getByLabelText(/email/i)).toHaveValue('admin@cartorio.com.br');
    expect(screen.getByLabelText(/senha/i)).toHaveValue(''); // Senha limpa

    // Botao volta ao normal
    expect(screen.getByRole('button', { name: /entrar/i })).toBeEnabled();
  });
});
```

#### Criterios de Aprovacao
- [ ] Alerta de erro visivel
- [ ] Mensagem correta exibida
- [ ] Campo senha limpo por seguranca
- [ ] Email permanece preenchido

---

### TC-FE-05 - Exibicao de erro para tenant suspenso

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-05 |
| **Cenario** | CN-FE-10 |
| **Massa** | MT-FE-MOCK-403-TENANT |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Framework** | Jest + MSW |
| **Status** | Pendente |

#### Pre-condicoes
- MSW configurado para retornar 403 com mensagem de tenant suspenso

#### Codigo de Teste

```typescript
const server = setupServer(
  rest.post('/auth/login', (req, res, ctx) => {
    return res(
      ctx.status(403),
      ctx.json({
        error: 'forbidden',
        message: 'Cartorio suspenso. Entre em contato com o suporte.'
      })
    );
  })
);

describe('LoginForm - Tenant Suspenso', () => {
  it('deve exibir modal de tenant suspenso', async () => {
    const user = userEvent.setup();
    render(<LoginForm />);

    // Preencher e submeter
    await user.type(screen.getByLabelText(/email/i), 'admin@suspenso.com.br');
    await user.type(screen.getByLabelText(/senha/i), 'Admin@123');
    await user.click(screen.getByRole('button', { name: /entrar/i }));

    // Verificar modal
    await waitFor(() => {
      expect(screen.getByRole('dialog')).toBeInTheDocument();
    });

    expect(screen.getByText(/cartorio suspenso/i)).toBeInTheDocument();
    expect(screen.getByText(/entre em contato com o suporte/i)).toBeInTheDocument();
  });
});
```

#### Criterios de Aprovacao
- [ ] Modal de erro aparece
- [ ] Mensagem completa exibida
- [ ] Informacoes de suporte visiveis

---

### TC-FE-06 - Validacao de email em tempo real

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-06 |
| **Cenario** | CN-FE-13 |
| **Massa** | N/A |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Framework** | Jest + React Testing Library |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
describe('LoginForm - Validacao Email', () => {
  it('deve mostrar erro para email invalido', async () => {
    const user = userEvent.setup();
    render(<LoginForm />);

    const emailInput = screen.getByLabelText(/email/i);

    // Digitar email invalido
    await user.type(emailInput, 'email-invalido');
    await user.tab(); // Blur

    // Verificar erro
    expect(emailInput).toHaveAttribute('aria-invalid', 'true');
    expect(screen.getByText(/email invalido/i)).toBeInTheDocument();

    // Corrigir email
    await user.clear(emailInput);
    await user.type(emailInput, 'valido@cartorio.com.br');
    await user.tab();

    // Erro deve desaparecer
    expect(emailInput).toHaveAttribute('aria-invalid', 'false');
    expect(screen.queryByText(/email invalido/i)).not.toBeInTheDocument();
  });
});
```

#### Criterios de Aprovacao
- [ ] Erro aparece para email invalido
- [ ] aria-invalid atualizado corretamente
- [ ] Erro desaparece ao corrigir

---

### TC-FE-07 - Prevencao de multiplos submits

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-07 |
| **Cenario** | CN-FE-17 |
| **Massa** | MT-FE-MOCK-SUCCESS-SLOW |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Framework** | Jest + MSW |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
describe('LoginForm - Multiplos Clicks', () => {
  it('deve enviar apenas uma requisicao mesmo com multiplos clicks', async () => {
    let requestCount = 0;

    server.use(
      rest.post('/auth/login', async (req, res, ctx) => {
        requestCount++;
        await new Promise(r => setTimeout(r, 500));
        return res(ctx.json({ access_token: 'token' }));
      })
    );

    const user = userEvent.setup();
    render(<LoginForm />);

    // Preencher formulario
    await user.type(screen.getByLabelText(/email/i), 'admin@cartorio.com.br');
    await user.type(screen.getByLabelText(/senha/i), 'Admin@123');

    const button = screen.getByRole('button', { name: /entrar/i });

    // Multiplos clicks rapidos
    await user.click(button);
    await user.click(button);
    await user.click(button);

    // Aguardar conclusao
    await waitFor(() => {
      expect(button).toBeEnabled();
    }, { timeout: 2000 });

    // Apenas 1 requisicao deve ter sido feita
    expect(requestCount).toBe(1);
  });
});
```

#### Criterios de Aprovacao
- [ ] Apenas 1 requisicao enviada
- [ ] Botao desabilitado apos primeiro click

---

## Testes de Contexto de Tenant (UC02)

### TC-FE-11 - Exibicao do nome do tenant no header

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-11 |
| **Cenario** | CN-FE-07 |
| **Massa** | MT-FE-CONTEXT |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Framework** | Jest + React Testing Library |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { TenantProvider } from '../contexts/TenantContext';
import { Header } from './Header';

const mockTenant = {
  id: 'tenant-123',
  nome: 'Cartorio 1o Oficio de Notas',
  logo: '/logo.png'
};

describe('Header - Tenant Info', () => {
  it('deve exibir nome do tenant no header', () => {
    render(
      <TenantProvider value={{ tenant: mockTenant }}>
        <Header />
      </TenantProvider>
    );

    expect(screen.getByText('Cartorio 1o Oficio de Notas')).toBeInTheDocument();
    expect(screen.getByAltText(/logo/i)).toHaveAttribute('src', '/logo.png');
  });
});
```

#### Criterios de Aprovacao
- [ ] Nome do tenant visivel
- [ ] Logo do tenant exibida (se configurada)

---

### TC-FE-12 - Ausencia de seletor de tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-12 |
| **Cenario** | CN-FE-08 |
| **Massa** | N/A |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Framework** | Jest + React Testing Library |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
describe('Header - Seguranca Tenant', () => {
  it('nao deve existir seletor de tenant', () => {
    render(
      <TenantProvider value={{ tenant: mockTenant }}>
        <Header />
      </TenantProvider>
    );

    // NAO deve existir dropdown ou seletor de tenant
    expect(screen.queryByRole('combobox', { name: /tenant/i })).not.toBeInTheDocument();
    expect(screen.queryByText(/trocar cartorio/i)).not.toBeInTheDocument();
    expect(screen.queryByText(/selecionar/i)).not.toBeInTheDocument();
  });
});
```

#### Criterios de Aprovacao
- [ ] Nenhum seletor de tenant presente
- [ ] Nenhum link "Trocar cartorio"

---

### TC-FE-13 - Tratamento de sessao expirada

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-13 |
| **Cenario** | CN-FE-15 |
| **Massa** | MT-FE-MOCK-401-EXPIRED |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Framework** | Jest + MSW |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
describe('App - Sessao Expirada', () => {
  it('deve mostrar modal e redirecionar para login', async () => {
    const mockNavigate = jest.fn();

    // Mock de qualquer requisicao retornando 401
    server.use(
      rest.get('/api/*', (req, res, ctx) => {
        return res(
          ctx.status(401),
          ctx.json({ message: 'Token expirado' })
        );
      })
    );

    render(
      <AuthProvider>
        <Router>
          <Dashboard />
        </Router>
      </AuthProvider>
    );

    // Aguardar modal de sessao expirada
    await waitFor(() => {
      expect(screen.getByRole('dialog')).toBeInTheDocument();
    });

    expect(screen.getByText(/sua sessao expirou/i)).toBeInTheDocument();

    // Clicar em fazer login novamente
    await userEvent.click(screen.getByRole('button', { name: /fazer login/i }));

    // Verificar limpeza de token
    expect(localStorage.getItem('access_token')).toBeNull();
  });
});
```

#### Criterios de Aprovacao
- [ ] Modal de sessao expirada aparece
- [ ] Token removido do storage
- [ ] Redirecionamento para login

---

## Testes de Acessibilidade

### TC-FE-20 - Navegacao por teclado

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-20 |
| **Cenario** | CN-FE-20 |
| **Massa** | N/A |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Framework** | Jest + React Testing Library |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
describe('LoginForm - Acessibilidade', () => {
  it('deve permitir navegacao completa por teclado', async () => {
    const user = userEvent.setup();
    render(<LoginForm />);

    // Tab para cada elemento
    await user.tab();
    expect(screen.getByLabelText(/email/i)).toHaveFocus();

    await user.tab();
    expect(screen.getByLabelText(/senha/i)).toHaveFocus();

    await user.tab();
    expect(screen.getByRole('checkbox')).toHaveFocus();

    await user.tab();
    expect(screen.getByRole('button', { name: /entrar/i })).toHaveFocus();
  });
});
```

#### Criterios de Aprovacao
- [ ] Ordem de tabulacao logica
- [ ] Todos os elementos interativos acessiveis

---

### TC-FE-21 - Atributos ARIA corretos

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-21 |
| **Cenario** | CN-FE-21 |
| **Massa** | N/A |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Framework** | Jest + jest-axe |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { axe, toHaveNoViolations } from 'jest-axe';

expect.extend(toHaveNoViolations);

describe('LoginForm - ARIA', () => {
  it('nao deve ter violacoes de acessibilidade', async () => {
    const { container } = render(<LoginForm />);
    const results = await axe(container);
    expect(results).toHaveNoViolations();
  });

  it('deve ter labels associados aos campos', () => {
    render(<LoginForm />);

    const emailInput = screen.getByLabelText(/email/i);
    const senhaInput = screen.getByLabelText(/senha/i);

    expect(emailInput).toHaveAttribute('aria-required', 'true');
    expect(senhaInput).toHaveAttribute('aria-required', 'true');
  });
});
```

#### Criterios de Aprovacao
- [ ] Zero violacoes de acessibilidade
- [ ] Labels associados corretamente

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | UC |
|---------------|---------|-------|-----|
| TC-FE-01 | CN-FE-01 | N/A | UC01 |
| TC-FE-02 | CN-FE-03 | N/A | UC01 |
| TC-FE-03 | CN-FE-04 | MT-FE-MOCK-SUCCESS | UC01 |
| TC-FE-04 | CN-FE-09 | MT-FE-MOCK-401 | UC01 |
| TC-FE-05 | CN-FE-10 | MT-FE-MOCK-403-TENANT | UC01 |
| TC-FE-06 | CN-FE-13 | N/A | UC01 |
| TC-FE-07 | CN-FE-17 | MT-FE-MOCK-SUCCESS-SLOW | UC01 |
| TC-FE-11 | CN-FE-07 | MT-FE-CONTEXT | UC02 |
| TC-FE-12 | CN-FE-08 | N/A | UC02 |
| TC-FE-13 | CN-FE-15 | MT-FE-MOCK-401-EXPIRED | UC02 |
| TC-FE-20 | CN-FE-20 | N/A | UC01 |
| TC-FE-21 | CN-FE-21 | N/A | UC01 |

---

## Resultados de Execucao

### Execucao: [DATA]

| Caso de Teste | Status | Tempo | Observacao |
|---------------|--------|-------|------------|
| TC-FE-01 | - | - | - |
| TC-FE-02 | - | - | - |
| TC-FE-03 | - | - | - |
| TC-FE-04 | - | - | - |
| TC-FE-05 | - | - | - |
| TC-FE-06 | - | - | - |
| TC-FE-07 | - | - | - |
| TC-FE-11 | - | - | - |
| TC-FE-12 | - | - | - |
| TC-FE-13 | - | - | - |
| TC-FE-20 | - | - | - |
| TC-FE-21 | - | - | - |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
