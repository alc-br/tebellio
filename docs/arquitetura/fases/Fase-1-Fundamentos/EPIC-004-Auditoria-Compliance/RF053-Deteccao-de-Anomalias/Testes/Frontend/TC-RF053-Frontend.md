# Casos de Teste Frontend - RF053

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF053 - Deteccao de Anomalias
**CN Relacionado:** CN-RF053-Frontend
**MT Relacionado:** MT-RF053-Frontend
**Tipo:** Frontend (Componentes/UI)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Componentes de Configuracao | 5 | TC-FE-01 a TC-FE-05 |
| Dashboard e Visualizacao | 6 | TC-FE-06 a TC-FE-11 |
| Listagem e Investigacao | 5 | TC-FE-12 a TC-FE-16 |
| Notificacoes e Alertas | 3 | TC-FE-17 a TC-FE-19 |
| Estados de Erro | 4 | TC-FE-20 a TC-FE-23 |
| **TOTAL** | **23** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 23 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Testes de Componentes de Configuracao (UC01)

### TC-FE-01 - Renderizar listagem de regras

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-01 |
| **Cenario** | CN-FE-01 |
| **Massa** | MT-MOCK-REGRAS |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- MSW configurado com mock de regras
- Usuario admin logado (contexto mockado)

#### Passos de Execucao

```javascript
import { render, screen } from '@testing-library/react';
import { RegrasList } from '@/components/anomalias/RegrasList';
import { mockRegras } from './mocks/MT-RF053-Frontend';

test('TC-FE-01: Deve renderizar listagem de regras', () => {
  // 1. Setup MSW
  setupMSW(mockRegras);

  // 2. Render component
  render(<RegrasList />);

  // 3. Verificar elementos
  expect(screen.getByRole('table')).toBeInTheDocument();
  expect(screen.getAllByRole('row')).toHaveLength(9); // 8 regras + header
  expect(screen.getByText('BRUTE_FORCE')).toBeInTheDocument();
  expect(screen.getByRole('button', { name: /nova regra/i })).toBeInTheDocument();
});
```

#### Criterios de Aprovacao
- [ ] Tabela renderizada
- [ ] 8 regras exibidas
- [ ] Botao "Nova Regra" visivel
- [ ] Badges de status coloridos

---

### TC-FE-02 - Abrir modal de criacao de regra

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-02 |
| **Cenario** | CN-FE-02 |
| **Massa** | N/A |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```javascript
test('TC-FE-02: Deve abrir modal ao clicar em Nova Regra', async () => {
  const user = userEvent.setup();
  render(<RegrasList />);

  // 1. Click no botao
  await user.click(screen.getByRole('button', { name: /nova regra/i }));

  // 2. Verificar modal aberto
  expect(screen.getByRole('dialog')).toBeInTheDocument();
  expect(screen.getByLabelText(/tipo de regra/i)).toBeInTheDocument();
  expect(screen.getByRole('button', { name: /salvar/i })).toBeInTheDocument();
  expect(screen.getByRole('button', { name: /cancelar/i })).toBeInTheDocument();
});
```

---

### TC-FE-03 - Campos dinamicos por tipo de regra

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-03 |
| **Cenario** | CN-FE-03 |
| **Massa** | N/A |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```javascript
test('TC-FE-03: Deve exibir campos dinamicos ao selecionar tipo', async () => {
  const user = userEvent.setup();
  render(<RegraForm />);

  // 1. Selecionar tipo BRUTE_FORCE
  await user.selectOptions(screen.getByLabelText(/tipo/i), 'BRUTE_FORCE');

  // 2. Verificar campos especificos
  expect(screen.getByLabelText(/tentativas max/i)).toBeInTheDocument();
  expect(screen.getByLabelText(/janela de tempo/i)).toBeInTheDocument();
  expect(screen.getByLabelText(/duracao bloqueio/i)).toBeInTheDocument();

  // 3. Mudar para outro tipo
  await user.selectOptions(screen.getByLabelText(/tipo/i), 'OFF_HOURS_ACCESS');

  // 4. Verificar novos campos
  expect(screen.getByLabelText(/horario inicio/i)).toBeInTheDocument();
  expect(screen.getByLabelText(/horario fim/i)).toBeInTheDocument();
});
```

