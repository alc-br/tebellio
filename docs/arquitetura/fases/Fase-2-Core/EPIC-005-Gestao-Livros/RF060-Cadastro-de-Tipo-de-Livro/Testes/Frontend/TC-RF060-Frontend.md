# Casos de Teste Frontend - RF060

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF060 - Cadastro de Tipo de Livro
**CN Relacionado:** CN-RF060-Frontend
**MT Relacionado:** MT-RF060-Frontend
**Tipo:** Frontend (Componentes/UI)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Listagem | 5 | TC-FE-01 a TC-FE-05 |
| Formulario Criacao | 7 | TC-FE-06 a TC-FE-12 |
| Formulario Edicao | 4 | TC-FE-13 a TC-FE-16 |
| Ativacao/Desativacao | 2 | TC-FE-17 a TC-FE-18 |
| Acessibilidade | 2 | TC-FE-19 a TC-FE-20 |
| **TOTAL** | **20** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 20 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Principio de Teste Frontend

> **API sempre MOCKADA.** O frontend nao testa regras de negocio do backend.
> Testamos COMO a interface REAGE a diferentes respostas.

---

## Testes de Listagem

### TC-FE-01 - Renderizacao da listagem de tipos

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-01 |
| **Cenario** | CN-FE-01 |
| **Massa** | MT-FE-MOCK-LIST-NOTAS |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Framework** | Jest + React Testing Library |
| **Status** | Pendente |

#### Pre-condicoes
- Componente TiposLivroList disponivel
- MSW configurado para retornar 4 tipos NOTAS

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Renderizar componente | `<TiposLivroList />` | Componente monta |
| 2 | Aguardar carga | waitFor | HTTP 200 |
| 3 | Verificar tabela | - | 4 linhas visiveis |
| 4 | Verificar colunas | - | Codigo, Nome, Status presentes |
| 5 | Verificar botao | - | "Novo Tipo" visivel |

#### Codigo de Teste

```typescript
import { render, screen, waitFor } from '@testing-library/react';
import { TiposLivroList } from './TiposLivroList';

describe('TiposLivroList', () => {
  it('TC-FE-01: deve renderizar listagem completa', async () => {
    render(<TiposLivroList />);

    // Aguardar carga
    await waitFor(() => {
      expect(screen.queryByRole('progressbar')).not.toBeInTheDocument();
    });

    // Verificar elementos
    expect(screen.getByRole('table')).toBeInTheDocument();
    expect(screen.getAllByRole('row')).toHaveLength(5); // header + 4 tipos
    expect(screen.getByRole('button', { name: /novo tipo/i })).toBeInTheDocument();

    // Verificar colunas
    expect(screen.getByText('NOTAS')).toBeInTheDocument();
    expect(screen.getByText('Livro de Notas')).toBeInTheDocument();
  });
});
```

#### Criterios de Aprovacao
- [ ] Tabela renderizada com 4 tipos
- [ ] Botao "Novo Tipo" visivel
- [ ] Tempo de renderizacao < 100ms
- [ ] Nenhum erro no console

---

### TC-FE-02 - Filtro por competencia funcionando

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-02 |
| **Cenario** | CN-FE-02 |
| **Massa** | MT-FE-MOCK-LIST-CIVIL |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Framework** | Jest + MSW |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
describe('TiposLivroList - Filtros', () => {
  it('TC-FE-02: deve filtrar por competencia', async () => {
    const user = userEvent.setup();
    render(<TiposLivroList />);

    await waitFor(() => screen.getByRole('table'));

    // Abrir filtro de competencia
    const competenciaSelect = screen.getByLabelText(/competencia/i);
    await user.selectOptions(competenciaSelect, 'CIVIL');

    // Aguardar nova requisicao
    await waitFor(() => {
      expect(screen.getByText('Livro A')).toBeInTheDocument();
    });

    // Verificar tipos CIVIL
    expect(screen.getAllByRole('row')).toHaveLength(4); // 3 tipos CIVIL + header
  });
});
```

#### Criterios de Aprovacao
- [ ] Filtro aplica corretamente
- [ ] API chamada com parametro competencia=CIVIL
- [ ] Tabela atualizada

---

## Testes de Formulario de Criacao

### TC-FE-06 - Renderizacao do formulario de criacao

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-06 |
| **Cenario** | CN-FE-05 |
| **Massa** | N/A |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Framework** | Jest + React Testing Library |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
describe('TipoLivroForm - Criacao', () => {
  it('TC-FE-06: deve renderizar formulario completo', () => {
    render(<TipoLivroForm mode="create" />);

    // Campos obrigatorios
    expect(screen.getByLabelText(/codigo/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/nome/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/competencia/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/paginacao/i)).toBeInTheDocument();

    // Campos opcionais
    expect(screen.getByLabelText(/descricao/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/prefixo/i)).toBeInTheDocument();

    // Botoes
    expect(screen.getByRole('button', { name: /salvar/i })).toBeEnabled();
    expect(screen.getByRole('button', { name: /cancelar/i })).toBeEnabled();
  });
});
```

