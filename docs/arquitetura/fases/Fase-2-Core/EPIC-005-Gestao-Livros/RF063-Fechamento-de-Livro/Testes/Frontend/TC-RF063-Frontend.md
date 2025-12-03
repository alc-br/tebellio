# Casos de Teste Frontend - RF063

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF063 - Fechamento de Livro
**CN Relacionado:** CN-RF063-Frontend
**MT Relacionado:** MT-RF063-Frontend
**Tipo:** Frontend (Componentes/UI)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Modal de Fechamento | 6 | TC-FE-01 a TC-FE-06 |
| Estados Visuais | 4 | TC-FE-07 a TC-FE-10 |
| Reabertura | 3 | TC-FE-11 a TC-FE-13 |
| Acessibilidade | 2 | TC-FE-14 a TC-FE-15 |
| **TOTAL** | **15** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 15 |
| Passou | 0 |
| Falhou | 0 |

---

## Principio de Teste Frontend

> **API sempre MOCKADA com MSW.** O frontend nao testa regras de negocio.
> Testamos COMO a interface REAGE a diferentes respostas.

---

## Testes do Modal de Fechamento

### TC-FE-01 - Renderizar modal de fechamento

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-01 |
| **Cenario** | CN-FE-02 |
| **Massa** | MT-FE-LIVRO-ABERTO |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Framework** | Jest + RTL |
| **Status** | Pendente |

#### Pre-condicoes
- Componente LivroDetalhes disponivel
- Livro com status ABERTO

#### Passos de Execucao

| Passo | Acao | Resultado Esperado |
|-------|------|-------------------|
| 1 | Renderizar componente | Livro exibido |
| 2 | Click em "Fechar Livro" | Modal abre |
| 3 | Verificar elementos | Todos presentes |

#### Codigo de Teste

```typescript
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { LivroDetalhes } from './LivroDetalhes';
import { mockLivroAberto } from '../mocks/livros';

describe('Modal de Fechamento', () => {
  it('TC-FE-01: deve renderizar modal completo', async () => {
    const user = userEvent.setup();
    render(<LivroDetalhes livro={mockLivroAberto} />);

    // Click no botao
    await user.click(screen.getByRole('button', { name: /fechar livro/i }));

    // Verificar modal aberto
    expect(screen.getByRole('dialog')).toBeInTheDocument();
    expect(screen.getByText(/fechar livro/i)).toBeInTheDocument();

    // Verificar campos
    expect(screen.getByLabelText(/motivo/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/observacao/i)).toBeInTheDocument();

    // Verificar botoes
    expect(screen.getByRole('button', { name: /cancelar/i })).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /confirmar/i })).toBeInTheDocument();
  });
});
```

#### Criterios de Aprovacao
- [ ] Modal abre ao clicar no botao
- [ ] Todos os campos visiveis
- [ ] Botoes presentes

---

### TC-FE-02 - Exibir resumo do livro no modal

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-02 |
| **Cenario** | CN-FE-03 |
| **Massa** | MT-FE-MOCK-RESUMO |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Framework** | Jest + MSW |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { server } from '../mocks/server';
import { rest } from 'msw';

describe('Resumo de Fechamento', () => {
  it('TC-FE-02: deve exibir resumo correto', async () => {
    // Mock da API
    server.use(
      rest.get('/api/livros/:id/resumo-fechamento', (req, res, ctx) => {
        return res(ctx.json({
          primeiro_ato: { numero: 1, data: '2024-01-15' },
          ultimo_ato: { numero: 500, data: '2024-12-01' },
          total_atos: 500,
          folhas_utilizadas: 450,
          folhas_em_branco: 50
        }));
      })
    );

    const user = userEvent.setup();
    render(<LivroDetalhes livro={mockLivroAberto} />);

    // Abrir modal
    await user.click(screen.getByRole('button', { name: /fechar livro/i }));

    // Aguardar carregamento do resumo
    await screen.findByText(/primeiro ato/i);

    // Verificar dados
    expect(screen.getByText(/ato 1 - 15\/01\/2024/i)).toBeInTheDocument();
    expect(screen.getByText(/ato 500 - 01\/12\/2024/i)).toBeInTheDocument();
    expect(screen.getByText(/500 atos/i)).toBeInTheDocument();
    expect(screen.getByText(/450 de 500/i)).toBeInTheDocument();
  });
});
```

#### Criterios de Aprovacao
- [ ] Resumo carregado da API
- [ ] Datas formatadas corretamente
- [ ] Numeros exibidos

---

### TC-FE-03 - Fechar livro com sucesso

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-03 |
| **Cenario** | CN-FE-05 |
| **Massa** | MT-FE-MOCK-SUCCESS |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Framework** | Jest + MSW |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
describe('Fechamento com Sucesso', () => {
  it('TC-FE-03: deve fechar livro e mostrar feedback', async () => {
    server.use(
      rest.post('/api/livros/:id/fechar', (req, res, ctx) => {
        return res(ctx.json({
          id: 'uuid-livro',
          status: 'FECHADO',
          data_encerramento: '2025-12-01T10:00:00Z'
        }));
      })
    );

    const user = userEvent.setup();
    render(<LivroDetalhes livro={mockLivroAberto} />);

    // Abrir modal e preencher
    await user.click(screen.getByRole('button', { name: /fechar livro/i }));
    await user.selectOptions(screen.getByLabelText(/motivo/i), 'ENCERRAMENTO_ANUAL');
    await user.type(screen.getByLabelText(/observacao/i), 'Fechamento de 2024');

    // Confirmar
    await user.click(screen.getByRole('button', { name: /confirmar/i }));

    // Verificar feedback
    await screen.findByText(/livro fechado com sucesso/i);

    // Verificar badge atualizado
    expect(screen.getByText(/fechado/i)).toBeInTheDocument();

    // Verificar botao desapareceu
    expect(screen.queryByRole('button', { name: /fechar livro/i })).not.toBeInTheDocument();
  });
});
```

