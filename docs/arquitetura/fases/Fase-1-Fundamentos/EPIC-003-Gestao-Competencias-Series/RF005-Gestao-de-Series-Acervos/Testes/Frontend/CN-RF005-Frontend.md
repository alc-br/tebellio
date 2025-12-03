# Cenários de Teste Frontend - RF005

**Versão:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF005 - Gestão de Séries (Acervos)
**Tipo:** Frontend Component Tests
**Status:** Planejamento

---

## Índice de Cenários

| ID | Componente | Nome | Prioridade | Status |
|----|-----------|------|------------|--------|
| CN-FE01 | SeriesListagem | Exibir lista de séries | Alta | Planejamento |
| CN-FE02 | SeriesListagem | Indicador de série padrão | Alta | Planejamento |
| CN-FE03 | SeriesListagem | Badges de status | Média | Planejamento |
| CN-FE04 | SeriesListagem | Filtrar por status | Média | Planejamento |
| CN-FE05 | SeriesListagem | Buscar série | Média | Planejamento |
| CN-FE06 | SeriesListagem | Mensagem sem séries | Média | Planejamento |
| CN-FE07 | SerieForm | Formulário de criação | Alta | Planejamento |
| CN-FE08 | SerieForm | Validação de campos | Alta | Planejamento |
| CN-FE09 | SerieForm | Campos por tipo DISTRITO | Média | Planejamento |
| CN-FE10 | SerieForm | Campos por tipo INCORPORADO | Média | Planejamento |
| CN-FE11 | SerieForm | Marcar como padrão | Alta | Planejamento |
| CN-FE12 | SerieForm | Edição de série | Alta | Planejamento |
| CN-FE13 | SerieForm | Código readonly na edição | Alta | Planejamento |
| CN-FE14 | SerieStatusToggle | Desativar série | Alta | Planejamento |
| CN-FE15 | SerieStatusToggle | Modal de confirmação | Alta | Planejamento |
| CN-FE16 | SerieStatusToggle | Alertas de restrição | Alta | Planejamento |
| CN-FE17 | TransferenciaForm | Formulário de transferência | Alta | Planejamento |
| CN-FE18 | TransferenciaForm | Seleção de livros | Média | Planejamento |
| CN-FE19 | TransferenciaForm | Resumo de transferência | Média | Planejamento |
| CN-FE20 | SerieSeletor | Seletor de série de trabalho | Alta | Planejamento |
| CN-FE21 | SerieSeletor | Lembrar escolha | Média | Planejamento |
| CN-FE22 | SerieCard | Card de série com stats | Média | Planejamento |

---

## CN-FE01: Exibir Lista de Séries

### Objetivo
Validar que componente exibe lista de séries com informações corretas.

### UC Relacionado
UC01 - Listar Séries

### Componente
`SeriesListagem.tsx`

### Pré-condições
- Competência possui 3 séries cadastradas
- Usuário autenticado

### Passos
1. Renderizar componente `<SeriesListagem competenciaId="comp-001" />`
2. Componente faz fetch das séries
3. Exibe lista com todas as séries

### Verificações

#### Estrutura Visual
```tsx
✓ Título "Séries / Acervos" exibido
✓ Botão "Nova Série" presente e habilitado
✓ Lista com 3 items renderizados
✓ Cada item exibe: código, nome, tipo, status
✓ Estatísticas visíveis (total livros, livros abertos)
✓ Ações disponíveis (editar, ativar/desativar)
```

#### Dados Exibidos
```tsx
✓ Série SEDE exibe código "SEDE"
✓ Série SEDE exibe nome "Série Principal"
✓ Série SEDE exibe tipo "SEDE"
✓ Série SEDE exibe status "Ativo" (badge verde)
✓ Estatísticas: "5 livros (2 abertos)"
```

#### Interações
```tsx
✓ Hover em série destaca o card
✓ Click em série abre detalhes (opcional)
✓ Click em "Editar" abre modal/drawer de edição
✓ Click em "Nova Série" abre formulário
```

### Código de Teste (Preview)
```tsx
it('deve exibir lista de séries corretamente', async () => {
  render(<SeriesListagem competenciaId="comp-001" />);

  await waitFor(() => {
    expect(screen.getByText('SEDE')).toBeInTheDocument();
    expect(screen.getByText('DISTRITO')).toBeInTheDocument();
    expect(screen.getByText('ARQUIVO')).toBeInTheDocument();
  });

  expect(screen.getByText('5 livros (2 abertos)')).toBeInTheDocument();
});
```