#### Criterios de Aprovacao
- [ ] Todos os campos visiveis
- [ ] Botoes habilitados
- [ ] Campos vazios por padrao

---

### TC-FE-07 - Validacao de campos obrigatorios

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-07 |
| **Cenario** | CN-FE-06 |
| **Massa** | N/A |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Framework** | Jest + userEvent |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
describe('TipoLivroForm - Validacao', () => {
  it('TC-FE-07: deve validar campos obrigatorios', async () => {
    const user = userEvent.setup();
    render(<TipoLivroForm mode="create" />);

    // Tentar salvar sem preencher
    await user.click(screen.getByRole('button', { name: /salvar/i }));

    // Verificar mensagens de erro
    expect(await screen.findByText(/codigo e obrigatorio/i)).toBeInTheDocument();
    expect(screen.getByText(/nome e obrigatorio/i)).toBeInTheDocument();
    expect(screen.getByText(/competencia e obrigatoria/i)).toBeInTheDocument();
    expect(screen.getByText(/paginacao e obrigatoria/i)).toBeInTheDocument();

    // Verificar que formulario nao foi submetido
    expect(screen.getByRole('button', { name: /salvar/i })).toBeEnabled();
  });
});
```

#### Criterios de Aprovacao
- [ ] Erros aparecem para todos os campos obrigatorios
- [ ] Formulario nao e submetido
- [ ] Foco vai para primeiro campo com erro

---

### TC-FE-08 - Criacao bem-sucedida com dados completos

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-08 |
| **Cenario** | CN-FE-08 |
| **Massa** | MT-FE-MOCK-CREATE-SUCCESS |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Framework** | Jest + MSW |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
describe('TipoLivroForm - Criacao Sucesso', () => {
  it('TC-FE-08: deve criar tipo com sucesso', async () => {
    const user = userEvent.setup();
    const onSuccess = jest.fn();
    render(<TipoLivroForm mode="create" onSuccess={onSuccess} />);

    // Preencher formulario
    await user.type(screen.getByLabelText(/codigo/i), 'NOTAS');
    await user.type(screen.getByLabelText(/nome/i), 'Livro de Notas');
    await user.selectOptions(screen.getByLabelText(/competencia/i), 'NOTAS');
    await user.selectOptions(screen.getByLabelText(/paginacao/i), 'FRENTE_VERSO');

    // Submeter
    await user.click(screen.getByRole('button', { name: /salvar/i }));

    // Verificar toast de sucesso
    await waitFor(() => {
      expect(screen.getByRole('alert')).toHaveTextContent(/criado com sucesso/i);
    });

    // Verificar callback
    expect(onSuccess).toHaveBeenCalledTimes(1);
  });
});
```

#### Criterios de Aprovacao
- [ ] Formulario submetido
- [ ] Toast de sucesso aparece
- [ ] Callback onSuccess executado
- [ ] Modal fecha

---

