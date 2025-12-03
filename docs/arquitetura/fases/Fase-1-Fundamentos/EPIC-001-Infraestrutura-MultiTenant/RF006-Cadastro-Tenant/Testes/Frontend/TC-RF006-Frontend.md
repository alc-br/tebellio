# Casos de Teste Frontend - RF006

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF006 - Cadastro de Tenant
**CN Relacionado:** CN-RF006-Frontend
**MT Relacionado:** MT-RF006-Frontend
**Tipo:** Frontend (Componentes/UI)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Listagem de Tenants | 5 | TC-FE-01 a TC-FE-05 |
| Formulario de Criacao | 8 | TC-FE-06 a TC-FE-13 |
| Visualizacao de Tenant | 3 | TC-FE-14 a TC-FE-16 |
| Edicao de Tenant | 3 | TC-FE-17 a TC-FE-19 |
| Ativacao de Tenant | 3 | TC-FE-20 a TC-FE-22 |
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

## Testes de Listagem de Tenants (UC01)

### TC-FE-01 - Renderizacao da lista vazia

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-01 |
| **Cenario** | CN-FE-01 |
| **Massa** | MT-FE-MOCK-EMPTY |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Framework** | Jest + React Testing Library + MSW |
| **Status** | Pendente |

#### Pre-condicoes
- MSW configurado para retornar array vazio
- Componente TenantListPage disponivel

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Renderizar componente | `<TenantListPage />` | Componente monta |
| 2 | Verificar mensagem | - | "Nenhum cartorio cadastrado" visivel |
| 3 | Verificar botao | - | "Novo Cartorio" habilitado |
| 4 | Verificar filtros | - | Filtros desabilitados |

#### Codigo de Teste

```typescript
import { render, screen } from '@testing-library/react';
import { TenantListPage } from './TenantListPage';
import { server } from '../mocks/server';
import { rest } from 'msw';

describe('TenantListPage - Lista Vazia', () => {
  beforeAll(() => {
    server.use(
      rest.get('/admin/tenants', (req, res, ctx) => {
        return res(ctx.json({
          items: [],
          totalCount: 0,
          page: 1,
          pageSize: 20
        }));
      })
    );
  });

  it('TC-FE-01: deve exibir mensagem de lista vazia', async () => {
    render(<TenantListPage />);

    // Aguardar mensagem de lista vazia
    expect(await screen.findByText(/nenhum cartorio cadastrado/i)).toBeInTheDocument();

    // Botao de novo cartorio visivel
    expect(screen.getByRole('button', { name: /novo cartorio/i })).toBeEnabled();

    // Filtros existem mas podem estar desabilitados
    expect(screen.getByLabelText(/status/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/plano/i)).toBeInTheDocument();
  });
});
```

#### Criterios de Aprovacao
- [ ] Mensagem de lista vazia exibida
- [ ] Botao "Novo Cartorio" visivel e habilitado
- [ ] Nenhuma tabela ou skeleton visivel
- [ ] Teste executa em menos de 200ms

---

### TC-FE-02 - Renderizacao da tabela com dados

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-02 |
| **Cenario** | CN-FE-02 |
| **Massa** | MT-FE-MOCK-LIST |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Framework** | Jest + React Testing Library + MSW |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { render, screen, within } from '@testing-library/react';
import { TenantListPage } from './TenantListPage';
import { mockTenantList } from '../mocks/fixtures';

