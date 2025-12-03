# Casos de Teste Frontend - RF003

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF003 - Controle de Acesso Granular (RBAC)
**CN Relacionado:** CN-RF003-Frontend
**MT Relacionado:** MT-RF003-Frontend
**Tipo:** Frontend (Componentes/UI)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Renderizacao de Componentes | 8 | TC-FE-01 a TC-FE-08 |
| Interacao do Usuario | 8 | TC-FE-09 a TC-FE-16 |
| Integracao com API (Mocks) | 6 | TC-FE-17 a TC-FE-22 |
| Estados de Erro | 4 | TC-FE-23 a TC-FE-26 |
| Acessibilidade | 2 | TC-FE-27, TC-FE-28 |
| **TOTAL** | **28** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 28 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Testes de Renderizacao (UC01)

### TC-FE-01 - Renderizar lista de perfis

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-01 |
| **Cenario** | CN-FE-01 |
| **Massa** | MOCK-ROLES-LIST |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Componente RolesListPage existe
- MSW mockando GET /api/roles

#### Passos de Execucao

| Passo | Acao | Resultado Esperado |
|-------|------|-------------------|
| 1 | Mockar API | Retornar 7 perfis |
| 2 | Renderizar componente | Titulo visivel |
| 3 | Aguardar loading | Lista renderizada |
| 4 | Verificar elementos | Todos presentes |

#### Codigo do Teste (Jest + RTL)

```typescript
import { render, screen, waitFor } from '@testing-library/react';
import { server } from '@/mocks/server';
import { RolesListPage } from '@/pages/RolesListPage';
import { mockRolesList } from '@/mocks/handlers/roles';

describe('RolesListPage', () => {
  it('TC-FE-01: deve renderizar lista de perfis', async () => {
    render(<RolesListPage />);

    // Verificar loading inicial
    expect(screen.getByTestId('loading-skeleton')).toBeInTheDocument();

    // Aguardar dados carregarem
    await waitFor(() => {
      expect(screen.queryByTestId('loading-skeleton')).not.toBeInTheDocument();
    });

    // Verificar elementos da pagina
    expect(screen.getByRole('heading', { name: /gestao de perfis/i })).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /novo perfil/i })).toBeInTheDocument();
    expect(screen.getByRole('searchbox')).toBeInTheDocument();

    // Verificar tabela
    const table = screen.getByRole('table');
    expect(table).toBeInTheDocument();

    // Verificar headers
    expect(screen.getByRole('columnheader', { name: /nome/i })).toBeInTheDocument();
    expect(screen.getByRole('columnheader', { name: /descricao/i })).toBeInTheDocument();
    expect(screen.getByRole('columnheader', { name: /usuarios/i })).toBeInTheDocument();

    // Verificar que 7 perfis foram renderizados
    const rows = screen.getAllByRole('row');
    expect(rows).toHaveLength(8); // 1 header + 7 perfis
  });
});
```

---

### TC-FE-02 - Exibir badges de perfil de sistema

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-02 |
| **Cenario** | CN-FE-02 |
| **Massa** | MOCK-ROLES-LIST |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo do Teste

```typescript
it('TC-FE-02: deve exibir badges de perfil de sistema', async () => {
  render(<RolesListPage />);

  await waitFor(() => {
    expect(screen.queryByTestId('loading-skeleton')).not.toBeInTheDocument();
  });

  // Verificar badge "Sistema" no perfil Administrador
  const adminRow = screen.getByText('Administrador').closest('tr');
  expect(within(adminRow!).getByText(/sistema/i)).toBeInTheDocument();

  // Verificar badge azul
  const systemBadge = within(adminRow!).getByTestId('system-badge');
  expect(systemBadge).toHaveClass('badge-blue');

  // Verificar tooltip
  fireEvent.mouseOver(systemBadge);
  await waitFor(() => {
    expect(screen.getByText(/perfil padrao do sistema/i)).toBeInTheDocument();
  });

  // Verificar que perfil customizado NAO tem badge
  const customRole = screen.getByText('Auxiliar Operacional').closest('tr');
  expect(within(customRole!).queryByText(/sistema/i)).not.toBeInTheDocument();
});
```