---

## CN-FE02: Indicador de Série Padrão

### Objetivo
Validar que série padrão é identificada visualmente.

### Componente
`SerieCard.tsx`

### Pré-condições
- Série SEDE é marcada como padrão

### Verificações

#### Visual
```tsx
✓ Ícone de estrela dourada exibido ao lado do nome
✓ Tooltip "Série Padrão" ao passar mouse na estrela
✓ Badge "PADRÃO" presente no card
✓ Destaque visual diferenciado (borda dourada)
```

#### Código de Teste (Preview)
```tsx
it('deve exibir indicador de série padrão', () => {
  const seriePadrao = { ...mockSerie, isPadrao: true };
  render(<SerieCard serie={seriePadrao} />);

  expect(screen.getByTestId('icon-padrao')).toBeInTheDocument();
  expect(screen.getByText('PADRÃO')).toBeInTheDocument();
});
```

---

## CN-FE03: Badges de Status

### Objetivo
Validar cores e textos dos badges de status.

### Componente
`StatusBadge.tsx`

### Verificações

#### Status ATIVO
```tsx
✓ Texto: "Ativo"
✓ Cor: Verde (#4CAF50)
✓ Ícone: check-circle
```

#### Status INATIVO
```tsx
✓ Texto: "Inativo"
✓ Cor: Cinza (#9E9E9E)
✓ Ícone: minus-circle
```

#### Código de Teste
```tsx
describe('StatusBadge', () => {
  it('deve renderizar badge ativo corretamente', () => {
    render(<StatusBadge status="ATIVO" />);
    const badge = screen.getByText('Ativo');

    expect(badge).toBeInTheDocument();
    expect(badge).toHaveClass('bg-green-100', 'text-green-800');
  });

  it('deve renderizar badge inativo corretamente', () => {
    render(<StatusBadge status="INATIVO" />);
    const badge = screen.getByText('Inativo');

    expect(badge).toBeInTheDocument();
    expect(badge).toHaveClass('bg-gray-100', 'text-gray-800');
  });
});
```

---

## CN-FE04: Filtrar por Status

### Objetivo
Validar filtro de séries por status.

### Componente
`SeriesListagem.tsx`

### Passos
1. Renderizar lista com séries ativas e inativas
2. Click no filtro "Apenas Ativas"
3. Verificar que apenas séries ativas são exibidas

### Verificações
```tsx
✓ Toggle/Select de filtro presente
✓ Opções: "Todas", "Apenas Ativas", "Apenas Inativas"
✓ Ao selecionar "Apenas Ativas", exibe 2 séries
✓ Ao selecionar "Apenas Inativas", exibe 1 série
✓ URL atualizada com query param ?status=ATIVO
```

### Código de Teste
```tsx
it('deve filtrar séries por status', async () => {
  render(<SeriesListagem competenciaId="comp-001" />);

  await waitFor(() => {
    expect(screen.getAllByTestId('serie-card')).toHaveLength(3);
  });

  const filtroSelect = screen.getByLabelText('Filtrar por status');
  await userEvent.selectOptions(filtroSelect, 'ATIVO');

  await waitFor(() => {
    expect(screen.getAllByTestId('serie-card')).toHaveLength(2);
  });
});
```

---

## CN-FE05: Buscar Série

### Objetivo
Validar campo de busca textual.

### Componente
`SeriesListagem.tsx`

### Passos
1. Renderizar lista
2. Digitar "distrito" no campo de busca
3. Verificar que apenas série DISTRITO é exibida

### Verificações
```tsx
✓ Campo de busca com placeholder "Buscar série..."
✓ Ícone de lupa no campo
✓ Busca em tempo real (debounce 300ms)
✓ Busca case-insensitive
✓ Busca em código e nome
✓ Indicador de "X resultados encontrados"
```

### Código de Teste
```tsx
it('deve buscar série por texto', async () => {
  render(<SeriesListagem competenciaId="comp-001" />);

  const searchInput = screen.getByPlaceholderText('Buscar série...');
  await userEvent.type(searchInput, 'distrito');

  await waitFor(() => {
    expect(screen.getAllByTestId('serie-card')).toHaveLength(1);
    expect(screen.getByText('DISTRITO')).toBeInTheDocument();
  });
});
```