describe('TenantListPage - Tabela com Dados', () => {
  it('TC-FE-02: deve renderizar tabela com tenants', async () => {
    render(<TenantListPage />);

    // Aguardar carregamento da tabela
    const table = await screen.findByRole('table');
    expect(table).toBeInTheDocument();

    // Verificar colunas do header
    expect(screen.getByText('CNS')).toBeInTheDocument();
    expect(screen.getByText('Razao Social')).toBeInTheDocument();
    expect(screen.getByText('CNPJ')).toBeInTheDocument();
    expect(screen.getByText('Plano')).toBeInTheDocument();
    expect(screen.getByText('Status')).toBeInTheDocument();
    expect(screen.getByText('Data Cadastro')).toBeInTheDocument();

    // Verificar dados de um tenant especifico
    const firstRow = screen.getByText('CNS123').closest('tr');
    expect(within(firstRow).getByText('Cartorio 1o Oficio')).toBeInTheDocument();
    expect(within(firstRow).getByText('12.345.678/0001-01')).toBeInTheDocument();

    // Verificar badge de status
    const statusBadge = within(firstRow).getByTestId('status-badge');
    expect(statusBadge).toHaveClass('badge-pending'); // ou verificar cor
    expect(statusBadge).toHaveTextContent('Pendente');

    // Verificar acoes
    expect(within(firstRow).getByRole('button', { name: /visualizar/i })).toBeInTheDocument();
    expect(within(firstRow).getByRole('button', { name: /editar/i })).toBeInTheDocument();
  });
});
```

#### Criterios de Aprovacao
- [ ] Tabela renderizada com todas as colunas
- [ ] CNPJ formatado corretamente
- [ ] Badges de status com cores corretas
- [ ] Botoes de acao visiveis em cada linha

---

### TC-FE-03 - Filtragem por status

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-03 |
| **Cenario** | CN-FE-03 |
| **Massa** | MT-FE-MOCK-FILTER-STATUS |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Framework** | Jest + React Testing Library + MSW |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { TenantListPage } from './TenantListPage';
import { server } from '../mocks/server';
import { rest } from 'msw';

describe('TenantListPage - Filtro Status', () => {
  it('TC-FE-03: deve filtrar tenants por status', async () => {
    const user = userEvent.setup();

    // Mock para capturar requisicao filtrada
    let lastRequestUrl = '';
    server.use(
      rest.get('/admin/tenants', (req, res, ctx) => {
        lastRequestUrl = req.url.toString();
        const status = req.url.searchParams.get('status');

        if (status === 'ACTIVE') {
          return res(ctx.json({
            items: [
              { id: '1', cns: 'CNS001', status: 'ACTIVE', razao_social: 'Ativo 1' }
            ],
            totalCount: 1
          }));
        }

        return res(ctx.json({ items: [], totalCount: 0 }));
      })
    );

    render(<TenantListPage />);

    // Aguardar carregamento inicial
    await screen.findByRole('table');

    // Clicar no filtro de status
    const statusFilter = screen.getByLabelText(/status/i);
    await user.click(statusFilter);
    await user.selectOptions(statusFilter, 'ACTIVE');

    // Verificar que requisicao foi feita com filtro
    await waitFor(() => {
      expect(lastRequestUrl).toContain('status=ACTIVE');
    });

    // Verificar que apenas tenants ativos aparecem
    expect(screen.getByText('Ativo 1')).toBeInTheDocument();
    expect(screen.queryByText('Pendente 1')).not.toBeInTheDocument();
  });
});
```

#### Criterios de Aprovacao
- [ ] Select de status funciona
- [ ] Requisicao enviada com parametro correto
- [ ] Tabela atualizada com dados filtrados
- [ ] Loading state exibido durante filtragem

---

### TC-FE-04 - Busca com debounce

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-04 |
| **Cenario** | CN-FE-04 |
| **Massa** | MT-FE-MOCK-SEARCH |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Framework** | Jest + React Testing Library + MSW |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { TenantListPage } from './TenantListPage';

describe('TenantListPage - Busca', () => {
  it('TC-FE-04: deve buscar com debounce de 500ms', async () => {
    jest.useFakeTimers();
    const user = userEvent.setup({ delay: null });

    let requestCount = 0;
    server.use(
      rest.get('/admin/tenants', (req, res, ctx) => {
        requestCount++;
        const search = req.url.searchParams.get('search');
        return res(ctx.json({
          items: search ? [{ id: '1', razao_social: `Resultado para ${search}` }] : [],
          totalCount: search ? 1 : 0
        }));
      })
    );

    render(<TenantListPage />);
    await screen.findByRole('table');

    const searchInput = screen.getByPlaceholderText(/buscar por cns/i);

    // Digitar rapidamente
    await user.type(searchInput, 'CNS123');

    // Nao deve ter enviado requisicao ainda
    expect(requestCount).toBe(1); // Apenas a inicial

    // Avançar o debounce
    jest.advanceTimersByTime(500);

    // Agora deve ter enviado
    await waitFor(() => {
      expect(requestCount).toBe(2);
    });

    // Verificar resultado da busca
    expect(await screen.findByText(/resultado para CNS123/i)).toBeInTheDocument();

    jest.useRealTimers();
  });
});
```

#### Criterios de Aprovacao
- [ ] Debounce de 500ms implementado
- [ ] Apenas 1 requisicao apos parar de digitar
- [ ] Loading state durante busca
- [ ] Resultados exibidos corretamente

---

### TC-FE-05 - Paginacao funcional

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-05 |
| **Cenario** | CN-FE-05 |
| **Massa** | MT-FE-MOCK-PAGINATION |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Framework** | Jest + React Testing Library + MSW |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { TenantListPage } from './TenantListPage';

describe('TenantListPage - Paginacao', () => {
  it('TC-FE-05: deve navegar entre paginas', async () => {
    const user = userEvent.setup();

    server.use(
      rest.get('/admin/tenants', (req, res, ctx) => {
        const page = parseInt(req.url.searchParams.get('page') || '1');
        return res(ctx.json({
          items: Array(20).fill(null).map((_, i) => ({
            id: `${page}-${i}`,
            cns: `CNS-P${page}-${i}`,
            razao_social: `Cartorio Pagina ${page} Item ${i}`
          })),
          totalCount: 50,
          page,
          pageSize: 20
        }));
      })
    );

    render(<TenantListPage />);

    // Aguardar pagina 1
    await screen.findByText(/cartorio pagina 1 item 0/i);

    // Verificar indicador de paginacao
    expect(screen.getByText(/mostrando 1-20 de 50/i)).toBeInTheDocument();

    // Clicar em proxima pagina
    const nextButton = screen.getByRole('button', { name: /proxima/i });
    await user.click(nextButton);

    // Aguardar pagina 2
    await waitFor(() => {
      expect(screen.getByText(/cartorio pagina 2 item 0/i)).toBeInTheDocument();
    });

    // Verificar que itens da pagina 1 sumiram
    expect(screen.queryByText(/cartorio pagina 1 item 0/i)).not.toBeInTheDocument();

    // Verificar novo indicador
    expect(screen.getByText(/mostrando 21-40 de 50/i)).toBeInTheDocument();
  });
});
```

