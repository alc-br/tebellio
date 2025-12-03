# Casos de Teste - RF021 - Frontend

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF021 - Indexacao com Metadados
**Camada:** Frontend
**Framework:** React Testing Library + MSW

---

## Indice de Casos

| ID | Caso de Teste | Tipo | Prioridade |
|----|---------------|------|------------|
| TC-FE-001 | Renderizacao do FormularioIndexacao | Componente | Alta |
| TC-FE-002 | Exibicao de sugestoes com badge de confianca | Componente | Alta |
| TC-FE-003 | Validacao de CPF em tempo real | Integracao | Alta |
| TC-FE-004 | Auto-complete com debounce | Componente | Media |
| TC-FE-005 | Edicao e salvamento de metadados | Integracao | Alta |
| TC-FE-006 | Busca com filtros multiplos | Integracao | Alta |
| TC-FE-007 | Highlight de termos nos resultados | Componente | Media |
| TC-FE-008 | Config de schema (Admin) | Integracao | Media |

---

## TC-FE-001: Renderizacao do FormularioIndexacao

### Codigo do Teste
```typescript
import { render, screen } from '@testing-library/react';
import { FormularioIndexacao } from './FormularioIndexacao';
import { server } from '../mocks/server';

describe('FormularioIndexacao', () => {
  beforeAll(() => server.listen());
  afterEach(() => server.resetHandlers());
  afterAll(() => server.close());

  it('deve renderizar campos baseados no schema', async () => {
    render(<FormularioIndexacao tipo="CERTIDAO_NASCIMENTO" />);

    expect(await screen.findByLabelText(/Nome do Registrado/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/Data de Nascimento/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/Nome do Pai/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/Nome da Mae/i)).toBeInTheDocument();
  });

  it('deve marcar campos obrigatorios com asterisco', async () => {
    render(<FormularioIndexacao tipo="CERTIDAO_NASCIMENTO" />);

    const nomeLabel = await screen.findByText(/Nome do Registrado \*/);
    expect(nomeLabel).toBeInTheDocument();
  });

  it('deve renderizar tipos de input corretos', async () => {
    render(<FormularioIndexacao tipo="CERTIDAO_NASCIMENTO" />);

    const inputNome = await screen.findByLabelText(/Nome do Registrado/i);
    expect(inputNome).toHaveAttribute('type', 'text');

    const inputData = screen.getByLabelText(/Data de Nascimento/i);
    expect(inputData).toHaveAttribute('type', 'date');
  });
});
```

### Mock MSW
```typescript
// mocks/handlers.ts
export const handlers = [
  rest.get('/api/v1/schemas/:tipo', (req, res, ctx) => {
    return res(
      ctx.json({
        tipo: 'CERTIDAO_NASCIMENTO',
        campos: [
          { nome: 'nome_registrado', label: 'Nome do Registrado', tipo: 'text', obrigatorio: true },
          { nome: 'data_nascimento', label: 'Data de Nascimento', tipo: 'date', obrigatorio: true },
          { nome: 'nome_pai', label: 'Nome do Pai', tipo: 'text', obrigatorio: false },
          { nome: 'nome_mae', label: 'Nome da Mae', tipo: 'text', obrigatorio: true }
        ]
      })
    );
  })
];
```

---

## TC-FE-002: Exibicao de Sugestoes com Badge de Confianca

### Codigo do Teste
```typescript
import { render, screen } from '@testing-library/react';
import { SugestoesMetadados } from './SugestoesMetadados';

describe('SugestoesMetadados', () => {
  it('deve exibir icone de IA e badge de confianca', async () => {
    render(<SugestoesMetadados documentoId="uuid-001" />);

    // Aguarda carregar sugestoes
    expect(await screen.findByText(/🤖/)).toBeInTheDocument();
    expect(screen.getByText(/95%/)).toBeInTheDocument();
    expect(screen.getByText(/98%/)).toBeInTheDocument();
  });

  it('deve usar cores baseadas na confianca', async () => {
    render(<SugestoesMetadados documentoId="uuid-001" />);

    const badgeAlta = await screen.findByText(/95%/);
    expect(badgeAlta).toHaveClass('badge-success'); // Verde

    const badgeMedia = screen.getByText(/72%/);
    expect(badgeMedia).toHaveClass('badge-warning'); // Amarelo
  });

  it('deve permitir confirmar sugestao', async () => {
    const onConfirmar = jest.fn();
    render(<SugestoesMetadados documentoId="uuid-001" onConfirmar={onConfirmar} />);

    const btnConfirmar = await screen.findByRole('button', { name: /Confirmar/ });
    fireEvent.click(btnConfirmar);

    expect(onConfirmar).toHaveBeenCalledWith({
      campo: 'nome_registrado',
      valor: 'Joao da Silva Santos'
    });
  });
});
```