---

### TC-FE-03 - Filtrar perfis por nome

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-03 |
| **Cenario** | CN-FE-03 |
| **Massa** | MOCK-ROLES-LIST |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo do Teste

```typescript
it('TC-FE-03: deve filtrar perfis por nome', async () => {
  render(<RolesListPage />);

  await waitFor(() => {
    expect(screen.queryByTestId('loading-skeleton')).not.toBeInTheDocument();
  });

  // Verificar que inicialmente tem 7 perfis
  expect(screen.getAllByRole('row')).toHaveLength(8);

  // Digitar no campo de busca
  const searchInput = screen.getByRole('searchbox');
  fireEvent.change(searchInput, { target: { value: 'Escrevente' } });

  // Aguardar debounce (300ms)
  await waitFor(() => {
    expect(screen.getByText(/1 perfil encontrado/i)).toBeInTheDocument();
  }, { timeout: 500 });

  // Verificar que apenas 1 perfil aparece
  expect(screen.getAllByRole('row')).toHaveLength(2); // 1 header + 1 perfil

  // Verificar perfil exibido
  expect(screen.getByText('Escrevente')).toBeInTheDocument();

  // Verificar botao "Limpar filtro" apareceu
  expect(screen.getByRole('button', { name: /limpar filtro/i })).toBeInTheDocument();
});
```

---

## Testes de Interacao (UC02)

### TC-FE-09 - Abrir modal de criacao de perfil

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-09 |
| **Cenario** | CN-FE-04 |
| **Massa** | MOCK-PERMISSIONS |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo do Teste

```typescript
describe('Modal de Criacao de Perfil', () => {
  it('TC-FE-09: deve abrir modal ao clicar em Novo Perfil', async () => {
    render(<RolesListPage />);

    await waitFor(() => {
      expect(screen.queryByTestId('loading-skeleton')).not.toBeInTheDocument();
    });

    // Clicar no botao Novo Perfil
    const newButton = screen.getByRole('button', { name: /novo perfil/i });
    fireEvent.click(newButton);

    // Verificar modal abriu
    const modal = await screen.findByRole('dialog');
    expect(modal).toBeInTheDocument();

    // Verificar titulo do modal
    expect(within(modal).getByRole('heading', { name: /novo perfil/i })).toBeInTheDocument();

    // Verificar campos do formulario
    expect(within(modal).getByLabelText(/nome/i)).toBeInTheDocument();
    expect(within(modal).getByLabelText(/descricao/i)).toBeInTheDocument();

    // Verificar campo nome tem foco
    expect(within(modal).getByLabelText(/nome/i)).toHaveFocus();

    // Verificar secao de permissoes
    expect(within(modal).getByText(/permissoes/i)).toBeInTheDocument();

    // Verificar botoes
    expect(within(modal).getByRole('button', { name: /salvar/i })).toBeDisabled();
    expect(within(modal).getByRole('button', { name: /cancelar/i })).toBeEnabled();
  });
});
```

---

### TC-FE-10 - Agrupar permissoes por modulo

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-10 |
| **Cenario** | CN-FE-05 |
| **Massa** | MOCK-PERMISSIONS |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo do Teste