#### Criterios de Aprovacao
- [ ] Botoes de paginacao visiveis
- [ ] Navegacao entre paginas funciona
- [ ] Indicador de registros correto
- [ ] Scroll volta ao topo ao mudar pagina

---

## Testes de Formulario de Criacao (UC02)

### TC-FE-06 - Renderizacao inicial do formulario

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-06 |
| **Cenario** | CN-FE-06 |
| **Massa** | N/A |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Framework** | Jest + React Testing Library |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { render, screen } from '@testing-library/react';
import { TenantFormPage } from './TenantFormPage';

describe('TenantFormPage - Renderizacao', () => {
  it('TC-FE-06: deve renderizar formulario completo', () => {
    render(<TenantFormPage />);

    // Verificar campos obrigatorios
    expect(screen.getByLabelText(/cnpj/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/razao social/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/cns/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/email/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/cep/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/plano/i)).toBeInTheDocument();

    // Verificar asteriscos de obrigatoriedade
    expect(screen.getByText(/cnpj/i).closest('label')).toHaveTextContent('*');

    // Verificar botoes
    expect(screen.getByRole('button', { name: /salvar/i })).toBeEnabled();
    expect(screen.getByRole('button', { name: /cancelar/i })).toBeEnabled();

    // Verificar agrupamentos
    expect(screen.getByText(/dados cadastrais/i)).toBeInTheDocument();
    expect(screen.getByText(/contato/i)).toBeInTheDocument();
    expect(screen.getByText(/endereco/i)).toBeInTheDocument();
  });
});
```

#### Criterios de Aprovacao
- [ ] Todos os campos renderizados
- [ ] Campos obrigatorios marcados
- [ ] Botoes habilitados
- [ ] Agrupamentos visuais corretos

---

### TC-FE-07 - Mascara de CNPJ aplicada

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-07 |
| **Cenario** | CN-FE-07 |
| **Massa** | N/A |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Framework** | Jest + React Testing Library |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { TenantFormPage } from './TenantFormPage';

describe('TenantFormPage - Mascara CNPJ', () => {
  it('TC-FE-07: deve aplicar mascara de CNPJ', async () => {
    const user = userEvent.setup();
    render(<TenantFormPage />);

    const cnpjInput = screen.getByLabelText(/cnpj/i);

    // Digitar apenas numeros
    await user.type(cnpjInput, '12345678000101');

    // Verificar formatacao aplicada
    expect(cnpjInput).toHaveValue('12.345.678/0001-01');

    // Tentar digitar letras
    await user.clear(cnpjInput);
    await user.type(cnpjInput, 'abc123def456');

    // Apenas numeros devem ter sido aceitos
    expect(cnpjInput).toHaveValue('12.345.6/');
  });
});
```

#### Criterios de Aprovacao
- [ ] Mascara aplicada automaticamente
- [ ] Aceita apenas numeros
- [ ] Formato XX.XXX.XXX/XXXX-XX
- [ ] Limite de 14 digitos

---

### TC-FE-08 - Busca de CEP automatica

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-08 |
| **Cenario** | CN-FE-09 |
| **Massa** | MT-FE-MOCK-CEP |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Framework** | Jest + React Testing Library + MSW |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { TenantFormPage } from './TenantFormPage';
import { server } from '../mocks/server';
import { rest } from 'msw';

describe('TenantFormPage - Busca CEP', () => {
  it('TC-FE-08: deve buscar endereco via CEP', async () => {
    const user = userEvent.setup();

    server.use(
      rest.get('/admin/cep/:cep', (req, res, ctx) => {
        return res(ctx.json({
          logradouro: 'Avenida Paulista',
          bairro: 'Bela Vista',
          cidade: 'Sao Paulo',
          uf: 'SP'
        }));
      })
    );

    render(<TenantFormPage />);

    const cepInput = screen.getByLabelText(/cep/i);

    // Digitar CEP
    await user.type(cepInput, '01310100');

    // Aguardar loading e preenchimento
    await waitFor(() => {
      expect(screen.getByLabelText(/logradouro/i)).toHaveValue('Avenida Paulista');
    });

    expect(screen.getByLabelText(/bairro/i)).toHaveValue('Bela Vista');
    expect(screen.getByLabelText(/cidade/i)).toHaveValue('Sao Paulo');
    expect(screen.getByLabelText(/uf/i)).toHaveValue('SP');

    // Campos numero e complemento vazios
    expect(screen.getByLabelText(/numero/i)).toHaveValue('');
    expect(screen.getByLabelText(/complemento/i)).toHaveValue('');
  });
});
```

#### Criterios de Aprovacao
- [ ] Requisicao enviada ao completar CEP
- [ ] Loading spinner visivel
- [ ] Campos preenchidos automaticamente
- [ ] Numero e complemento ficam vazios

---

### TC-FE-09 - Selecao de plano exibe limites

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-09 |
| **Cenario** | CN-FE-10 |
| **Massa** | N/A |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Framework** | Jest + React Testing Library |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { TenantFormPage } from './TenantFormPage';

describe('TenantFormPage - Plano', () => {
  it('TC-FE-09: deve exibir limites do plano selecionado', async () => {
    const user = userEvent.setup();
    render(<TenantFormPage />);

    const planoSelect = screen.getByLabelText(/plano/i);

    // Selecionar Professional
    await user.selectOptions(planoSelect, 'PROFESSIONAL');

    // Verificar card de limites
    expect(screen.getByText(/storage.*500 gb/i)).toBeInTheDocument();
    expect(screen.getByText(/usuarios.*20/i)).toBeInTheDocument();

    // Mudar para Enterprise
    await user.selectOptions(planoSelect, 'ENTERPRISE');

    // Verificar limites ilimitados
    expect(screen.getByText(/storage.*ilimitado/i)).toBeInTheDocument();
    expect(screen.getByText(/usuarios.*ilimitado/i)).toBeInTheDocument();
  });
});
```