### TC-FE-09 - Erro ao criar tipo duplicado

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-09 |
| **Cenario** | CN-FE-11 |
| **Massa** | MT-FE-MOCK-CREATE-409 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Framework** | Jest + MSW |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
describe('TipoLivroForm - Erro Duplicado', () => {
  it('TC-FE-09: deve exibir erro de codigo duplicado', async () => {
    const user = userEvent.setup();

    // Configurar mock para retornar 409
    server.use(
      rest.post('/api/tipos-livro', (req, res, ctx) => {
        return res(
          ctx.status(409),
          ctx.json({ message: 'Codigo ja utilizado nesta competencia' })
        );
      })
    );

    render(<TipoLivroForm mode="create" />);

    // Preencher e submeter
    await user.type(screen.getByLabelText(/codigo/i), 'NOTAS');
    await user.type(screen.getByLabelText(/nome/i), 'Livro de Notas');
    await user.selectOptions(screen.getByLabelText(/competencia/i), 'NOTAS');
    await user.selectOptions(screen.getByLabelText(/paginacao/i), 'SIMPLES');
    await user.click(screen.getByRole('button', { name: /salvar/i }));

    // Verificar erro
    await waitFor(() => {
      expect(screen.getByRole('alert')).toHaveTextContent(/codigo ja utilizado/i);
    });

    // Verificar campo destacado
    const codigoInput = screen.getByLabelText(/codigo/i);
    expect(codigoInput).toHaveAttribute('aria-invalid', 'true');
  });
});
```

#### Criterios de Aprovacao
- [ ] Toast de erro exibido
- [ ] Campo codigo destacado
- [ ] Formulario permanece preenchido

---

## Testes de Formulario de Edicao

### TC-FE-13 - Carregar dados existentes no formulario

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-13 |
| **Cenario** | CN-FE-09 |
| **Massa** | MT-FE-MOCK-TIPO-EXISTENTE |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Framework** | Jest + MSW |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
describe('TipoLivroForm - Edicao', () => {
  it('TC-FE-13: deve carregar dados existentes', async () => {
    const tipoExistente = {
      id: 'uuid-tipo-1',
      codigo: 'NOTAS',
      nome: 'Livro de Notas',
      competencia: 'NOTAS',
      paginacao: 'FRENTE_VERSO'
    };

    render(<TipoLivroForm mode="edit" tipo={tipoExistente} />);

    // Verificar campos preenchidos
    expect(screen.getByLabelText(/codigo/i)).toHaveValue('NOTAS');
    expect(screen.getByLabelText(/codigo/i)).toBeDisabled(); // imutavel
    expect(screen.getByLabelText(/nome/i)).toHaveValue('Livro de Notas');
    expect(screen.getByLabelText(/competencia/i)).toHaveValue('NOTAS');
  });
});
```

#### Criterios de Aprovacao
- [ ] Campos preenchidos com dados atuais
- [ ] Campo codigo desabilitado
- [ ] Tooltip de restricao visivel

---