```typescript
it('TC-FE-10: deve agrupar permissoes por modulo', async () => {
  render(<RolesListPage />);

  // Abrir modal
  const newButton = await screen.findByRole('button', { name: /novo perfil/i });
  fireEvent.click(newButton);

  const modal = await screen.findByRole('dialog');

  // Verificar accordions de modulos
  expect(within(modal).getByText('Livros')).toBeInTheDocument();
  expect(within(modal).getByText('Atos')).toBeInTheDocument();
  expect(within(modal).getByText('Documentos')).toBeInTheDocument();
  expect(within(modal).getByText('Usuarios')).toBeInTheDocument();

  // Expandir modulo Livros
  fireEvent.click(within(modal).getByText('Livros'));

  // Verificar permissoes do modulo
  await waitFor(() => {
    expect(within(modal).getByLabelText(/visualizar livros/i)).toBeInTheDocument();
    expect(within(modal).getByLabelText(/criar livros/i)).toBeInTheDocument();
    expect(within(modal).getByLabelText(/editar livros/i)).toBeInTheDocument();
    expect(within(modal).getByLabelText(/excluir livros/i)).toBeInTheDocument();
  });

  // Verificar checkbox "Selecionar todos"
  expect(within(modal).getByLabelText(/selecionar todos/i)).toBeInTheDocument();
});
```

---

### TC-FE-11 - Validar formulario em tempo real

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-11 |
| **Cenario** | CN-FE-06 |
| **Massa** | N/A |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo do Teste

```typescript
it('TC-FE-11: deve validar formulario em tempo real', async () => {
  render(<RolesListPage />);

  // Abrir modal
  fireEvent.click(await screen.findByRole('button', { name: /novo perfil/i }));
  const modal = await screen.findByRole('dialog');

  const nomeInput = within(modal).getByLabelText(/nome/i);
  const salvarButton = within(modal).getByRole('button', { name: /salvar/i });

  // Campo vazio - validacao
  fireEvent.blur(nomeInput);
  await waitFor(() => {
    expect(within(modal).getByText(/campo obrigatorio/i)).toBeInTheDocument();
  });
  expect(salvarButton).toBeDisabled();

  // Preencher nome com menos de 3 caracteres
  fireEvent.change(nomeInput, { target: { value: 'Ab' } });
  fireEvent.blur(nomeInput);
  await waitFor(() => {
    expect(within(modal).getByText(/minimo 3 caracteres/i)).toBeInTheDocument();
  });

  // Preencher nome valido
  fireEvent.change(nomeInput, { target: { value: 'Auxiliar Teste' } });
  await waitFor(() => {
    expect(within(modal).queryByText(/campo obrigatorio/i)).not.toBeInTheDocument();
  });

  // Ainda desabilitado por falta de permissoes
  expect(salvarButton).toBeDisabled();
  expect(within(modal).getByText(/selecione ao menos uma permissao/i)).toBeInTheDocument();

  // Selecionar uma permissao
  fireEvent.click(within(modal).getByText('Livros'));
  const permissao = await within(modal).findByLabelText(/visualizar livros/i);
  fireEvent.click(permissao);

  // Botao deve habilitar
  await waitFor(() => {
    expect(salvarButton).toBeEnabled();
  });
});
```

---

### TC-FE-12 - Submeter formulario e exibir loading

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-12 |
| **Cenario** | CN-FE-07 |
| **Massa** | MOCK-CREATE-ROLE |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo do Teste

```typescript
it('TC-FE-12: deve exibir loading ao submeter', async () => {
  render(<RolesListPage />);

  // Abrir modal e preencher
  fireEvent.click(await screen.findByRole('button', { name: /novo perfil/i }));
  const modal = await screen.findByRole('dialog');

  // Preencher formulario
  fireEvent.change(within(modal).getByLabelText(/nome/i), {
    target: { value: 'Teste Loading' }
  });

  // Selecionar permissao
  fireEvent.click(within(modal).getByText('Livros'));
  fireEvent.click(await within(modal).findByLabelText(/visualizar livros/i));

  const salvarButton = within(modal).getByRole('button', { name: /salvar/i });

  // Clicar em Salvar
  fireEvent.click(salvarButton);

  // Verificar estado de loading
  await waitFor(() => {
    expect(salvarButton).toBeDisabled();
    expect(within(salvarButton).getByTestId('spinner')).toBeInTheDocument();
    expect(salvarButton).toHaveTextContent(/salvando/i);
  });

  // Verificar campos desabilitados
  expect(within(modal).getByLabelText(/nome/i)).toBeDisabled();
});
```