#### Criterios de Aprovacao
- [ ] Card de limites aparece ao selecionar plano
- [ ] Limites corretos para cada plano
- [ ] Visual destacado

---

### TC-FE-10 - Loading state durante submit

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-10 |
| **Cenario** | CN-FE-11 |
| **Massa** | MT-FE-MOCK-CREATE-SLOW |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Framework** | Jest + React Testing Library + MSW |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { TenantFormPage } from './TenantFormPage';
import { server } from '../mocks/server';
import { rest } from 'msw';

describe('TenantFormPage - Loading State', () => {
  it('TC-FE-10: deve mostrar loading durante submit', async () => {
    const user = userEvent.setup();

    server.use(
      rest.post('/admin/tenants', async (req, res, ctx) => {
        await new Promise(r => setTimeout(r, 1000));
        return res(ctx.status(201), ctx.json({ id: '123' }));
      })
    );

    render(<TenantFormPage />);

    // Preencher campos minimos
    await user.type(screen.getByLabelText(/cnpj/i), '12345678000101');
    await user.type(screen.getByLabelText(/razao social/i), 'Cartorio Teste');
    await user.type(screen.getByLabelText(/cns/i), 'CNS123');
    await user.type(screen.getByLabelText(/email/i), 'teste@cartorio.com.br');
    await user.selectOptions(screen.getByLabelText(/plano/i), 'BASIC');

    // Submit
    const saveButton = screen.getByRole('button', { name: /salvar/i });
    await user.click(saveButton);

    // Verificar estado de loading
    expect(saveButton).toBeDisabled();
    expect(saveButton).toHaveTextContent(/salvando/i);
    expect(screen.getByRole('progressbar')).toBeInTheDocument();

    // Campos desabilitados
    expect(screen.getByLabelText(/cnpj/i)).toBeDisabled();
    expect(screen.getByRole('button', { name: /cancelar/i })).toBeDisabled();

    // Aguardar conclusao
    await waitFor(() => {
      expect(saveButton).toBeEnabled();
    }, { timeout: 2000 });
  });
});
```

#### Criterios de Aprovacao
- [ ] Botao desabilitado durante submit
- [ ] Texto muda para "Salvando..."
- [ ] Spinner visivel
- [ ] Campos desabilitados

---

### TC-FE-11 - Sucesso na criacao com feedback

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-11 |
| **Cenario** | CN-FE-12 |
| **Massa** | MT-FE-MOCK-CREATE-SUCCESS |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Framework** | Jest + React Testing Library + MSW |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { TenantFormPage } from './TenantFormPage';

describe('TenantFormPage - Sucesso', () => {
  it('TC-FE-11: deve exibir feedback de sucesso', async () => {
    const user = userEvent.setup();
    const mockNavigate = jest.fn();

    render(<TenantFormPage navigate={mockNavigate} />);

    // Preencher e submeter
    await user.type(screen.getByLabelText(/cnpj/i), '12345678000101');
    await user.type(screen.getByLabelText(/razao social/i), 'Cartorio Teste');
    await user.type(screen.getByLabelText(/cns/i), 'CNS123');
    await user.type(screen.getByLabelText(/email/i), 'teste@cartorio.com.br');
    await user.type(screen.getByLabelText(/cep/i), '01310100');
    await user.selectOptions(screen.getByLabelText(/plano/i), 'BASIC');

    await user.click(screen.getByRole('button', { name: /salvar/i }));

    // Verificar toast de sucesso
    await waitFor(() => {
      expect(screen.getByRole('alert')).toHaveTextContent(/cartorio cadastrado com sucesso/i);
    });

    expect(screen.getByText(/email de ativacao enviado/i)).toBeInTheDocument();

    // Verificar redirecionamento
    await waitFor(() => {
      expect(mockNavigate).toHaveBeenCalledWith('/admin/tenants');
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] Toast de sucesso aparece
- [ ] Mensagem completa exibida
- [ ] Redirecionamento apos 2 segundos
- [ ] OU navegacao para visualizacao do tenant

---

### TC-FE-12 - Validacao de CNPJ invalido

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-12 |
| **Cenario** | CN-FE-13 |
| **Massa** | N/A |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Framework** | Jest + React Testing Library |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { TenantFormPage } from './TenantFormPage';

describe('TenantFormPage - Validacao CNPJ', () => {
  it('TC-FE-12: deve validar CNPJ invalido', async () => {
    const user = userEvent.setup();
    render(<TenantFormPage />);

    const cnpjInput = screen.getByLabelText(/cnpj/i);

    // Digitar CNPJ invalido
    await user.type(cnpjInput, '12345678000100'); // Digito verificador errado
    await user.tab(); // Trigger blur

    // Verificar erro
    expect(cnpjInput).toHaveAttribute('aria-invalid', 'true');
    expect(screen.getByText(/cnpj invalido/i)).toBeInTheDocument();

    // Botao Salvar desabilitado
    expect(screen.getByRole('button', { name: /salvar/i })).toBeDisabled();

    // Corrigir CNPJ
    await user.clear(cnpjInput);
    await user.type(cnpjInput, '12345678000101'); // Correto
    await user.tab();

    // Erro deve desaparecer
    expect(cnpjInput).toHaveAttribute('aria-invalid', 'false');
    expect(screen.queryByText(/cnpj invalido/i)).not.toBeInTheDocument();
  });
});
```