---

### TC-FE-04 - Validar threshold invalido

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-04 |
| **Cenario** | CN-FE-13 |
| **Massa** | N/A |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```javascript
test('TC-FE-04: Deve validar threshold negativo', async () => {
  const user = userEvent.setup();
  render(<RegraForm />);

  // 1. Preencher threshold invalido
  await user.type(screen.getByLabelText(/tentativas max/i), '-5');

  // 2. Tentar salvar
  await user.click(screen.getByRole('button', { name: /salvar/i }));

  // 3. Verificar validacao
  expect(screen.getByText(/threshold deve ser maior que zero/i)).toBeInTheDocument();
  expect(screen.getByLabelText(/tentativas max/i)).toHaveClass('border-red-500');
  expect(screen.getByRole('button', { name: /salvar/i })).toBeDisabled();
});
```

---

### TC-FE-05 - Toggle ativar/desativar regra

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-05 |
| **Cenario** | CN-FE-05 |
| **Massa** | MT-MOCK-REGRAS |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```javascript
test('TC-FE-05: Deve ativar/desativar regra via toggle', async () => {
  const user = userEvent.setup();
  setupMSW(mockRegras);
  render(<RegrasList />);

  // 1. Encontrar toggle da primeira regra
  const toggle = screen.getAllByRole('switch')[0];
  expect(toggle).toBeChecked();

  // 2. Click no toggle
  await user.click(toggle);

  // 3. Verificar requisicao
  await waitFor(() => {
    expect(mockPatch).toHaveBeenCalledWith('/api/anomalias/regras/uuid-regra-1/status', {
      ativo: false
    });
  });

  // 4. Verificar UI atualizada
  expect(toggle).not.toBeChecked();
  expect(screen.getByText(/regra desativada com sucesso/i)).toBeInTheDocument();
});
```

---

## Testes de Dashboard e Visualizacao (UC05)

### TC-FE-06 - Renderizar dashboard com metricas

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-06 |
| **Cenario** | CN-FE-06 |
| **Massa** | MT-MOCK-DASHBOARD |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```javascript
test('TC-FE-06: Deve renderizar dashboard com indicadores', async () => {
  setupMSW(mockDashboard);
  render(<DashboardSeguranca />);

  // Aguardar carregamento
  await waitFor(() => {
    expect(screen.getByText('27')).toBeInTheDocument(); // Anomalias Abertas
    expect(screen.getByText('2')).toBeInTheDocument(); // Criticas
    expect(screen.getByText('3')).toBeInTheDocument(); // Bloqueados
    expect(screen.getByText('15%')).toBeInTheDocument(); // Falsos Positivos
    expect(screen.getByText('45 min')).toBeInTheDocument(); // Tempo Medio
  });
});
```

---

### TC-FE-07 - Grafico de anomalias por severidade

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-07 |
| **Cenario** | CN-FE-07 |
| **Massa** | MT-MOCK-DASHBOARD |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```javascript
test('TC-FE-07: Deve renderizar grafico de pizza', async () => {
  setupMSW(mockDashboard);
  render(<GraficoPorSeveridade />);

  await waitFor(() => {
    // Verificar legenda
    expect(screen.getByText(/critica: 2/i)).toBeInTheDocument();
    expect(screen.getByText(/alta: 5/i)).toBeInTheDocument();
    expect(screen.getByText(/media: 12/i)).toBeInTheDocument();
    expect(screen.getByText(/baixa: 8/i)).toBeInTheDocument();

    // Verificar renderizacao do grafico (canvas ou SVG)
    expect(screen.getByRole('img', { name: /grafico/i })).toBeInTheDocument();
  });
});
```