---

## Testes de Integracao com API (UC02, UC03)

### TC-FE-17 - Criar perfil com sucesso

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-17 |
| **Cenario** | CN-FE-08 |
| **Massa** | MOCK-CREATE-ROLE-SUCCESS |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo do Teste

```typescript
it('TC-FE-17: deve criar perfil com sucesso', async () => {
  const { user } = render(<RolesListPage />);

  // Abrir modal e preencher
  fireEvent.click(await screen.findByRole('button', { name: /novo perfil/i }));
  const modal = await screen.findByRole('dialog');

  fireEvent.change(within(modal).getByLabelText(/nome/i), {
    target: { value: 'Novo Perfil Teste' }
  });

  fireEvent.click(within(modal).getByText('Livros'));
  fireEvent.click(await within(modal).findByLabelText(/visualizar livros/i));

  // Submeter
  fireEvent.click(within(modal).getByRole('button', { name: /salvar/i }));

  // Aguardar resposta da API (mockada)
  await waitFor(() => {
    expect(screen.queryByRole('dialog')).not.toBeInTheDocument();
  });

  // Verificar toast de sucesso
  expect(await screen.findByText(/perfil criado com sucesso/i)).toBeInTheDocument();

  // Verificar que lista foi atualizada
  expect(await screen.findByText('Novo Perfil Teste')).toBeInTheDocument();

  // Verificar animacao fade-in no novo perfil
  const newRow = screen.getByText('Novo Perfil Teste').closest('tr');
  expect(newRow).toHaveClass('fade-in');
});
```

---

### TC-FE-18 - Editar perfil com usuarios

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-18 |
| **Cenario** | CN-FE-09 |
| **Massa** | MOCK-ROLE-WITH-USERS |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo do Teste

```typescript
it('TC-FE-18: deve exibir alerta ao editar perfil com usuarios', async () => {
  render(<RolesListPage />);

  await waitFor(() => {
    expect(screen.queryByTestId('loading-skeleton')).not.toBeInTheDocument();
  });

  // Encontrar perfil "Auxiliar Operacional" (tem 3 usuarios)
  const editButton = within(
    screen.getByText('Auxiliar Operacional').closest('tr')!
  ).getByRole('button', { name: /editar/i });

  fireEvent.click(editButton);

  // Verificar modal abriu
  const modal = await screen.findByRole('dialog');
  expect(within(modal).getByRole('heading', { name: /editar perfil/i })).toBeInTheDocument();

  // Verificar campos preenchidos
  expect(within(modal).getByLabelText(/nome/i)).toHaveValue('Auxiliar Operacional');

  // Verificar alerta amarelo
  const alert = within(modal).getByRole('alert');
  expect(alert).toBeInTheDocument();
  expect(alert).toHaveClass('alert-warning');
  expect(within(alert).getByText(/3 usuarios/i)).toBeInTheDocument();
  expect(within(alert).getByText(/alteracoes serao aplicadas imediatamente/i)).toBeInTheDocument();
});
```

---

### TC-FE-19 - Bloquear edicao de perfil de sistema

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-19 |
| **Cenario** | CN-FE-10 |
| **Massa** | MOCK-ROLES-LIST |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo do Teste

```typescript
it('TC-FE-19: deve bloquear edicao de perfil de sistema', async () => {
  render(<RolesListPage />);

  await waitFor(() => {
    expect(screen.queryByTestId('loading-skeleton')).not.toBeInTheDocument();
  });

  // Encontrar perfil "Administrador" (sistema)
  const adminRow = screen.getByText('Administrador').closest('tr')!;
  const editButton = within(adminRow).getByRole('button', { name: /editar/i });

  // Verificar botao desabilitado
  expect(editButton).toBeDisabled();

  // Verificar tooltip
  fireEvent.mouseOver(editButton);
  await waitFor(() => {
    expect(screen.getByText(/perfil de sistema nao pode ser alterado/i)).toBeInTheDocument();
  });

  // Tentar clicar (nao deve abrir modal)
  fireEvent.click(editButton);
  await waitFor(() => {
    expect(screen.queryByRole('dialog')).not.toBeInTheDocument();
  });
});
```