#### Criterios de Aprovacao
- [ ] Validacao client-side funciona
- [ ] Erro exibido no campo
- [ ] aria-invalid correto
- [ ] Botao desabilitado com erro

---

### TC-FE-13 - Erro de CNS duplicado

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-13 |
| **Cenario** | CN-FE-14 |
| **Massa** | MT-FE-MOCK-409-CNS |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Framework** | Jest + React Testing Library + MSW |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { TenantFormPage } from './TenantFormPage';
import { server } from '../mocks/server';
import { rest } from 'msw';

describe('TenantFormPage - CNS Duplicado', () => {
  it('TC-FE-13: deve exibir erro de CNS duplicado', async () => {
    const user = userEvent.setup();

    server.use(
      rest.post('/admin/tenants', (req, res, ctx) => {
        return res(
          ctx.status(409),
          ctx.json({
            message: 'CNS ja cadastrado na plataforma',
            field: 'cns'
          })
        );
      })
    );

    render(<TenantFormPage />);

    // Preencher formulario
    await user.type(screen.getByLabelText(/cnpj/i), '12345678000101');
    await user.type(screen.getByLabelText(/razao social/i), 'Cartorio');
    await user.type(screen.getByLabelText(/cns/i), 'CNS123');
    await user.type(screen.getByLabelText(/email/i), 'teste@cartorio.com.br');
    await user.selectOptions(screen.getByLabelText(/plano/i), 'BASIC');

    await user.click(screen.getByRole('button', { name: /salvar/i }));

    // Verificar erro
    await waitFor(() => {
      expect(screen.getByRole('alert')).toHaveTextContent(/cns ja cadastrado/i);
    });

    // Campo CNS destacado
    expect(screen.getByLabelText(/cns/i)).toHaveAttribute('aria-invalid', 'true');

    // Formulario permanece preenchido
    expect(screen.getByLabelText(/razao social/i)).toHaveValue('Cartorio');

    // Botao volta ao normal
    expect(screen.getByRole('button', { name: /salvar/i })).toBeEnabled();

    // Foco vai para campo CNS
    expect(screen.getByLabelText(/cns/i)).toHaveFocus();
  });
});
```

#### Criterios de Aprovacao
- [ ] Toast de erro exibido
- [ ] Campo CNS destacado em vermelho
- [ ] Formulario permanece preenchido
- [ ] Foco retorna ao campo com erro

---

## Testes de Visualizacao (UC03)

### TC-FE-14 - Exibicao de detalhes completos

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-14 |
| **Cenario** | CN-FE-23 |
| **Massa** | MT-FE-MOCK-TENANT-DETAIL |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Framework** | Jest + React Testing Library + MSW |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { render, screen } from '@testing-library/react';
import { TenantViewPage } from './TenantViewPage';

describe('TenantViewPage', () => {
  it('TC-FE-14: deve exibir todos os detalhes do tenant', async () => {
    render(<TenantViewPage tenantId="123" />);

    // Aguardar carregamento
    expect(await screen.findByText('Cartorio do 1o Oficio')).toBeInTheDocument();

    // Verificar secoes
    expect(screen.getByText(/identificacao/i)).toBeInTheDocument();
    expect(screen.getByText(/contato/i)).toBeInTheDocument();
    expect(screen.getByText(/endereco/i)).toBeInTheDocument();
    expect(screen.getByText(/plano/i)).toBeInTheDocument();

    // Verificar dados
    expect(screen.getByText('CNS123')).toBeInTheDocument();
    expect(screen.getByText('12.345.678/0001-01')).toBeInTheDocument();
    expect(screen.getByText('admin@cartorio.com.br')).toBeInTheDocument();

    // Verificar badge de status
    const statusBadge = screen.getByTestId('status-badge');
    expect(statusBadge).toHaveTextContent('Pendente');
    expect(statusBadge).toHaveClass('badge-pending');

    // Verificar botoes de acao
    expect(screen.getByRole('button', { name: /editar/i })).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /reenviar email/i })).toBeInTheDocument();
  });
});
```