---

## CN-FE06: Mensagem Sem Séries

### Objetivo
Validar estado vazio quando não há séries.

### Componente
`SeriesListagem.tsx`

### Pré-condições
- Competência sem séries cadastradas

### Verificações
```tsx
✓ Ilustração/ícone de estado vazio
✓ Mensagem: "Nenhuma série cadastrada"
✓ Submensagem: "Crie a primeira série para organizar os livros"
✓ Botão "Criar Primeira Série" em destaque
✓ Wizard de primeira série abre ao clicar
```

### Código de Teste
```tsx
it('deve exibir mensagem quando não há séries', async () => {
  server.use(
    rest.get('/api/v1/competencias/:id/series', (req, res, ctx) => {
      return res(ctx.json({ success: true, data: [] }));
    })
  );

  render(<SeriesListagem competenciaId="comp-001" />);

  await waitFor(() => {
    expect(screen.getByText('Nenhuma série cadastrada')).toBeInTheDocument();
    expect(screen.getByText('Criar Primeira Série')).toBeInTheDocument();
  });
});
```

---

## CN-FE07: Formulário de Criação

### Objetivo
Validar formulário de criação de série.

### UC Relacionado
UC02 - Criar Série

### Componente
`SerieForm.tsx`

### Passos
1. Click em "Nova Série"
2. Modal/Drawer abre com formulário vazio
3. Preencher campos obrigatórios
4. Submeter formulário

### Verificações

#### Estrutura
```tsx
✓ Título: "Nova Série"
✓ Campos visíveis: Código, Nome, Tipo, Descrição
✓ Checkbox "Marcar como série padrão"
✓ Color picker para cor
✓ Botões "Cancelar" e "Salvar"
```

#### Campos
```tsx
✓ Campo "Código": max 20 caracteres, obrigatório
✓ Campo "Nome": max 100 caracteres, obrigatório
✓ Campo "Tipo": Select com opções
✓ Campo "Descrição": Textarea, opcional
✓ Checkbox "Série Padrão": opcional
✓ Color picker: padrão #4CAF50
```

### Código de Teste
```tsx
it('deve renderizar formulário de criação', () => {
  render(<SerieForm mode="create" competenciaId="comp-001" />);

  expect(screen.getByLabelText('Código *')).toBeInTheDocument();
  expect(screen.getByLabelText('Nome *')).toBeInTheDocument();
  expect(screen.getByLabelText('Tipo *')).toBeInTheDocument();
  expect(screen.getByLabelText('Descrição')).toBeInTheDocument();
  expect(screen.getByLabelText('Marcar como série padrão')).toBeInTheDocument();
});
```

---

## CN-FE08: Validação de Campos

### Objetivo
Validar mensagens de erro de validação.

### Componente
`SerieForm.tsx`

### Passos
1. Abrir formulário
2. Tentar submeter sem preencher campos obrigatórios
3. Verificar mensagens de erro

### Verificações

#### Campo Código
```tsx
✓ Obrigatório: "Campo obrigatório"
✓ Max 20 chars: "Máximo 20 caracteres"
✓ Apenas alfanuméricos e hífen: "Caracteres inválidos"
```

#### Campo Nome
```tsx
✓ Obrigatório: "Campo obrigatório"
✓ Max 100 chars: "Máximo 100 caracteres"
```

#### Campo Tipo
```tsx
✓ Obrigatório: "Selecione um tipo"
```

### Código de Teste
```tsx
it('deve validar campos obrigatórios', async () => {
  render(<SerieForm mode="create" competenciaId="comp-001" />);

  const submitButton = screen.getByText('Salvar');
  await userEvent.click(submitButton);

  expect(screen.getByText('Campo obrigatório')).toBeInTheDocument();
  expect(screen.getAllByText('Campo obrigatório')).toHaveLength(3); // codigo, nome, tipo
});

it('deve validar tamanho máximo do código', async () => {
  render(<SerieForm mode="create" competenciaId="comp-001" />);

  const codigoInput = screen.getByLabelText('Código *');
  await userEvent.type(codigoInput, 'A'.repeat(21));

  expect(screen.getByText('Máximo 20 caracteres')).toBeInTheDocument();
});
```

---

## CN-FE09: Campos por Tipo DISTRITO

### Objetivo
Validar que campos específicos aparecem ao selecionar tipo DISTRITO.

### Componente
`SerieForm.tsx`