---

### TC-FE-20 - Confirmar exclusao de perfil

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-20 |
| **Cenario** | CN-FE-11 |
| **Massa** | MOCK-ROLE-NO-USERS |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo do Teste

```typescript
it('TC-FE-20: deve exibir confirmacao de exclusao', async () => {
  render(<RolesListPage />);

  await waitFor(() => {
    expect(screen.queryByTestId('loading-skeleton')).not.toBeInTheDocument();
  });

  // Encontrar perfil sem usuarios
  const testRow = screen.getByText('Perfil Teste Exclusao').closest('tr')!;
  const deleteButton = within(testRow).getByRole('button', { name: /excluir/i });

  fireEvent.click(deleteButton);

  // Verificar modal de confirmacao
  const confirmDialog = await screen.findByRole('alertdialog');
  expect(confirmDialog).toBeInTheDocument();

  expect(within(confirmDialog).getByRole('heading', { name: /excluir perfil/i })).toBeInTheDocument();
  expect(within(confirmDialog).getByText(/tem certeza/i)).toBeInTheDocument();
  expect(within(confirmDialog).getByText(/nao pode ser desfeita/i)).toBeInTheDocument();

  // Verificar botoes
  const cancelButton = within(confirmDialog).getByRole('button', { name: /cancelar/i });
  const confirmButton = within(confirmDialog).getByRole('button', { name: /excluir/i });

  expect(cancelButton).toBeInTheDocument();
  expect(confirmButton).toBeInTheDocument();
  expect(confirmButton).toHaveClass('button-danger');

  // Verificar focus no botao Cancelar (seguranca)
  expect(cancelButton).toHaveFocus();
});
```

---

## Testes de Estados de Erro

### TC-FE-23 - Erro ao carregar perfis

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-23 |
| **Cenario** | CN-FE-13 |
| **Massa** | MOCK-API-ERROR |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo do Teste

```typescript
describe('Estados de Erro', () => {
  it('TC-FE-23: deve exibir erro ao falhar carregar perfis', async () => {
    // Mockar erro da API
    server.use(
      rest.get('/api/roles', (req, res, ctx) => {
        return res(ctx.status(500), ctx.json({ message: 'Erro interno' }));
      })
    );

    render(<RolesListPage />);

    // Aguardar loading terminar
    await waitFor(() => {
      expect(screen.queryByTestId('loading-skeleton')).not.toBeInTheDocument();
    });

    // Verificar estado de erro
    expect(screen.getByText(/erro ao carregar perfis/i)).toBeInTheDocument();
    expect(screen.getByTestId('error-icon')).toBeInTheDocument();

    // Verificar botao "Tentar novamente"
    const retryButton = screen.getByRole('button', { name: /tentar novamente/i });
    expect(retryButton).toBeInTheDocument();

    // Mockar sucesso para retry
    server.use(
      rest.get('/api/roles', (req, res, ctx) => {
        return res(ctx.json(mockRolesList));
      })
    );

    // Clicar em tentar novamente
    fireEvent.click(retryButton);

    // Verificar que carregou com sucesso
    await waitFor(() => {
      expect(screen.queryByText(/erro ao carregar/i)).not.toBeInTheDocument();
      expect(screen.getByText('Administrador')).toBeInTheDocument();
    });
  });
});
```

---

### TC-FE-24 - Erro de nome duplicado ao criar

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-24 |
| **Cenario** | CN-FE-14 |
| **Massa** | MOCK-DUPLICATE-ERROR |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo do Teste