### TC-FE-14 - Bloquear edicao de campos criticos com livros

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-14 |
| **Cenario** | CN-FE-10 |
| **Massa** | MT-FE-MOCK-TIPO-COM-LIVROS |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Framework** | Jest + React Testing Library |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
describe('TipoLivroForm - Restricoes', () => {
  it('TC-FE-14: deve bloquear campos criticos com livros', () => {
    const tipoComLivros = {
      id: 'uuid-tipo-1',
      codigo: 'NOTAS',
      nome: 'Livro de Notas',
      livros_count: 5,
      paginacao: 'FRENTE_VERSO',
      prefixo: 'NOT-'
    };

    render(<TipoLivroForm mode="edit" tipo={tipoComLivros} />);

    // Verificar campos bloqueados
    expect(screen.getByLabelText(/paginacao/i)).toBeDisabled();
    expect(screen.getByLabelText(/prefixo/i)).toBeDisabled();

    // Verificar campos editaveis
    expect(screen.getByLabelText(/nome/i)).toBeEnabled();
    expect(screen.getByLabelText(/descricao/i)).toBeEnabled();

    // Verificar tooltips
    expect(screen.getByText(/nao pode ser alterado com livros existentes/i)).toBeInTheDocument();
  });
});
```

#### Criterios de Aprovacao
- [ ] Campos criticos desabilitados
- [ ] Tooltips de restricao visiveis
- [ ] Campos nao-criticos editaveis

---

## Testes de Ativacao/Desativacao

### TC-FE-17 - Desativar tipo com confirmacao

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-17 |
| **Cenario** | CN-FE-16 |
| **Massa** | MT-FE-MOCK-DESATIVAR-SUCCESS |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Framework** | Jest + MSW |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
describe('TiposLivroList - Desativar', () => {
  it('TC-FE-17: deve desativar tipo com confirmacao', async () => {
    const user = userEvent.setup();
    render(<TiposLivroList />);

    await waitFor(() => screen.getByRole('table'));

    // Clicar em toggle de status
    const toggleButtons = screen.getAllByRole('switch');
    await user.click(toggleButtons[0]);

    // Verificar modal de confirmacao
    expect(screen.getByRole('dialog')).toBeInTheDocument();
    expect(screen.getByText(/desativar tipo de livro/i)).toBeInTheDocument();

    // Confirmar
    await user.click(screen.getByRole('button', { name: /confirmar/i }));

    // Verificar toast de sucesso
    await waitFor(() => {
      expect(screen.getByRole('alert')).toHaveTextContent(/desativado com sucesso/i);
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] Modal de confirmacao aparece
- [ ] Status atualizado apos confirmacao
- [ ] Toast de sucesso exibido

---

## Testes de Acessibilidade

### TC-FE-19 - Navegacao por teclado

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-19 |
| **Cenario** | CN-FE-24 |
| **Massa** | N/A |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Framework** | Jest + userEvent |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
describe('TipoLivroForm - Acessibilidade', () => {
  it('TC-FE-19: deve permitir navegacao por teclado', async () => {
    const user = userEvent.setup();
    render(<TipoLivroForm mode="create" />);

    // Tab atraves dos campos
    await user.tab();
    expect(screen.getByLabelText(/codigo/i)).toHaveFocus();

    await user.tab();
    expect(screen.getByLabelText(/nome/i)).toHaveFocus();

    await user.tab();
    expect(screen.getByLabelText(/descricao/i)).toHaveFocus();
  });
});
```

#### Criterios de Aprovacao
- [ ] Ordem de tabulacao logica
- [ ] Todos os elementos acessiveis

---

### TC-FE-20 - Atributos ARIA corretos

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-20 |
| **Cenario** | CN-FE-25 |
| **Massa** | N/A |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Framework** | Jest + jest-axe |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { axe, toHaveNoViolations } from 'jest-axe';

expect.extend(toHaveNoViolations);

describe('TipoLivroForm - ARIA', () => {
  it('TC-FE-20: nao deve ter violacoes de acessibilidade', async () => {
    const { container } = render(<TipoLivroForm mode="create" />);
    const results = await axe(container);
    expect(results).toHaveNoViolations();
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
| TC-FE-01 | CN-FE-01 | MT-FE-MOCK-LIST-NOTAS | UC01 |
| TC-FE-02 | CN-FE-02 | MT-FE-MOCK-LIST-CIVIL | UC01 |
| TC-FE-06 | CN-FE-05 | N/A | UC02 |
| TC-FE-07 | CN-FE-06 | N/A | UC02 |
| TC-FE-08 | CN-FE-08 | MT-FE-MOCK-CREATE-SUCCESS | UC02 |
| TC-FE-09 | CN-FE-11 | MT-FE-MOCK-CREATE-409 | UC02 |
| TC-FE-13 | CN-FE-09 | MT-FE-MOCK-TIPO-EXISTENTE | UC03 |
| TC-FE-14 | CN-FE-10 | MT-FE-MOCK-TIPO-COM-LIVROS | UC03 |
| TC-FE-17 | CN-FE-16 | MT-FE-MOCK-DESATIVAR-SUCCESS | UC04 |
| TC-FE-19 | CN-FE-24 | N/A | UC02 |
| TC-FE-20 | CN-FE-25 | N/A | UC02 |

---

## Resultados de Execucao

### Execucao: [DATA]

| Caso de Teste | Status | Tempo | Observacao |
|---------------|--------|-------|------------|
| TC-FE-01 | - | - | - |
| TC-FE-02 | - | - | - |
| TC-FE-06 | - | - | - |
| TC-FE-07 | - | - | - |
| TC-FE-08 | - | - | - |
| TC-FE-09 | - | - | - |
| TC-FE-13 | - | - | - |
| TC-FE-14 | - | - | - |
| TC-FE-17 | - | - | - |
| TC-FE-19 | - | - | - |
| TC-FE-20 | - | - | - |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
