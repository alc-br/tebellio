# Massa de Teste Frontend - RF053

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF053 - Deteccao de Anomalias
**TC Relacionado:** TC-RF053-Frontend
**Tipo:** Frontend (MSW Mocks)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Mocks de Regras | 1 conjunto | MT-MOCK-REGRAS |
| Mocks de Dashboard | 2 conjuntos | MT-MOCK-DASHBOARD, MT-MOCK-DASHBOARD-VAZIO |
| Mocks de Anomalias | 3 conjuntos | MT-MOCK-ANOMALIAS, MT-MOCK-ANOMALIA-DETALHE, MT-MOCK-ANOMALIAS-VAZIO |
| Mocks de WebSocket | 2 eventos | MT-MOCK-WS-ANOMALIA-CRIADA, MT-MOCK-WS-ANOMALIA-RESOLVIDA |
| Mocks de Erro | 2 conjuntos | MT-MOCK-ERROR-500, MT-MOCK-ERROR-TIMEOUT |

---

## MSW Handlers

### Configuracao Base

```javascript
// mocks/handlers.ts
import { rest } from 'msw';

const BASE_URL = 'http://localhost:3000/api';

export const handlers = [
  // Handlers para RF053
  ...regrasHandlers,
  ...anomaliasHandlers,
  ...dashboardHandlers,
];
```

---

## MT-MOCK-REGRAS - Listagem de Regras

### Handler MSW

```javascript
export const mockRegras = {
  items: [
    {
      id: '550e8400-e29b-41d4-a716-446655440100',
      tenant_id: '550e8400-e29b-41d4-a716-446655440000',
      nome: 'BRUTE_FORCE',
      tipo: 'BRUTE_FORCE',
      descricao: 'Detectar multiplas falhas de login',
      threshold: {
        tentativas: 5,
        janela_minutos: 5
      },
      acao_automatica: 'BLOQUEAR_USUARIO',
      parametros_acao: {
        duracao_minutos: 15
      },
      ativo: true,
      created_at: '2024-01-01T00:00:00Z'
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440101',
      nome: 'MASS_DOWNLOAD',
      tipo: 'MASS_DOWNLOAD',
      threshold: {
        downloads_max: 50,
        janela_minutos: 10
      },
      acao_automatica: 'ALERTA',
      ativo: true,
      created_at: '2024-01-01T00:00:00Z'
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440102',
      nome: 'OFF_HOURS_ACCESS',
      tipo: 'OFF_HOURS_ACCESS',
      threshold: {
        horario_inicio: '06:00',
        horario_fim: '22:00',
        dias: ['seg', 'ter', 'qua', 'qui', 'sex']
      },
      acao_automatica: 'ALERTA',
      ativo: true,
      created_at: '2024-01-01T00:00:00Z'
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440103',
      nome: 'UNUSUAL_IP',
      tipo: 'UNUSUAL_IP',
      acao_automatica: 'REQUERER_MFA',
      ativo: true
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440104',
      nome: 'MULTIPLE_SESSIONS',
      tipo: 'MULTIPLE_SESSIONS',
      threshold: {
        sessoes_max: 3
      },
      acao_automatica: 'ALERTA',
      ativo: true
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440105',
      nome: 'PRIVILEGE_ESCALATION',
      tipo: 'PRIVILEGE_ESCALATION',
      acao_automatica: 'BLOQUEAR_SESSAO',
      ativo: true
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440106',
      nome: 'DATA_EXFILTRATION',
      tipo: 'DATA_EXFILTRATION',
      threshold: {
        registros_max: 100
      },
      acao_automatica: 'ALERTA_USUARIO',
      ativo: true
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440107',
      nome: 'CROSS_TENANT',
      tipo: 'CROSS_TENANT',
      acao_automatica: 'BLOQUEAR_SESSAO',
      ativo: true
    }
  ],
  totalCount: 8
};

export const regrasHandlers = [
  rest.get(`${BASE_URL}/anomalias/regras`, (req, res, ctx) => {
    return res(ctx.status(200), ctx.json(mockRegras));
  }),

  rest.post(`${BASE_URL}/anomalias/regras`, (req, res, ctx) => {
    const newRegra = {
      id: 'uuid-nova-regra',
      ...req.body,
      created_at: new Date().toISOString()
    };
    return res(ctx.status(201), ctx.json(newRegra));
  }),

  rest.patch(`${BASE_URL}/anomalias/regras/:id/status`, (req, res, ctx) => {
    return res(ctx.status(200), ctx.json({ success: true }));
  })
];
```

---

## MT-MOCK-DASHBOARD - Metricas do Dashboard

### Handler MSW