#### Criterios de Aprovacao
- [ ] Todos os dados exibidos
- [ ] Campos em modo leitura
- [ ] Badge de status correto
- [ ] Botoes de acao visiveis

---

### TC-FE-15 - Indicadores de uso de storage

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-15 |
| **Cenario** | CN-FE-24 |
| **Massa** | MT-FE-MOCK-TENANT-WARNING |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Framework** | Jest + React Testing Library + MSW |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { render, screen } from '@testing-library/react';
import { TenantViewPage } from './TenantViewPage';
import { server } from '../mocks/server';
import { rest } from 'msw';

describe('TenantViewPage - Indicadores', () => {
  it('TC-FE-15: deve exibir alertas de uso de storage', async () => {
    server.use(
      rest.get('/admin/tenants/:id', (req, res, ctx) => {
        return res(ctx.json({
          id: '123',
          nome: 'Cartorio Teste',
          max_storage: 500,
          storage_used: 425,
          storage_percentage: 85
        }));
      })
    );

    render(<TenantViewPage tenantId="123" />);

    // Aguardar carregamento
    await screen.findByText('Cartorio Teste');

    // Verificar progress bar
    const progressBar = screen.getByRole('progressbar');
    expect(progressBar).toHaveAttribute('aria-valuenow', '85');

    // Verificar cor de alerta (> 80%)
    expect(progressBar).toHaveClass('progress-warning');

    // Verificar texto
    expect(screen.getByText(/425 gb \/ 500 gb \(85%\)/i)).toBeInTheDocument();

    // Verificar icone de alerta
    expect(screen.getByTestId('warning-icon')).toBeInTheDocument();
  });
});
```

#### Criterios de Aprovacao
- [ ] Progress bar exibida
- [ ] Cor amarela para > 80%
- [ ] Cor vermelha para > 95%
- [ ] Icone de alerta visivel

---

### TC-FE-16 - Botao reenviar email apenas para PENDING

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-16 |
| **Cenario** | CN-FE-23 |
| **Massa** | MT-FE-MOCK-TENANT-ACTIVE |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Framework** | Jest + React Testing Library + MSW |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { render, screen } from '@testing-library/react';
import { TenantViewPage } from './TenantViewPage';
import { server } from '../mocks/server';
import { rest } from 'msw';

describe('TenantViewPage - Botao Reenviar', () => {
  it('TC-FE-16: nao deve exibir botao reenviar para tenant ativo', async () => {
    server.use(
      rest.get('/admin/tenants/:id', (req, res, ctx) => {
        return res(ctx.json({
          id: '123',
          nome: 'Cartorio Ativo',
          status: 'ACTIVE'
        }));
      })
    );

    render(<TenantViewPage tenantId="123" />);

    await screen.findByText('Cartorio Ativo');

    // Botao reenviar NAO deve existir
    expect(screen.queryByRole('button', { name: /reenviar email/i })).not.toBeInTheDocument();

    // Apenas botao Editar
    expect(screen.getByRole('button', { name: /editar/i })).toBeInTheDocument();
  });
});
```

#### Criterios de Aprovacao
- [ ] Botao reenviar apenas para status PENDING
- [ ] Nao aparece para ACTIVE, SUSPENDED, CANCELLED

---

## Testes de Edicao (UC04)

### TC-FE-17 - Campos CNPJ e CNS bloqueados

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-17 |
| **Cenario** | Campos nao editaveis |
| **Massa** | MT-FE-MOCK-TENANT-DETAIL |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Framework** | Jest + React Testing Library |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { render, screen } from '@testing-library/react';
import { TenantEditPage } from './TenantEditPage';