```typescript
it('TC-FE-24: deve exibir erro de nome duplicado', async () => {
  // Mockar erro 409
  server.use(
    rest.post('/api/roles', (req, res, ctx) => {
      return res(
        ctx.status(409),
        ctx.json({ message: 'Ja existe perfil com este nome', field: 'nome' })
      );
    })
  );

  render(<RolesListPage />);

  // Abrir modal e preencher
  fireEvent.click(await screen.findByRole('button', { name: /novo perfil/i }));
  const modal = await screen.findByRole('dialog');

  fireEvent.change(within(modal).getByLabelText(/nome/i), {
    target: { value: 'Escrevente' } // Nome duplicado
  });

  fireEvent.click(within(modal).getByText('Livros'));
  fireEvent.click(await within(modal).findByLabelText(/visualizar livros/i));

  // Submeter
  fireEvent.click(within(modal).getByRole('button', { name: /salvar/i }));

  // Aguardar erro
  await waitFor(() => {
    expect(within(modal).getByText(/ja existe perfil com este nome/i)).toBeInTheDocument();
  });

  // Verificar campo com erro
  const nomeInput = within(modal).getByLabelText(/nome/i);
  expect(nomeInput).toHaveClass('input-error');

  // Verificar modal ainda aberto
  expect(modal).toBeInTheDocument();

  // Verificar botao habilitado novamente
  expect(within(modal).getByRole('button', { name: /salvar/i })).toBeEnabled();
});
```

---

## Testes de Acessibilidade

### TC-FE-27 - Navegacao por teclado

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-27 |
| **Cenario** | CN-FE-27 |
| **Massa** | MOCK-ROLES-LIST |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo do Teste

```typescript
describe('Acessibilidade', () => {
  it('TC-FE-27: deve navegar por teclado', async () => {
    const { user } = render(<RolesListPage />);

    await waitFor(() => {
      expect(screen.queryByTestId('loading-skeleton')).not.toBeInTheDocument();
    });

    // Navegar com Tab
    await user.tab();
    expect(screen.getByRole('searchbox')).toHaveFocus();

    await user.tab();
    expect(screen.getByRole('button', { name: /novo perfil/i })).toHaveFocus();

    // Abrir modal com Enter
    await user.keyboard('{Enter}');
    const modal = await screen.findByRole('dialog');
    expect(modal).toBeInTheDocument();

    // Verificar focus inicial no campo nome
    expect(within(modal).getByLabelText(/nome/i)).toHaveFocus();

    // Fechar modal com Escape
    await user.keyboard('{Escape}');
    await waitFor(() => {
      expect(screen.queryByRole('dialog')).not.toBeInTheDocument();
    });
  });
});
```

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | UC | Prioridade |
|---------------|---------|-------|-----|-----------|
| TC-FE-01 | CN-FE-01 | MOCK-ROLES-LIST | UC01 | Critica |
| TC-FE-02 | CN-FE-02 | MOCK-ROLES-LIST | UC01 | Alta |
| TC-FE-03 | CN-FE-03 | MOCK-ROLES-LIST | UC01 | Media |
| TC-FE-09 | CN-FE-04 | MOCK-PERMISSIONS | UC02 | Critica |
| TC-FE-10 | CN-FE-05 | MOCK-PERMISSIONS | UC02 | Alta |
| TC-FE-11 | CN-FE-06 | N/A | UC02 | Alta |
| TC-FE-12 | CN-FE-07 | MOCK-CREATE-ROLE | UC02 | Alta |
| TC-FE-17 | CN-FE-08 | MOCK-CREATE-ROLE-SUCCESS | UC02 | Critica |
| TC-FE-18 | CN-FE-09 | MOCK-ROLE-WITH-USERS | UC03 | Critica |
| TC-FE-19 | CN-FE-10 | MOCK-ROLES-LIST | UC03 | Critica |
| TC-FE-20 | CN-FE-11 | MOCK-ROLE-NO-USERS | UC04 | Alta |
| TC-FE-23 | CN-FE-13 | MOCK-API-ERROR | UC01 | Alta |
| TC-FE-24 | CN-FE-14 | MOCK-DUPLICATE-ERROR | UC02 | Critica |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