---

### TC-FE-08 - Dashboard vazio (primeiro acesso)

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-08 |
| **Cenario** | CN-FE-23 |
| **Massa** | MT-MOCK-DASHBOARD-VAZIO |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```javascript
test('TC-FE-08: Deve exibir estado vazio corretamente', async () => {
  setupMSW({ anomalias_abertas: 0, criticas: 0, ... });
  render(<DashboardSeguranca />);

  await waitFor(() => {
    expect(screen.getByText(/nenhuma anomalia detectada/i)).toBeInTheDocument();
    expect(screen.getByRole('link', { name: /configurar regras/i })).toBeInTheDocument();
  });
});
```

---

## Testes de Listagem e Investigacao (UC04)

### TC-FE-12 - Renderizar tabela de anomalias

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-12 |
| **Cenario** | CN-FE-11 |
| **Massa** | MT-MOCK-ANOMALIAS |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```javascript
test('TC-FE-12: Deve renderizar tabela de anomalias', async () => {
  setupMSW(mockAnomalias);
  render(<AnomaliasTable />);

  await waitFor(() => {
    expect(screen.getAllByRole('row')).toHaveLength(21); // 20 + header
    expect(screen.getByText('BRUTE_FORCE')).toBeInTheDocument();

    // Verificar badges de severidade
    const badges = screen.getAllByTestId('badge-severidade');
    expect(badges[0]).toHaveTextContent('CRITICA');
    expect(badges[0]).toHaveClass('bg-red-500');
  });
});
```

---

### TC-FE-13 - Abrir detalhes da anomalia

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-13 |
| **Cenario** | CN-FE-12 |
| **Massa** | MT-MOCK-ANOMALIA-DETALHE |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```javascript
test('TC-FE-13: Deve abrir painel de detalhes ao clicar', async () => {
  const user = userEvent.setup();
  setupMSW(mockAnomalias, mockDetalhes);
  render(<AnomaliasTable />);

  // 1. Click na primeira anomalia
  await user.click(screen.getAllByRole('row')[1]);

  // 2. Verificar painel aberto
  await waitFor(() => {
    expect(screen.getByText(/resumo da anomalia/i)).toBeInTheDocument();
    expect(screen.getByText(/timeline de eventos/i)).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /falso positivo/i })).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /confirmar/i })).toBeInTheDocument();
  });
});
```

---

### TC-FE-14 - Marcar como falso positivo com justificativa

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-14 |
| **Cenario** | CN-FE-17 |
| **Massa** | MT-MOCK-ANOMALIA-DETALHE |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```javascript
test('TC-FE-14: Deve validar justificativa obrigatoria', async () => {
  const user = userEvent.setup();
  render(<AnomaliaDetalhes anomaliaId="uuid-1" />);

  // 1. Click em Falso Positivo
  await user.click(screen.getByRole('button', { name: /falso positivo/i }));

  // 2. Tentar salvar sem justificativa
  await user.click(screen.getByRole('button', { name: /salvar/i }));

  // 3. Verificar validacao
  expect(screen.getByText(/justificativa obrigatoria/i)).toBeInTheDocument();
  expect(screen.getByRole('button', { name: /salvar/i })).toBeDisabled();

  // 4. Preencher justificativa
  await user.type(screen.getByLabelText(/justificativa/i), 'Usuario esqueceu a senha');

  // 5. Verificar botao habilitado
  expect(screen.getByRole('button', { name: /salvar/i })).toBeEnabled();
});
```

---