### Mock MSW
```typescript
rest.get('/api/v1/documentos/:id/metadados-sugeridos', (req, res, ctx) => {
  return res(
    ctx.json({
      sugestoes: {
        nome_registrado: { valor: 'Joao da Silva Santos', confianca: 0.95 },
        data_nascimento: { valor: '2025-01-15', confianca: 0.98 },
        nome_pai: { valor: 'Jose Santos', confianca: 0.72 }
      }
    })
  );
});
```

---

## TC-FE-003: Validacao de CPF em Tempo Real

### Codigo do Teste
```typescript
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import { CampoCPF } from './CampoCPF';

describe('CampoCPF', () => {
  it('deve validar CPF correto', async () => {
    render(<CampoCPF name="cpf" />);

    const input = screen.getByLabelText(/CPF/i);
    fireEvent.change(input, { target: { value: '123.456.789-09' } });

    await waitFor(() => {
      expect(screen.getByText(/✓/)).toBeInTheDocument();
    });
  });

  it('deve exibir erro para CPF invalido', async () => {
    render(<CampoCPF name="cpf" />);

    const input = screen.getByLabelText(/CPF/i);
    fireEvent.change(input, { target: { value: '123.456.789-00' } });

    await waitFor(() => {
      expect(screen.getByText(/CPF invalido/i)).toBeInTheDocument();
    });
  });

  it('deve aplicar mascara de formatacao', () => {
    render(<CampoCPF name="cpf" />);

    const input = screen.getByLabelText(/CPF/i) as HTMLInputElement;
    fireEvent.change(input, { target: { value: '12345678909' } });

    expect(input.value).toBe('123.456.789-09');
  });
});
```

---

## TC-FE-004: Auto-Complete com Debounce

### Codigo do Teste
```typescript
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import { AutoCompleteNome } from './AutoCompleteNome';

describe('AutoCompleteNome', () => {
  jest.useFakeTimers();

  it('deve buscar sugestoes apos debounce', async () => {
    render(<AutoCompleteNome name="nome_pai" />);

    const input = screen.getByRole('textbox');
    fireEvent.change(input, { target: { value: 'Jose' } });

    // Nao deve buscar imediatamente
    expect(screen.queryByRole('listbox')).not.toBeInTheDocument();

    // Avanca timer para debounce (300ms)
    jest.advanceTimersByTime(300);

    await waitFor(() => {
      expect(screen.getByRole('listbox')).toBeInTheDocument();
      expect(screen.getByText('Jose Santos Silva')).toBeInTheDocument();
    });
  });

  it('deve navegar por teclado', async () => {
    render(<AutoCompleteNome name="nome_pai" />);

    const input = screen.getByRole('textbox');
    fireEvent.change(input, { target: { value: 'Jose' } });
    jest.advanceTimersByTime(300);

    await waitFor(() => screen.getByRole('listbox'));

    fireEvent.keyDown(input, { key: 'ArrowDown' });
    fireEvent.keyDown(input, { key: 'Enter' });

    expect(input).toHaveValue('Jose Santos Silva');
  });
});
```

### Mock MSW
```typescript
rest.get('/api/v1/autocomplete/nomes', (req, res, ctx) => {
  const query = req.url.searchParams.get('q') || '';
  const sugestoes = ['Jose Santos Silva', 'Jose Santos Oliveira']
    .filter(nome => nome.toLowerCase().includes(query.toLowerCase()));

  return res(ctx.json({ sugestoes }));
});
```

---

## TC-FE-005: Edicao e Salvamento de Metadados

### Codigo do Teste
```typescript
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import { EdicaoMetadados } from './EdicaoMetadados';

describe('EdicaoMetadados', () => {
  it('deve salvar metadados editados', async () => {
    render(<EdicaoMetadados documentoId="uuid-001" />);

    // Editar campo
    const inputNome = await screen.findByLabelText(/Nome/i);
    fireEvent.change(inputNome, { target: { value: 'Joao da Silva Santos Junior' } });

    // Salvar
    const btnSalvar = screen.getByRole('button', { name: /Salvar/i });
    fireEvent.click(btnSalvar);

    // Verificar feedback
    await waitFor(() => {
      expect(screen.getByText(/Metadados atualizados com sucesso/i)).toBeInTheDocument();
    });
  });

  it('deve marcar campo como editado manualmente', async () => {
    render(<EdicaoMetadados documentoId="uuid-001" />);

    const inputNome = await screen.findByLabelText(/Nome/i);
    fireEvent.change(inputNome, { target: { value: 'Novo Nome' } });

    expect(screen.getByText(/Editado/i)).toBeInTheDocument();
  });

  it('deve desabilitar botao durante salvamento', async () => {
    render(<EdicaoMetadados documentoId="uuid-001" />);

    const btnSalvar = screen.getByRole('button', { name: /Salvar/i });
    fireEvent.click(btnSalvar);

    expect(btnSalvar).toBeDisabled();

    await waitFor(() => {
      expect(btnSalvar).not.toBeDisabled();
    });
  });
});
```