```javascript
export const mockDashboard = {
  indicadores: {
    anomalias_abertas: 27,
    criticas_pendentes: 2,
    usuarios_bloqueados: 3,
    taxa_falsos_positivos: 15,
    tempo_medio_resolucao_minutos: 45
  },
  por_severidade: {
    CRITICA: 2,
    ALTA: 5,
    MEDIA: 12,
    BAIXA: 8
  },
  top_regras_violadas: [
    { regra: 'BRUTE_FORCE', ocorrencias: 15 },
    { regra: 'OFF_HOURS', ocorrencias: 8 },
    { regra: 'MASS_DOWNLOAD', ocorrencias: 3 }
  ],
  tendencia_7_dias: [
    { data: '2025-11-24', quantidade: 3 },
    { data: '2025-11-25', quantidade: 5 },
    { data: '2025-11-26', quantidade: 2 },
    { data: '2025-11-27', quantidade: 7 },
    { data: '2025-11-28', quantidade: 4 },
    { data: '2025-11-29', quantidade: 6 },
    { data: '2025-11-30', quantidade: 8 }
  ],
  mapa_ameacas: [
    { pais: 'Brasil', lat: -15.77, lng: -47.92, severidade: 'MEDIA', quantidade: 12 },
    { pais: 'Russia', lat: 55.75, lng: 37.61, severidade: 'ALTA', quantidade: 3 },
    { pais: 'China', lat: 39.90, lng: 116.40, severidade: 'CRITICA', quantidade: 1 }
  ]
};

export const dashboardHandlers = [
  rest.get(`${BASE_URL}/anomalias/dashboard`, (req, res, ctx) => {
    return res(ctx.status(200), ctx.json(mockDashboard));
  })
];
```

---

## MT-MOCK-DASHBOARD-VAZIO - Dashboard Sem Dados

```javascript
export const mockDashboardVazio = {
  indicadores: {
    anomalias_abertas: 0,
    criticas_pendentes: 0,
    usuarios_bloqueados: 0,
    taxa_falsos_positivos: 0,
    tempo_medio_resolucao_minutos: 0
  },
  por_severidade: {
    CRITICA: 0,
    ALTA: 0,
    MEDIA: 0,
    BAIXA: 0
  },
  top_regras_violadas: [],
  tendencia_7_dias: [],
  mapa_ameacas: []
};
```

---

## MT-MOCK-ANOMALIAS - Listagem de Anomalias

### Handler MSW

```javascript
export const mockAnomalias = {
  items: [
    {
      id: '550e8400-e29b-41d4-a716-446655440200',
      tenant_id: '550e8400-e29b-41d4-a716-446655440000',
      regra: 'BRUTE_FORCE',
      severidade: 'CRITICA',
      status: 'ABERTA',
      usuario: {
        id: 'uuid-user',
        nome: 'Usuario Teste',
        email: 'user@example.com'
      },
      detalhes: {
        tentativas: 7,
        ip_origem: '192.168.1.100'
      },
      created_at: '2025-12-01T10:05:00Z'
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440201',
      regra: 'MASS_DOWNLOAD',
      severidade: 'ALTA',
      status: 'EM_ANALISE',
      usuario: {
        nome: 'Operador Silva',
        email: 'operador@example.com'
      },
      detalhes: {
        downloads: 65,
        periodo_minutos: 8
      },
      created_at: '2025-12-01T09:30:00Z'
    },
    {
      id: '550e8400-e29b-41d4-a716-446655440202',
      regra: 'OFF_HOURS_ACCESS',
      severidade: 'MEDIA',
      status: 'ABERTA',
      usuario: {
        nome: 'Admin Noturno',
        email: 'admin@example.com'
      },
      detalhes: {
        horario_acesso: '23:30'
      },
      created_at: '2025-11-30T23:30:00Z'
    }
    // ... mais 17 anomalias
  ],
  totalCount: 20,
  page: 1,
  pageSize: 20
};

export const anomaliasHandlers = [
  rest.get(`${BASE_URL}/anomalias`, (req, res, ctx) => {
    const page = req.url.searchParams.get('page') || '1';
    const severidade = req.url.searchParams.get('severidade');

    let filtered = mockAnomalias.items;
    if (severidade) {
      filtered = filtered.filter(a => a.severidade === severidade);
    }

    return res(ctx.status(200), ctx.json({
      ...mockAnomalias,
      items: filtered
    }));
  })
];
```

---

## MT-MOCK-ANOMALIA-DETALHE - Detalhes de Uma Anomalia