describe('TenantEditPage - Campos Bloqueados', () => {
  it('TC-FE-17: CNPJ e CNS devem estar desabilitados', async () => {
    render(<TenantEditPage tenantId="123" />);

    await screen.findByLabelText(/razao social/i);

    // Campos bloqueados
    expect(screen.getByLabelText(/cnpj/i)).toBeDisabled();
    expect(screen.getByLabelText(/cns/i)).toBeDisabled();

    // Campos editaveis
    expect(screen.getByLabelText(/razao social/i)).toBeEnabled();
    expect(screen.getByLabelText(/email/i)).toBeEnabled();
    expect(screen.getByLabelText(/plano/i)).toBeEnabled();
  });
});
```

#### Criterios de Aprovacao
- [ ] CNPJ desabilitado
- [ ] CNS desabilitado
- [ ] Outros campos habilitados

---

### TC-FE-18 - Alerta de downgrade de plano

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-18 |
| **Cenario** | Validacao de downgrade |
| **Massa** | MT-FE-MOCK-DOWNGRADE |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Framework** | Jest + React Testing Library + MSW |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { TenantEditPage } from './TenantEditPage';
import { server } from '../mocks/server';
import { rest } from 'msw';

describe('TenantEditPage - Downgrade', () => {
  it('TC-FE-18: deve alertar sobre downgrade com uso excedente', async () => {
    const user = userEvent.setup();

    server.use(
      rest.get('/admin/tenants/:id', (req, res, ctx) => {
        return res(ctx.json({
          id: '123',
          nome: 'Cartorio',
          plano: 'PROFESSIONAL',
          users_count: 15
        }));
      }),
      rest.put('/admin/tenants/:id', (req, res, ctx) => {
        return res(
          ctx.status(400),
          ctx.json({
            message: 'Uso atual (15 usuarios) excede limite do plano BASIC (5 usuarios)'
          })
        );
      })
    );

    render(<TenantEditPage tenantId="123" />);

    await screen.findByLabelText(/plano/i);

    // Tentar downgrade
    await user.selectOptions(screen.getByLabelText(/plano/i), 'BASIC');
    await user.click(screen.getByRole('button', { name: /salvar/i }));

    // Verificar alerta
    await waitFor(() => {
      expect(screen.getByRole('alert')).toHaveTextContent(/uso atual.*excede limite/i);
    });

    expect(screen.getByText(/15 usuarios.*5 usuarios/i)).toBeInTheDocument();
  });
});
```

#### Criterios de Aprovacao
- [ ] Alerta exibido para downgrade invalido
- [ ] Mensagem clara sobre o problema
- [ ] Formulario nao e submetido

---

### TC-FE-19 - Sucesso na edicao

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-19 |
| **Cenario** | Edicao bem-sucedida |
| **Massa** | MT-FE-MOCK-UPDATE-SUCCESS |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Framework** | Jest + React Testing Library + MSW |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { TenantEditPage } from './TenantEditPage';