### TC-FE-15 - Confirmacao antes de bloquear

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-15 |
| **Cenario** | CN-FE-20 |
| **Massa** | MT-MOCK-ANOMALIA-DETALHE |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```javascript
test('TC-FE-15: Deve exigir confirmacao para bloquear', async () => {
  const user = userEvent.setup();
  render(<AnomaliaDetalhes anomaliaId="uuid-1" />);

  // 1. Click em Bloquear Usuario
  await user.click(screen.getByRole('button', { name: /bloquear usuario/i }));

  // 2. Verificar modal de confirmacao
  expect(screen.getByText(/tem certeza/i)).toBeInTheDocument();
  expect(screen.getByText(/sessoes invalidadas/i)).toBeInTheDocument();
  expect(screen.getByRole('button', { name: /cancelar/i })).toBeInTheDocument();

  const confirmarBtn = screen.getByRole('button', { name: /confirmar bloqueio/i });
  expect(confirmarBtn).toHaveClass('bg-red-600');

  // 3. Cancelar
  await user.click(screen.getByRole('button', { name: /cancelar/i }));
  expect(screen.queryByText(/tem certeza/i)).not.toBeInTheDocument();
});
```

---

## Testes de Notificacoes e Alertas (UC03)

### TC-FE-17 - Notificacao push de nova anomalia

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-17 |
| **Cenario** | CN-FE-18 |
| **Massa** | MT-MOCK-WEBSOCKET-EVENT |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```javascript
test('TC-FE-17: Deve exibir notificacao push de nova anomalia', async () => {
  const mockWebSocket = setupMockWebSocket();
  render(<DashboardSeguranca />);

  // 1. Simular evento WebSocket
  act(() => {
    mockWebSocket.emit('anomalia.criada', {
      id: 'uuid-nova',
      severidade: 'CRITICA',
      regra: 'BRUTE_FORCE'
    });
  });

  // 2. Verificar notificacao
  await waitFor(() => {
    expect(screen.getByRole('alert')).toBeInTheDocument();
    expect(screen.getByText(/nova anomalia critica detectada/i)).toBeInTheDocument();
    expect(screen.getByText(/BRUTE_FORCE/i)).toBeInTheDocument();
  });

  // 3. Verificar badge no menu
  const badge = screen.getByTestId('menu-badge-anomalias');
  expect(badge).toHaveTextContent('1');
});
```

---

## Testes de Estados de Erro

### TC-FE-20 - Erro ao carregar dashboard

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-20 |
| **Cenario** | CN-FE-14 |
| **Massa** | N/A |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```javascript
test('TC-FE-20: Deve exibir erro ao falhar carregamento', async () => {
  setupMSW(mockError500);
  render(<DashboardSeguranca />);

  await waitFor(() => {
    expect(screen.getByText(/erro ao carregar metricas/i)).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /tentar novamente/i })).toBeInTheDocument();
  });

  // Verificar que cards nao exibem dados
  expect(screen.queryByText('27')).not.toBeInTheDocument();
});
```

---

### TC-FE-21 - Listagem vazia de anomalias

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-21 |
| **Cenario** | CN-FE-15 |
| **Massa** | MT-MOCK-ANOMALIAS-VAZIO |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```javascript
test('TC-FE-21: Deve exibir estado vazio na listagem', async () => {
  setupMSW({ items: [], totalCount: 0 });
  render(<AnomaliasTable />);

  await waitFor(() => {
    expect(screen.getByText(/nenhuma anomalia detectada/i)).toBeInTheDocument();
    expect(screen.getByText(/ajustar filtros/i)).toBeInTheDocument();
  });
});
```

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | UC | Prioridade |
|---------------|---------|-------|----|------------|
| TC-FE-01 | CN-FE-01 | MT-MOCK-REGRAS | UC01 | Alta |
| TC-FE-06 | CN-FE-06 | MT-MOCK-DASHBOARD | UC05 | Critica |
| TC-FE-12 | CN-FE-11 | MT-MOCK-ANOMALIAS | UC04 | Critica |
| TC-FE-13 | CN-FE-12 | MT-MOCK-ANOMALIA-DETALHE | UC04 | Critica |
| TC-FE-17 | CN-FE-18 | MT-MOCK-WEBSOCKET-EVENT | UC03 | Alta |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