### Mock MSW
```typescript
rest.put('/api/v1/documentos/:id/metadados', async (req, res, ctx) => {
  return res(
    ctx.delay(1000),
    ctx.json({ success: true, metadados_atualizados: await req.json() })
  );
});
```

---

## TC-FE-006: Busca com Filtros Multiplos

### Codigo do Teste
```typescript
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import { BuscaAvancada } from './BuscaAvancada';

describe('BuscaAvancada', () => {
  it('deve aplicar multiplos filtros', async () => {
    render(<BuscaAvancada />);

    // Selecionar tipo
    const selectTipo = screen.getByLabelText(/Tipo/i);
    fireEvent.change(selectTipo, { target: { value: 'CERTIDAO_NASCIMENTO' } });

    // Selecionar data
    const inputDataInicio = screen.getByLabelText(/Data Inicio/i);
    fireEvent.change(inputDataInicio, { target: { value: '2025-01-01' } });

    // Buscar
    const btnBuscar = screen.getByRole('button', { name: /Buscar/i });
    fireEvent.click(btnBuscar);

    // Verificar resultados
    await waitFor(() => {
      expect(screen.getByText(/45 documentos encontrados/i)).toBeInTheDocument();
    });
  });

  it('deve persistir filtros na URL', async () => {
    const { history } = render(<BuscaAvancada />);

    const selectTipo = screen.getByLabelText(/Tipo/i);
    fireEvent.change(selectTipo, { target: { value: 'CERTIDAO_NASCIMENTO' } });

    const btnBuscar = screen.getByRole('button', { name: /Buscar/i });
    fireEvent.click(btnBuscar);

    await waitFor(() => {
      expect(window.location.search).toContain('tipo=CERTIDAO_NASCIMENTO');
    });
  });
});
```

---

## TC-FE-007: Highlight de Termos nos Resultados

### Codigo do Teste
```typescript
import { render, screen } from '@testing-library/react';
import { ResultadosBusca } from './ResultadosBusca';

describe('ResultadosBusca', () => {
  it('deve destacar termos buscados com <mark>', async () => {
    const resultados = {
      hits: [{
        documento_id: 'uuid-001',
        highlight: 'nasceu <mark>JOAO DA SILVA</mark> filho de...'
      }]
    };

    render(<ResultadosBusca resultados={resultados} />);

    const mark = screen.getByText('JOAO DA SILVA');
    expect(mark.tagName).toBe('MARK');
  });

  it('deve ordenar por relevancia (score)', () => {
    const resultados = {
      hits: [
        { documento_id: 'uuid-001', score: 8.5 },
        { documento_id: 'uuid-002', score: 9.2 },
        { documento_id: 'uuid-003', score: 7.1 }
      ]
    };

    render(<ResultadosBusca resultados={resultados} />);

    const scores = screen.getAllByText(/Score:/);
    expect(scores[0]).toHaveTextContent('9.2');
    expect(scores[1]).toHaveTextContent('8.5');
    expect(scores[2]).toHaveTextContent('7.1');
  });
});
```

---

## TC-FE-008: Config de Schema (Admin)

### Codigo do Teste
```typescript
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import { ConfigSchema } from './ConfigSchema';

describe('ConfigSchema (Admin)', () => {
  it('deve adicionar novo campo ao schema', async () => {
    render(<ConfigSchema tipo="CERTIDAO_NASCIMENTO" />);

    const btnAdicionar = screen.getByRole('button', { name: /Adicionar Campo/i });
    fireEvent.click(btnAdicionar);

    // Preencher formulario
    fireEvent.change(screen.getByLabelText(/Nome do Campo/i), {
      target: { value: 'observacoes' }
    });
    fireEvent.change(screen.getByLabelText(/Tipo/i), {
      target: { value: 'textarea' }
    });

    // Salvar
    const btnSalvar = screen.getByRole('button', { name: /Salvar/i });
    fireEvent.click(btnSalvar);

    await waitFor(() => {
      expect(screen.getByText(/Campo adicionado com sucesso/i)).toBeInTheDocument();
    });
  });

  it('deve reordenar campos com drag-and-drop', () => {
    // Mock DnD library
    render(<ConfigSchema tipo="CERTIDAO_NASCIMENTO" />);

    // Simular drag
    // ... logica de teste de DnD
  });
});
```

---

## Configuracao de Testes

```typescript
// setupTests.ts
import '@testing-library/jest-dom';
import { server } from './mocks/server';

beforeAll(() => server.listen());
afterEach(() => server.resetHandlers());
afterAll(() => server.close());
```

```typescript
// mocks/server.ts
import { setupServer } from 'msw/node';
import { handlers } from './handlers';

export const server = setupServer(...handlers);
```

---

## Metricas de Qualidade

| Metrica | Meta | Observacao |
|---------|------|------------|
| Cobertura | > 80% | Componentes React |
| A11y Score | A | WCAG 2.1 AA |
| Performance | > 90 | Lighthouse |
| Bundle Size | < 500KB | Gzip |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente QA | Versao inicial dos casos frontend |