describe('TenantEditPage - Sucesso', () => {
  it('TC-FE-19: deve atualizar tenant com sucesso', async () => {
    const user = userEvent.setup();
    const mockNavigate = jest.fn();

    render(<TenantEditPage tenantId="123" navigate={mockNavigate} />);

    await screen.findByLabelText(/razao social/i);

    // Editar campos
    const razaoSocialInput = screen.getByLabelText(/razao social/i);
    await user.clear(razaoSocialInput);
    await user.type(razaoSocialInput, 'Cartorio Atualizado');

    await user.click(screen.getByRole('button', { name: /salvar/i }));

    // Verificar sucesso
    await waitFor(() => {
      expect(screen.getByRole('alert')).toHaveTextContent(/tenant atualizado com sucesso/i);
    });

    // Redirecionamento
    await waitFor(() => {
      expect(mockNavigate).toHaveBeenCalledWith('/admin/tenants/123');
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] Atualizacao bem-sucedida
- [ ] Toast de sucesso
- [ ] Redirecionamento para visualizacao

---

## Testes de Ativacao (UC05)

### TC-FE-20 - Formulario de ativacao renderizado

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-20 |
| **Cenario** | Renderizacao inicial |
| **Massa** | MT-FE-MOCK-TOKEN-VALID |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Framework** | Jest + React Testing Library + MSW |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { render, screen } from '@testing-library/react';
import { TenantActivatePage } from './TenantActivatePage';

describe('TenantActivatePage', () => {
  it('TC-FE-20: deve renderizar formulario de ativacao', async () => {
    render(<TenantActivatePage token="valid-token-123" />);

    // Aguardar validacao do token
    await screen.findByLabelText(/senha/i);

    // Verificar campos
    expect(screen.getByLabelText(/senha/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/confirmar senha/i)).toBeInTheDocument();
    expect(screen.getByRole('checkbox', { name: /aceitar termos/i })).toBeInTheDocument();

    // Verificar botoes
    expect(screen.getByRole('button', { name: /ativar conta/i })).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /ver termos/i })).toBeInTheDocument();

    // Verificar requisitos de senha visiveis
    expect(screen.getByText(/minimo 8 caracteres/i)).toBeInTheDocument();
    expect(screen.getByText(/1 letra maiuscula/i)).toBeInTheDocument();
  });
});
```

#### Criterios de Aprovacao
- [ ] Formulario renderizado
- [ ] Campos de senha visiveis
- [ ] Checkbox de termos
- [ ] Requisitos de senha exibidos

---

### TC-FE-21 - Validacao de senha fraca

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-21 |
| **Cenario** | Validacao de senha |
| **Massa** | N/A |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Framework** | Jest + React Testing Library |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { TenantActivatePage } from './TenantActivatePage';

describe('TenantActivatePage - Validacao Senha', () => {
  it('TC-FE-21: deve validar senha fraca', async () => {
    const user = userEvent.setup();
    render(<TenantActivatePage token="valid-token" />);

    await screen.findByLabelText(/senha/i);

    const senhaInput = screen.getByLabelText(/^senha$/i);

    // Digitar senha fraca
    await user.type(senhaInput, '123456');
    await user.tab();

    // Verificar erros
    expect(screen.getByText(/senha deve conter no minimo 8 caracteres/i)).toBeInTheDocument();
    expect(screen.getByText(/deve conter 1 letra maiuscula/i)).toBeInTheDocument();

    // Botao Ativar desabilitado
    expect(screen.getByRole('button', { name: /ativar conta/i })).toBeDisabled();

    // Corrigir senha
    await user.clear(senhaInput);
    await user.type(senhaInput, 'Senha@123');
    await user.tab();

    // Erros desaparecem
    expect(screen.queryByText(/senha deve conter no minimo 8 caracteres/i)).not.toBeInTheDocument();
  });
});
```

#### Criterios de Aprovacao
- [ ] Validacao em tempo real
- [ ] Erros exibidos claramente
- [ ] Botao desabilitado com senha fraca

---

### TC-FE-22 - Ativacao bem-sucedida

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-22 |
| **Cenario** | Ativacao com sucesso |
| **Massa** | MT-FE-MOCK-ACTIVATE-SUCCESS |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Framework** | Jest + React Testing Library + MSW |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { TenantActivatePage } from './TenantActivatePage';

describe('TenantActivatePage - Sucesso', () => {
  it('TC-FE-22: deve ativar conta com sucesso', async () => {
    const user = userEvent.setup();
    const mockNavigate = jest.fn();

    render(<TenantActivatePage token="valid-token" navigate={mockNavigate} />);

    await screen.findByLabelText(/senha/i);

    // Preencher formulario
    await user.type(screen.getByLabelText(/^senha$/i), 'Senha@123');
    await user.type(screen.getByLabelText(/confirmar senha/i), 'Senha@123');
    await user.click(screen.getByRole('checkbox', { name: /aceitar termos/i }));

    await user.click(screen.getByRole('button', { name: /ativar conta/i }));

    // Verificar sucesso
    await waitFor(() => {
      expect(screen.getByRole('alert')).toHaveTextContent(/conta ativada com sucesso/i);
    });

    // Redirecionamento para login
    await waitFor(() => {
      expect(mockNavigate).toHaveBeenCalledWith('/login');
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] Ativacao bem-sucedida
- [ ] Mensagem de sucesso
- [ ] Redirecionamento para login

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | UC |
|---------------|---------|-------|-----|
| TC-FE-01 | CN-FE-01 | MT-FE-MOCK-EMPTY | UC01 |
| TC-FE-02 | CN-FE-02 | MT-FE-MOCK-LIST | UC01 |
| TC-FE-03 | CN-FE-03 | MT-FE-MOCK-FILTER-STATUS | UC01 |
| TC-FE-04 | CN-FE-04 | MT-FE-MOCK-SEARCH | UC01 |
| TC-FE-05 | CN-FE-05 | MT-FE-MOCK-PAGINATION | UC01 |
| TC-FE-06 | CN-FE-06 | N/A | UC02 |
| TC-FE-07 | CN-FE-07 | N/A | UC02 |
| TC-FE-08 | CN-FE-09 | MT-FE-MOCK-CEP | UC02 |
| TC-FE-09 | CN-FE-10 | N/A | UC02 |
| TC-FE-10 | CN-FE-11 | MT-FE-MOCK-CREATE-SLOW | UC02 |
| TC-FE-11 | CN-FE-12 | MT-FE-MOCK-CREATE-SUCCESS | UC02 |
| TC-FE-12 | CN-FE-13 | N/A | UC02 |
| TC-FE-13 | CN-FE-14 | MT-FE-MOCK-409-CNS | UC02 |
| TC-FE-14 | CN-FE-23 | MT-FE-MOCK-TENANT-DETAIL | UC03 |
| TC-FE-15 | CN-FE-24 | MT-FE-MOCK-TENANT-WARNING | UC03 |
| TC-FE-16 | CN-FE-23 | MT-FE-MOCK-TENANT-ACTIVE | UC03 |
| TC-FE-17 | - | MT-FE-MOCK-TENANT-DETAIL | UC04 |
| TC-FE-18 | - | MT-FE-MOCK-DOWNGRADE | UC04 |
| TC-FE-19 | - | MT-FE-MOCK-UPDATE-SUCCESS | UC04 |
| TC-FE-20 | - | MT-FE-MOCK-TOKEN-VALID | UC05 |
| TC-FE-21 | - | N/A | UC05 |
| TC-FE-22 | - | MT-FE-MOCK-ACTIVATE-SUCCESS | UC05 |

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
| TC-FE-08 | - | - | - |
| TC-FE-09 | - | - | - |
| TC-FE-10 | - | - | - |
| TC-FE-11 | - | - | - |
| TC-FE-12 | - | - | - |
| TC-FE-13 | - | - | - |
| TC-FE-14 | - | - | - |
| TC-FE-15 | - | - | - |
| TC-FE-16 | - | - | - |
| TC-FE-17 | - | - | - |
| TC-FE-18 | - | - | - |
| TC-FE-19 | - | - | - |
| TC-FE-20 | - | - | - |
| TC-FE-21 | - | - | - |
| TC-FE-22 | - | - | - |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