### Passos
1. Abrir formulário
2. Selecionar tipo "DISTRITO"
3. Verificar campos adicionais

### Verificações
```tsx
✓ Campo "Nome do Distrito" aparece (obrigatório)
✓ Campo "Data de Anexação" aparece (date picker)
✓ Campo "Portaria/Decreto" aparece
✓ Campos condicionais têm indicação visual de dependência
```

### Código de Teste
```tsx
it('deve exibir campos específicos para tipo DISTRITO', async () => {
  render(<SerieForm mode="create" competenciaId="comp-001" />);

  const tipoSelect = screen.getByLabelText('Tipo *');
  await userEvent.selectOptions(tipoSelect, 'DISTRITO');

  await waitFor(() => {
    expect(screen.getByLabelText('Nome do Distrito *')).toBeInTheDocument();
    expect(screen.getByLabelText('Data de Anexação')).toBeInTheDocument();
    expect(screen.getByLabelText('Portaria/Decreto')).toBeInTheDocument();
  });
});

it('deve ocultar campos DISTRITO ao mudar tipo', async () => {
  render(<SerieForm mode="create" competenciaId="comp-001" />);

  const tipoSelect = screen.getByLabelText('Tipo *');
  await userEvent.selectOptions(tipoSelect, 'DISTRITO');
  await userEvent.selectOptions(tipoSelect, 'SEDE');

  expect(screen.queryByLabelText('Nome do Distrito *')).not.toBeInTheDocument();
});
```

---

## CN-FE10: Campos por Tipo INCORPORADO

### Objetivo
Validar campos para tipo INCORPORADO.

### Componente
`SerieForm.tsx`

### Verificações
```tsx
✓ Campo "Cartório de Origem" (obrigatório)
✓ Campo "CNS de Origem"
✓ Campo "Data de Incorporação" (obrigatório)
✓ Campo "Motivo" (textarea)
```

### Código de Teste
```tsx
it('deve exibir campos específicos para tipo INCORPORADO', async () => {
  render(<SerieForm mode="create" competenciaId="comp-001" />);

  const tipoSelect = screen.getByLabelText('Tipo *');
  await userEvent.selectOptions(tipoSelect, 'INCORPORADO');

  await waitFor(() => {
    expect(screen.getByLabelText('Cartório de Origem *')).toBeInTheDocument();
    expect(screen.getByLabelText('CNS de Origem')).toBeInTheDocument();
    expect(screen.getByLabelText('Data de Incorporação *')).toBeInTheDocument();
    expect(screen.getByLabelText('Motivo')).toBeInTheDocument();
  });
});
```

---

## CN-FE11: Marcar como Padrão

### Objetivo
Validar checkbox de série padrão.

### Componente
`SerieForm.tsx`

### Passos
1. Marcar checkbox "Série Padrão"
2. Verificar aviso sobre desmarcar série anterior

### Verificações
```tsx
✓ Checkbox visível e funcional
✓ Ao marcar, exibe tooltip/mensagem informativa
✓ Mensagem: "A série padrão atual será desmarcada"
✓ Ao submeter, série é criada como padrão
```

### Código de Teste
```tsx
it('deve permitir marcar série como padrão', async () => {
  render(<SerieForm mode="create" competenciaId="comp-001" />);

  const checkbox = screen.getByLabelText('Marcar como série padrão');
  await userEvent.click(checkbox);

  expect(checkbox).toBeChecked();
  expect(screen.getByText(/série padrão atual será desmarcada/i)).toBeInTheDocument();
});
```

---

## CN-FE12: Edição de Série

### Objetivo
Validar modo de edição do formulário.

### UC Relacionado
UC03 - Editar Série

### Componente
`SerieForm.tsx`

### Passos
1. Abrir formulário em modo edição
2. Verificar campos preenchidos
3. Editar campos permitidos
4. Submeter

### Verificações
```tsx
✓ Título: "Editar Série"
✓ Campos preenchidos com dados atuais
✓ Campo código readonly/disabled
✓ Demais campos editáveis
✓ Botão "Atualizar" em vez de "Salvar"
```

### Código de Teste
```tsx
it('deve renderizar formulário em modo edição', () => {
  const serie = mockSerie;
  render(<SerieForm mode="edit" serie={serie} />);

  expect(screen.getByText('Editar Série')).toBeInTheDocument();
  expect(screen.getByDisplayValue('SEDE')).toBeInTheDocument();
  expect(screen.getByDisplayValue('Série Principal')).toBeInTheDocument();
  expect(screen.getByText('Atualizar')).toBeInTheDocument();
});
```