#### Criterios de Aprovacao
- [ ] Requisicao enviada
- [ ] Toast de sucesso
- [ ] Badge atualizado
- [ ] Modal fechado

---

### TC-FE-04 - Exibir erro de pendencias

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-04 |
| **Cenario** | CN-FE-09 |
| **Massa** | MT-FE-MOCK-PENDENCIAS |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Framework** | Jest + MSW |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
describe('Erro de Pendencias', () => {
  it('TC-FE-04: deve mostrar erro e lista de pendencias', async () => {
    server.use(
      rest.post('/api/livros/:id/fechar', (req, res, ctx) => {
        return res(
          ctx.status(400),
          ctx.json({
            message: 'Finalize os atos pendentes antes de fechar',
            pendencias: {
              atos_rascunho: ['uuid-ato-1', 'uuid-ato-2']
            }
          })
        );
      })
    );

    const user = userEvent.setup();
    render(<LivroDetalhes livro={mockLivroAberto} />);

    // Tentar fechar
    await user.click(screen.getByRole('button', { name: /fechar livro/i }));
    await user.selectOptions(screen.getByLabelText(/motivo/i), 'ENCERRAMENTO_ANUAL');
    await user.click(screen.getByRole('button', { name: /confirmar/i }));

    // Verificar erro
    await screen.findByText(/finalize os atos pendentes/i);
    expect(screen.getByText(/2 atos em rascunho/i)).toBeInTheDocument();

    // Modal permanece aberto
    expect(screen.getByRole('dialog')).toBeInTheDocument();
  });
});
```

---

### TC-FE-05 - Validar motivo obrigatorio

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-05 |
| **Cenario** | CN-FE-10 |
| **Massa** | N/A |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Framework** | Jest + RTL |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
describe('Validacao de Formulario', () => {
  it('TC-FE-05: deve bloquear submit sem motivo', async () => {
    const user = userEvent.setup();
    render(<LivroDetalhes livro={mockLivroAberto} />);

    // Abrir modal
    await user.click(screen.getByRole('button', { name: /fechar livro/i }));

    // Tentar confirmar sem motivo
    await user.click(screen.getByRole('button', { name: /confirmar/i }));

    // Verificar erro
    expect(screen.getByText(/motivo.*obrigatorio/i)).toBeInTheDocument();

    // Campo destacado
    expect(screen.getByLabelText(/motivo/i)).toHaveAttribute('aria-invalid', 'true');
  });
});
```

---

## Testes de Estados Visuais

### TC-FE-07 - Exibir badge de status

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-07 |
| **Cenario** | CN-FE-06 |
| **Massa** | MT-FE-LIVROS-VARIOS-STATUS |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
describe('Badge de Status', () => {
  it('TC-FE-07: deve exibir badges com cores corretas', () => {
    const { rerender } = render(<LivroCard livro={{ status: 'ABERTO' }} />);
    expect(screen.getByText(/aberto/i)).toHaveClass('badge-green');

    rerender(<LivroCard livro={{ status: 'FECHADO' }} />);
    expect(screen.getByText(/fechado/i)).toHaveClass('badge-orange');

    rerender(<LivroCard livro={{ status: 'ARQUIVADO' }} />);
    expect(screen.getByText(/arquivado/i)).toHaveClass('badge-gray');
  });
});
```

---

## Testes de Reabertura

### TC-FE-11 - Modal de reabertura

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-11 |
| **Cenario** | CN-FE-08 |
| **Massa** | MT-FE-LIVRO-FECHADO |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

---

## Testes de Acessibilidade

### TC-FE-14 - Navegacao por teclado

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-14 |
| **Cenario** | CN-FE-19 |
| **Massa** | N/A |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
describe('Acessibilidade', () => {
  it('TC-FE-14: deve permitir navegacao por teclado', async () => {
    const user = userEvent.setup();
    render(<LivroDetalhes livro={mockLivroAberto} />);

    await user.click(screen.getByRole('button', { name: /fechar livro/i }));

    // Tab para motivo
    await user.tab();
    expect(screen.getByLabelText(/motivo/i)).toHaveFocus();

    // Tab para observacao
    await user.tab();
    expect(screen.getByLabelText(/observacao/i)).toHaveFocus();

    // Tab para cancelar
    await user.tab();
    expect(screen.getByRole('button', { name: /cancelar/i })).toHaveFocus();

    // Tab para confirmar
    await user.tab();
    expect(screen.getByRole('button', { name: /confirmar/i })).toHaveFocus();

    // ESC fecha modal
    await user.keyboard('{Escape}');
    expect(screen.queryByRole('dialog')).not.toBeInTheDocument();
  });
});
```

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | UC |
|---------------|---------|-------|-----|
| TC-FE-01 | CN-FE-02 | MT-FE-LIVRO-ABERTO | UC01 |
| TC-FE-02 | CN-FE-03 | MT-FE-MOCK-RESUMO | UC01 |
| TC-FE-03 | CN-FE-05 | MT-FE-MOCK-SUCCESS | UC01 |
| TC-FE-04 | CN-FE-09 | MT-FE-MOCK-PENDENCIAS | UC01 |
| TC-FE-05 | CN-FE-10 | N/A | UC01 |
| TC-FE-07 | CN-FE-06 | MT-FE-LIVROS-VARIOS | UC01 |
| TC-FE-14 | CN-FE-19 | N/A | UC01 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