```javascript
export const mockAnomaliaDetalhe = {
  id: '550e8400-e29b-41d4-a716-446655440200',
  tenant_id: '550e8400-e29b-41d4-a716-446655440000',
  regra: 'BRUTE_FORCE',
  severidade: 'CRITICA',
  status: 'ABERTA',
  usuario: {
    id: 'uuid-user',
    nome: 'Usuario Teste',
    email: 'user@example.com',
    perfis: ['Operador'],
    historico_anomalias: 2
  },
  detalhes: {
    tentativas: 7,
    ip_origem: '192.168.1.100',
    geolocalizacao: 'Sao Paulo, BR',
    user_agent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'
  },
  timeline: [
    {
      timestamp: '2025-12-01T10:00:00Z',
      evento: 'Login falhou',
      detalhes: 'Senha incorreta'
    },
    {
      timestamp: '2025-12-01T10:00:30Z',
      evento: 'Login falhou',
      detalhes: 'Senha incorreta'
    },
    {
      timestamp: '2025-12-01T10:01:00Z',
      evento: 'Login falhou',
      detalhes: 'Senha incorreta'
    },
    {
      timestamp: '2025-12-01T10:01:30Z',
      evento: 'Login falhou',
      detalhes: 'Senha incorreta'
    },
    {
      timestamp: '2025-12-01T10:02:00Z',
      evento: 'Login falhou',
      detalhes: 'Senha incorreta'
    },
    {
      timestamp: '2025-12-01T10:05:00Z',
      evento: 'Anomalia detectada',
      detalhes: 'Threshold excedido: 5 tentativas em 5 minutos'
    },
    {
      timestamp: '2025-12-01T10:05:01Z',
      evento: 'Usuario bloqueado',
      detalhes: 'Bloqueio automatico por 15 minutos'
    }
  ],
  acao_tomada: 'USUARIO_BLOQUEADO',
  anomalias_relacionadas: [
    {
      id: 'uuid-relacionada-1',
      regra: 'UNUSUAL_IP',
      created_at: '2025-11-28T14:20:00Z'
    }
  ],
  created_at: '2025-12-01T10:05:00Z'
};

export const detalhesHandlers = [
  rest.get(`${BASE_URL}/anomalias/:id`, (req, res, ctx) => {
    return res(ctx.status(200), ctx.json(mockAnomaliaDetalhe));
  }),

  rest.patch(`${BASE_URL}/anomalias/:id/resolucao`, (req, res, ctx) => {
    return res(ctx.status(200), ctx.json({
      ...mockAnomaliaDetalhe,
      status: 'RESOLVIDA',
      resolucao: {
        tipo: req.body.decisao,
        justificativa: req.body.justificativa,
        resolvido_em: new Date().toISOString()
      }
    }));
  })
];
```

---

## MT-MOCK-ANOMALIAS-VAZIO - Listagem Vazia

```javascript
export const mockAnomaliasVazio = {
  items: [],
  totalCount: 0,
  page: 1,
  pageSize: 20
};
```

---

## MT-MOCK-WS-ANOMALIA-CRIADA - Evento WebSocket

```javascript
export const mockWebSocketEventAnomaliaCriada = {
  event: 'anomalia.criada',
  timestamp: '2025-12-01T10:05:00Z',
  data: {
    id: 'uuid-nova-anomalia',
    severidade: 'CRITICA',
    regra: 'BRUTE_FORCE',
    usuario: {
      nome: 'Usuario Teste',
      email: 'user@example.com'
    }
  }
};

// Mock WebSocket para testes
export class MockWebSocket {
  listeners = {};

  addEventListener(event, callback) {
    if (!this.listeners[event]) {
      this.listeners[event] = [];
    }
    this.listeners[event].push(callback);
  }

  emit(event, data) {
    if (this.listeners[event]) {
      this.listeners[event].forEach(cb => cb({ data: JSON.stringify(data) }));
    }
  }
}
```

---

## MT-MOCK-ERROR-500 - Erro de Servidor

```javascript
export const errorHandlers = [
  rest.get(`${BASE_URL}/anomalias/dashboard`, (req, res, ctx) => {
    return res(
      ctx.status(500),
      ctx.json({
        error: 'internal_server_error',
        message: 'Erro ao processar metricas'
      })
    );
  })
];
```

---

## MT-MOCK-ERROR-TIMEOUT - Timeout

```javascript
export const timeoutHandlers = [
  rest.patch(`${BASE_URL}/anomalias/:id/resolucao`, (req, res, ctx) => {
    return res(
      ctx.delay(6000), // 6 segundos de delay
      ctx.status(504),
      ctx.json({
        error: 'gateway_timeout',
        message: 'Operacao demorou muito'
      })
    );
  })
];
```

---

## Setup para Testes

```javascript
// setupTests.ts
import { setupServer } from 'msw/node';
import { handlers } from './mocks/handlers';

export const server = setupServer(...handlers);

beforeAll(() => server.listen());
afterEach(() => server.resetHandlers());
afterAll(() => server.close());

// Funcao helper para trocar handlers
export const setupMSW = (customHandlers) => {
  server.use(...customHandlers);
};
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-MOCK-REGRAS | TC-FE-01, TC-FE-05 | Listagem e manipulacao de regras |
| MT-MOCK-DASHBOARD | TC-FE-06, TC-FE-07 | Dashboard com dados |
| MT-MOCK-DASHBOARD-VAZIO | TC-FE-08 | Dashboard sem anomalias |
| MT-MOCK-ANOMALIAS | TC-FE-12 | Listagem de anomalias |
| MT-MOCK-ANOMALIA-DETALHE | TC-FE-13, TC-FE-14 | Detalhes e investigacao |
| MT-MOCK-WS-ANOMALIA-CRIADA | TC-FE-17 | Notificacoes em tempo real |
| MT-MOCK-ERROR-500 | TC-FE-20 | Tratamento de erros |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