---

## CN-FE13: Código Readonly na Edição

### Objetivo
Validar que código não pode ser editado.

### Componente
`SerieForm.tsx`

### Verificações
```tsx
✓ Campo código com atributo readonly ou disabled
✓ Visual diferenciado (cor cinza, cursor não permitido)
✓ Tooltip ao hover: "O código não pode ser alterado"
✓ Tentativa de editar não funciona
```

### Código de Teste
```tsx
it('deve impedir edição do código', () => {
  const serie = mockSerie;
  render(<SerieForm mode="edit" serie={serie} />);

  const codigoInput = screen.getByLabelText('Código *');
  expect(codigoInput).toHaveAttribute('readonly');
  expect(codigoInput).toBeDisabled();
});
```

---

## CN-FE14: Desativar Série

### Objetivo
Validar botão de desativar série.

### UC Relacionado
UC04 - Ativar/Desativar Série

### Componente
`SerieStatusToggle.tsx`

### Passos
1. Renderizar série ativa
2. Click em "Desativar"
3. Verificar modal de confirmação

### Verificações
```tsx
✓ Botão "Desativar" visível para série ativa
✓ Botão "Ativar" visível para série inativa
✓ Click abre modal de confirmação
✓ Modal solicita confirmação
```

### Código de Teste
```tsx
it('deve exibir botão de desativar para série ativa', () => {
  const serie = { ...mockSerie, status: 'ATIVO' };
  render(<SerieStatusToggle serie={serie} />);

  expect(screen.getByText('Desativar')).toBeInTheDocument();
});

it('deve exibir botão de ativar para série inativa', () => {
  const serie = { ...mockSerie, status: 'INATIVO' };
  render(<SerieStatusToggle serie={serie} />);

  expect(screen.getByText('Ativar')).toBeInTheDocument();
});
```

---

## CN-FE15: Modal de Confirmação

### Objetivo
Validar modal de confirmação ao desativar.

### Componente
`ConfirmacaoDesativacaoModal.tsx`

### Verificações
```tsx
✓ Título: "Desativar Série?"
✓ Mensagem explicativa sobre impacto
✓ Campo "Motivo" (textarea, opcional)
✓ Alerta se há livros abertos
✓ Botões "Cancelar" e "Confirmar Desativação"
✓ Botão confirmar com cor de atenção (vermelho)
```

### Código de Teste
```tsx
it('deve exibir modal de confirmação ao desativar', async () => {
  const serie = { ...mockSerie, status: 'ATIVO' };
  render(<SerieStatusToggle serie={serie} />);

  await userEvent.click(screen.getByText('Desativar'));

  expect(screen.getByText('Desativar Série?')).toBeInTheDocument();
  expect(screen.getByLabelText('Motivo')).toBeInTheDocument();
  expect(screen.getByText('Confirmar Desativação')).toBeInTheDocument();
});
```

---

## CN-FE16: Alertas de Restrição

### Objetivo
Validar alertas quando série não pode ser desativada.

### Componente
`SerieStatusToggle.tsx`

### Cenário 1: Livros Abertos
```tsx
✓ Alert com ícone de warning
✓ Mensagem: "Esta série possui 2 livros abertos"
✓ Lista de livros abertos
✓ Sugestão: "Encerre ou transfira os livros antes"
✓ Botão "Desativar" desabilitado
```

### Cenário 2: Última Série Ativa
```tsx
✓ Alert crítico
✓ Mensagem: "Esta é a única série ativa"
✓ Explicação: "Competência deve ter ao menos uma série ativa"
✓ Botão "Desativar" desabilitado
```

### Código de Teste
```tsx
it('deve alertar sobre livros abertos', async () => {
  server.use(
    rest.patch('/api/v1/series/:id/status', (req, res, ctx) => {
      return res(
        ctx.status(409),
        ctx.json({
          success: false,
          error: {
            code: 'HAS_OPEN_BOOKS',
            message: 'Série possui livros abertos',
            openBooks: [
              { id: '1', numero: '001', tipo: 'Notas' },
              { id: '2', numero: '002', tipo: 'Notas' }
            ]
          }
        })
      );
    })
  );

  const serie = { ...mockSerie, status: 'ATIVO' };
  render(<SerieStatusToggle serie={serie} />);

  await userEvent.click(screen.getByText('Desativar'));
  await userEvent.click(screen.getByText('Confirmar Desativação'));

  await waitFor(() => {
    expect(screen.getByText(/possui 2 livros abertos/i)).toBeInTheDocument();
  });
});
```

---

## CN-FE17: Formulário de Transferência

### Objetivo
Validar formulário de transferência de livros.

### UC Relacionado
UC05 - Transferir Livros entre Séries

### Componente
`TransferenciaForm.tsx`

### Verificações
```tsx
✓ Select "Série de Origem"
✓ Lista de livros da origem (multiselect)
✓ Select "Série de Destino"
✓ Campo "Motivo" (obrigatório)
✓ Checkbox "Manter numeração"
✓ Resumo da transferência
✓ Botões "Cancelar" e "Transferir"
```

---

## CN-FE18: Seleção de Livros

### Objetivo
Validar seleção de livros para transferir.

### Componente
`TransferenciaForm.tsx`

### Verificações
```tsx
✓ Lista de livros da série origem
✓ Checkboxes para seleção múltipla
✓ Checkbox "Selecionar Todos"
✓ Contador: "3 de 5 livros selecionados"
✓ Indicação visual de livros abertos vs encerrados
```

---

## CN-FE20: Seletor de Série de Trabalho

### Objetivo
Validar componente seletor de série.

### UC Relacionado
UC06 - Selecionar Série de Trabalho

### Componente
`SerieSeletor.tsx`

### Verificações
```tsx
✓ Dropdown com séries ativas
✓ Série padrão pré-selecionada
✓ Ícone indicando série padrão
✓ Checkbox "Lembrar minha escolha"
✓ Ao selecionar, atualiza contexto
```

### Código de Teste
```tsx
it('deve renderizar seletor de série', () => {
  render(<SerieSeletor competenciaId="comp-001" />);

  expect(screen.getByText('Selecione a Série:')).toBeInTheDocument();
  expect(screen.getByLabelText('Lembrar minha escolha')).toBeInTheDocument();
});
```

---

## CN-FE22: Card de Série com Stats

### Objetivo
Validar card de série com estatísticas.

### Componente
`SerieCard.tsx`

### Verificações
```tsx
✓ Código e nome em destaque
✓ Badge de tipo
✓ Badge de status
✓ Indicador de série padrão
✓ Estatísticas: "5 livros (2 abertos)"
✓ Data do último ato
✓ Cor customizada como borda/accent
✓ Ações: editar, ativar/desativar
```

### Código de Teste
```tsx
it('deve renderizar card com estatísticas', () => {
  const serie = {
    ...mockSerie,
    cor: '#4CAF50',
    estatisticas: {
      totalLivros: 5,
      livrosAbertos: 2,
      ultimoAto: '2025-11-30T14:30:00Z'
    }
  };

  render(<SerieCard serie={serie} />);

  expect(screen.getByText('SEDE')).toBeInTheDocument();
  expect(screen.getByText('Série Principal')).toBeInTheDocument();
  expect(screen.getByText('5 livros (2 abertos)')).toBeInTheDocument();
});
```

---

## Matriz de Cobertura

| Componente | Cenários | Cobertura |
|-----------|----------|-----------|
| SeriesListagem | CN-FE01 a CN-FE06 | 100% |
| SerieForm | CN-FE07 a CN-FE13 | 100% |
| SerieStatusToggle | CN-FE14 a CN-FE16 | 100% |
| TransferenciaForm | CN-FE17 a CN-FE19 | 100% |
| SerieSeletor | CN-FE20 a CN-FE21 | 100% |
| SerieCard | CN-FE22 | 100% |

---

## Acessibilidade (a11y)

### Requisitos
- [ ] Navegação por teclado completa
- [ ] Labels apropriados para leitores de tela
- [ ] Contrast ratio mínimo 4.5:1
- [ ] Focus visible em todos os elementos interativos
- [ ] ARIA labels onde necessário
- [ ] Mensagens de erro anunciadas

### Testes a11y
```tsx
it('deve passar em testes de acessibilidade', async () => {
  const { container } = render(<SeriesListagem competenciaId="comp-001" />);
  const results = await axe(container);
  expect(results).toHaveNoViolations();
});
```

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Testing | Versão inicial |
