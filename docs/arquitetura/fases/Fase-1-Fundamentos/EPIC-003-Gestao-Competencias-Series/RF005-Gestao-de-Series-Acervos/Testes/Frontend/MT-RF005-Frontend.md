# Massa de Teste Frontend - RF005

**Versão:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF005 - Gestão de Séries (Acervos)
**Tipo:** MSW Handlers e Mocks
**Status:** Planejamento

---

## Configuração do MSW (Mock Service Worker)

### Instalação

```bash
npm install -D msw
npx msw init public/ --save
```

### Setup do Server (`src/tests/mocks/server.ts`)

```typescript
import { setupServer } from 'msw/node';
import { handlers } from './handlers';

export const server = setupServer(...handlers);
```

### Browser Setup (`src/mocks/browser.ts`)

```typescript
import { setupWorker } from 'msw';
import { handlers } from './handlers';

export const worker = setupWorker(...handlers);
```

---

## Handlers de API

### Arquivo: `src/tests/mocks/handlers/seriesHandlers.ts`

```typescript
import { rest } from 'msw';
import { seriesMockData } from '../data/seriesData';

const BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:3000';

export const seriesHandlers = [
  // GET /api/v1/competencias/:id/series - Listar séries
  rest.get(`${BASE_URL}/api/v1/competencias/:id/series`, (req, res, ctx) => {
    const { id } = req.params;
    const status = req.url.searchParams.get('status');
    const query = req.url.searchParams.get('q');

    let series = seriesMockData.filter(
      (s) => s.competenciaId === id
    );

    // Filtro por status
    if (status) {
      series = series.filter((s) => s.status === status);
    }

    // Busca textual
    if (query) {
      const lowerQuery = query.toLowerCase();
      series = series.filter(
        (s) =>
          s.codigo.toLowerCase().includes(lowerQuery) ||
          s.nome.toLowerCase().includes(lowerQuery)
      );
    }

    const metadata = {
      total: series.length,
      ativas: series.filter((s) => s.status === 'ATIVO').length,
      inativas: series.filter((s) => s.status === 'INATIVO').length,
      seriePadrao: series.find((s) => s.isPadrao)?.id || null,
    };

    return res(
      ctx.delay(100),
      ctx.status(200),
      ctx.json({
        success: true,
        data: series,
        metadata,
      })
    );
  }),

  // GET /api/v1/series/:id - Obter série por ID
  rest.get(`${BASE_URL}/api/v1/series/:id`, (req, res, ctx) => {
    const { id } = req.params;
    const serie = seriesMockData.find((s) => s.id === id);

    if (!serie) {
      return res(
        ctx.delay(100),
        ctx.status(404),
        ctx.json({
          success: false,
          error: {
            code: 'NOT_FOUND',
            message: 'Série não encontrada',
            resourceId: id,
          },
        })
      );
    }

    return res(
      ctx.delay(100),
      ctx.status(200),
      ctx.json({
        success: true,
        data: serie,
      })
    );
  }),

  // POST /api/v1/competencias/:id/series - Criar série
  rest.post(`${BASE_URL}/api/v1/competencias/:id/series`, async (req, res, ctx) => {
    const { id: competenciaId } = req.params;
    const body = await req.json();

    // Validações
    if (!body.codigo) {
      return res(
        ctx.delay(100),
        ctx.status(400),
        ctx.json({
          success: false,
          error: {
            code: 'VALIDATION_ERROR',
            message: 'Dados inválidos',
            validationErrors: [
              {
                field: 'codigo',
                message: 'Campo obrigatório',
                constraint: 'required',
              },
            ],
          },
        })
      );
    }

    // Verificar código duplicado
    const existente = seriesMockData.find(
      (s) => s.competenciaId === competenciaId && s.codigo === body.codigo
    );

    if (existente) {
      return res(
        ctx.delay(100),
        ctx.status(409),
        ctx.json({
          success: false,
          error: {
            code: 'DUPLICATE_CODE',
            message: 'Código já utilizado nesta competência',
            field: 'codigo',
            existingSerieId: existente.id,
          },
        })
      );
    }

    // Criar nova série
    const novaSerie = {
      id: `serie-${Date.now()}`,
      competenciaId,
      codigo: body.codigo,
      nome: body.nome,
      descricao: body.descricao || null,
      tipo: body.tipo,
      status: 'ATIVO',
      isPadrao: body.isPadrao || false,
      cor: body.cor || '#4CAF50',
      responsavel: body.responsavel
        ? { id: body.responsavel, nome: 'Responsável Mock' }
        : null,
      metadata: body.metadata || null,
      observacoes: body.observacoes || null,
      estatisticas: {
        totalLivros: 0,
        livrosAbertos: 0,
        ultimoAto: null,
      },
      criadoEm: new Date().toISOString(),
      criadoPor: {
        id: 'user-001',
        nome: 'Usuário Mock',
      },
      atualizadoEm: new Date().toISOString(),
      atualizadoPor: null,
    };

    // Se marcar como padrão, desmarcar anterior
    if (body.isPadrao) {
      seriesMockData.forEach((s) => {
        if (s.competenciaId === competenciaId && s.isPadrao) {
          s.isPadrao = false;
        }
      });
    }

    seriesMockData.push(novaSerie);

    return res(
      ctx.delay(100),
      ctx.status(201),
      ctx.json({
        success: true,
        data: novaSerie,
        message: 'Série criada com sucesso',
      })
    );
  }),

  // PUT /api/v1/series/:id - Atualizar série
  rest.put(`${BASE_URL}/api/v1/series/:id`, async (req, res, ctx) => {
    const { id } = req.params;
    const body = await req.json();
    const serieIndex = seriesMockData.findIndex((s) => s.id === id);

    if (serieIndex === -1) {
      return res(
        ctx.delay(100),
        ctx.status(404),
        ctx.json({
          success: false,
          error: {
            code: 'NOT_FOUND',
            message: 'Série não encontrada',
            resourceId: id,
          },
        })
      );
    }

    // Verificar tentativa de alterar código
    if (body.codigo && body.codigo !== seriesMockData[serieIndex].codigo) {
      return res(
        ctx.delay(100),
        ctx.status(400),
        ctx.json({
          success: false,
          error: {
            code: 'IMMUTABLE_FIELD',
            message: "Campo 'codigo' não pode ser alterado",
            field: 'codigo',
          },
        })
      );
    }

    // Atualizar série
    const serieAtualizada = {
      ...seriesMockData[serieIndex],
      ...body,
      codigo: seriesMockData[serieIndex].codigo, // Código nunca muda
      atualizadoEm: new Date().toISOString(),
      atualizadoPor: {
        id: 'user-001',
        nome: 'Usuário Mock',
      },
    };

    // Se marcar como padrão, desmarcar anterior
    if (body.isPadrao) {
      seriesMockData.forEach((s) => {
        if (
          s.competenciaId === serieAtualizada.competenciaId &&
          s.id !== id &&
          s.isPadrao
        ) {
          s.isPadrao = false;
        }
      });
    }

    seriesMockData[serieIndex] = serieAtualizada;

    return res(
      ctx.delay(100),
      ctx.status(200),
      ctx.json({
        success: true,
        data: serieAtualizada,
        message: 'Série atualizada com sucesso',
      })
    );
  }),

  // PATCH /api/v1/series/:id/status - Alterar status
  rest.patch(`${BASE_URL}/api/v1/series/:id/status`, async (req, res, ctx) => {
    const { id } = req.params;
    const body = await req.json();
    const serie = seriesMockData.find((s) => s.id === id);

    if (!serie) {
      return res(
        ctx.delay(100),
        ctx.status(404),
        ctx.json({
          success: false,
          error: {
            code: 'NOT_FOUND',
            message: 'Série não encontrada',
            resourceId: id,
          },
        })
      );
    }

    // Validar desativação da última série ativa
    if (body.status === 'INATIVO') {
      const seriesAtivas = seriesMockData.filter(
        (s) =>
          s.competenciaId === serie.competenciaId &&
          s.status === 'ATIVO' &&
          s.id !== id
      );

      if (seriesAtivas.length === 0) {
        return res(
          ctx.delay(100),
          ctx.status(409),
          ctx.json({
            success: false,
            error: {
              code: 'LAST_ACTIVE_SERIE',
              message: 'Competência deve ter ao menos uma série ativa',
              details: 'Esta é a única série ativa da competência',
            },
          })
        );
      }

      // Simular livros abertos (mock)
      if (serie.estatisticas.livrosAbertos > 0) {
        return res(
          ctx.delay(100),
          ctx.status(409),
          ctx.json({
            success: false,
            error: {
              code: 'HAS_OPEN_BOOKS',
              message: 'Série possui livros abertos e não pode ser desativada',
              details: `A série possui ${serie.estatisticas.livrosAbertos} livro(s) com status ABERTO`,
              openBooks: [
                { id: 'livro-001', numero: '001', tipo: 'Notas' },
                { id: 'livro-002', numero: '002', tipo: 'Notas' },
              ],
              suggestedAction:
                'Encerre ou transfira os livros antes de desativar a série',
            },
          })
        );
      }
    }

    // Atualizar status
    serie.status = body.status;
    serie.atualizadoEm = new Date().toISOString();

    if (body.status === 'INATIVO') {
      serie.desativadoEm = new Date().toISOString();
      serie.desativadoPor = {
        id: 'user-001',
        nome: 'Usuário Mock',
      };
      serie.motivoDesativacao = body.motivo || null;
    } else {
      serie.reativadoEm = new Date().toISOString();
      serie.reativadoPor = {
        id: 'user-001',
        nome: 'Usuário Mock',
      };
    }

    return res(
      ctx.delay(100),
      ctx.status(200),
      ctx.json({
        success: true,
        data: serie,
        message: `Série ${body.status === 'ATIVO' ? 'ativada' : 'desativada'} com sucesso`,
      })
    );
  }),

  // DELETE /api/v1/series/:id - Excluir série (opcional)
  rest.delete(`${BASE_URL}/api/v1/series/:id`, (req, res, ctx) => {
    const { id } = req.params;
    const serieIndex = seriesMockData.findIndex((s) => s.id === id);

    if (serieIndex === -1) {
      return res(
        ctx.delay(100),
        ctx.status(404),
        ctx.json({
          success: false,
          error: {
            code: 'NOT_FOUND',
            message: 'Série não encontrada',
            resourceId: id,
          },
        })
      );
    }

    seriesMockData.splice(serieIndex, 1);

    return res(
      ctx.delay(100),
      ctx.status(200),
      ctx.json({
        success: true,
        message: 'Série excluída com sucesso',
      })
    );
  }),

  // POST /api/v1/series/transferencias - Transferir livros
  rest.post(`${BASE_URL}/api/v1/series/transferencias`, async (req, res, ctx) => {
    const body = await req.json();

    // Validar série destino inativa
    const serieDestino = seriesMockData.find(
      (s) => s.id === body.serieDestino
    );

    if (serieDestino && serieDestino.status === 'INATIVO') {
      return res(
        ctx.delay(100),
        ctx.status(409),
        ctx.json({
          success: false,
          error: {
            code: 'INACTIVE_DESTINATION',
            message: 'Série de destino está inativa',
            details: `Não é possível transferir livros para série inativa '${serieDestino.codigo}'`,
          },
        })
      );
    }

    // Simular transferência bem-sucedida
    const transferencia = {
      id: `transf-${Date.now()}`,
      serieOrigem: {
        id: body.serieOrigem,
        codigo: 'ORIGEM',
        nome: 'Série Origem',
      },
      serieDestino: {
        id: body.serieDestino,
        codigo: 'DESTINO',
        nome: 'Série Destino',
      },
      livrosTransferidos: body.livros.map((id: string, index: number) => ({
        id,
        numero: String(index + 1).padStart(3, '0'),
        tipo: 'Notas',
      })),
      totalTransferido: body.livros.length,
      motivo: body.motivo,
      realizadoEm: new Date().toISOString(),
      realizadoPor: {
        id: 'user-001',
        nome: 'Usuário Mock',
      },
    };

    return res(
      ctx.delay(200),
      ctx.status(200),
      ctx.json({
        success: true,
        data: transferencia,
        message: `${body.livros.length} livro(s) transferido(s) com sucesso`,
      })
    );
  }),

  // GET /api/v1/competencias/:id/series/padrao - Série padrão
  rest.get(`${BASE_URL}/api/v1/competencias/:id/series/padrao`, (req, res, ctx) => {
    const { id } = req.params;
    const seriePadrao = seriesMockData.find(
      (s) => s.competenciaId === id && s.isPadrao
    );

    if (!seriePadrao) {
      return res(
        ctx.delay(100),
        ctx.status(404),
        ctx.json({
          success: false,
          error: {
            code: 'NOT_FOUND',
            message: 'Nenhuma série padrão definida para esta competência',
          },
        })
      );
    }

    return res(
      ctx.delay(100),
      ctx.status(200),
      ctx.json({
        success: true,
        data: seriePadrao,
      })
    );
  }),
];
```

---

## Mock Data

### Arquivo: `src/tests/mocks/data/seriesData.ts`

```typescript
import { Serie } from '@/types/serie';

export let seriesMockData: Serie[] = [
  {
    id: 'serie-001',
    competenciaId: 'comp-001',
    codigo: 'SEDE',
    nome: 'Série Principal',
    descricao: 'Acervo principal do cartório de notas',
    tipo: 'SEDE',
    status: 'ATIVO',
    isPadrao: true,
    cor: '#4CAF50',
    responsavel: {
      id: 'user-001',
      nome: 'João Silva',
    },
    metadata: null,
    observacoes: null,
    estatisticas: {
      totalLivros: 5,
      livrosAbertos: 2,
      ultimoAto: '2025-11-30T14:30:00Z',
    },
    criadoEm: '2024-01-15T10:00:00Z',
    criadoPor: {
      id: 'user-001',
      nome: 'João Silva',
    },
    atualizadoEm: '2025-11-30T14:30:00Z',
    atualizadoPor: null,
    desativadoEm: null,
    desativadoPor: null,
    motivoDesativacao: null,
  },
  {
    id: 'serie-002',
    competenciaId: 'comp-001',
    codigo: 'DISTRITO',
    nome: 'Distrito de Vila Nova',
    descricao: 'Acervo do distrito anexado em 2010',
    tipo: 'DISTRITO',
    status: 'ATIVO',
    isPadrao: false,
    cor: '#2196F3',
    responsavel: {
      id: 'user-002',
      nome: 'Maria Santos',
    },
    metadata: {
      nomeDistrito: 'Vila Nova',
      dataAnexacao: '2010-05-20',
      portaria: 'Portaria CNJ 123/2010',
    },
    observacoes: null,
    estatisticas: {
      totalLivros: 2,
      livrosAbertos: 1,
      ultimoAto: '2025-11-25T09:15:00Z',
    },
    criadoEm: '2024-03-10T11:00:00Z',
    criadoPor: {
      id: 'user-001',
      nome: 'João Silva',
    },
    atualizadoEm: '2025-11-25T09:15:00Z',
    atualizadoPor: null,
    desativadoEm: null,
    desativadoPor: null,
    motivoDesativacao: null,
  },
  {
    id: 'serie-003',
    competenciaId: 'comp-001',
    codigo: 'ARQUIVO',
    nome: 'Arquivo Histórico',
    descricao: 'Livros arquivados e findos antes de 2000',
    tipo: 'ARQUIVO',
    status: 'INATIVO',
    isPadrao: false,
    cor: '#9E9E9E',
    responsavel: null,
    metadata: null,
    observacoes: null,
    estatisticas: {
      totalLivros: 10,
      livrosAbertos: 0,
      ultimoAto: '2020-12-31T23:59:00Z',
    },
    criadoEm: '2024-01-15T10:30:00Z',
    criadoPor: {
      id: 'user-001',
      nome: 'João Silva',
    },
    atualizadoEm: '2024-12-31T10:00:00Z',
    atualizadoPor: null,
    desativadoEm: '2024-12-31T10:00:00Z',
    desativadoPor: {
      id: 'user-001',
      nome: 'João Silva',
    },
    motivoDesativacao: 'Arquivamento permanente de acervo histórico',
  },
  {
    id: 'serie-004',
    competenciaId: 'comp-001',
    codigo: 'INC-2OFICIO',
    nome: 'Incorporação 2º Ofício',
    descricao: 'Acervo incorporado do 2º Ofício de Notas extinto',
    tipo: 'INCORPORADO',
    status: 'ATIVO',
    isPadrao: false,
    cor: '#FF9800',
    responsavel: {
      id: 'user-004',
      nome: 'Ana Costa',
    },
    metadata: {
      cartorioOrigem: '2º Ofício de Notas de São Paulo',
      cnsOrigem: '654321',
      dataIncorporacao: '2022-08-15',
      motivo: 'Extinção por aposentadoria do titular',
    },
    observacoes: null,
    estatisticas: {
      totalLivros: 3,
      livrosAbertos: 1,
      ultimoAto: '2025-10-15T16:00:00Z',
    },
    criadoEm: '2022-08-20T09:00:00Z',
    criadoPor: {
      id: 'user-001',
      nome: 'João Silva',
    },
    atualizadoEm: '2022-08-20T09:00:00Z',
    atualizadoPor: null,
    desativadoEm: null,
    desativadoPor: null,
    motivoDesativacao: null,
  },
  {
    id: 'serie-005',
    competenciaId: 'comp-001',
    codigo: 'ESPECIAL-VISTOS',
    nome: 'Livro Especial de Vistos',
    descricao: 'Livro especial para registro de vistos consulares',
    tipo: 'ESPECIAL',
    status: 'ATIVO',
    isPadrao: false,
    cor: '#9C27B0',
    responsavel: null,
    metadata: null,
    observacoes: 'Uso exclusivo para vistos consulares',
    estatisticas: {
      totalLivros: 1,
      livrosAbertos: 1,
      ultimoAto: '2025-11-28T10:00:00Z',
    },
    criadoEm: '2024-06-01T14:00:00Z',
    criadoPor: {
      id: 'user-001',
      nome: 'João Silva',
    },
    atualizadoEm: '2024-06-01T14:00:00Z',
    atualizadoPor: null,
    desativadoEm: null,
    desativadoPor: null,
    motivoDesativacao: null,
  },
];

// Helper para resetar dados
export const resetSeriesMockData = () => {
  seriesMockData = [
    // ... mesmos dados acima
  ];
};
```

---

## Fixtures Específicos

### Cenário: Competência Sem Séries

```typescript
// src/tests/mocks/scenarios/emptySeries.ts
import { rest } from 'msw';

export const emptySeriesScenario = [
  rest.get('/api/v1/competencias/:id/series', (req, res, ctx) => {
    return res(
      ctx.delay(100),
      ctx.status(200),
      ctx.json({
        success: true,
        data: [],
        metadata: {
          total: 0,
          ativas: 0,
          inativas: 0,
          seriePadrao: null,
        },
      })
    );
  }),
];

// Uso em teste
import { server } from '@/tests/mocks/server';
import { emptySeriesScenario } from '@/tests/mocks/scenarios/emptySeries';

test('deve exibir estado vazio', () => {
  server.use(...emptySeriesScenario);
  // ... resto do teste
});
```

### Cenário: Erro de Rede

```typescript
// src/tests/mocks/scenarios/networkError.ts
import { rest } from 'msw';

export const networkErrorScenario = [
  rest.get('/api/v1/competencias/:id/series', (req, res, ctx) => {
    return res(ctx.networkError('Failed to connect'));
  }),
];
```

### Cenário: Série com Livros Abertos

```typescript
// src/tests/mocks/scenarios/serieComLivrosAbertos.ts
export const serieComLivrosAbertosFixture: Serie = {
  id: 'serie-livros-abertos',
  competenciaId: 'comp-001',
  codigo: 'COM-LIVROS',
  nome: 'Série com Livros Abertos',
  tipo: 'SEDE',
  status: 'ATIVO',
  isPadrao: false,
  cor: '#4CAF50',
  estatisticas: {
    totalLivros: 5,
    livrosAbertos: 2,
    ultimoAto: '2025-11-30T10:00:00Z',
  },
  criadoEm: new Date().toISOString(),
  // ... demais campos
};

export const serieComLivrosAbertosScenario = [
  rest.patch('/api/v1/series/:id/status', (req, res, ctx) => {
    return res(
      ctx.delay(100),
      ctx.status(409),
      ctx.json({
        success: false,
        error: {
          code: 'HAS_OPEN_BOOKS',
          message: 'Série possui livros abertos',
          details: 'A série possui 2 livro(s) com status ABERTO',
          openBooks: [
            { id: 'livro-001', numero: '001', tipo: 'Notas' },
            { id: 'livro-002', numero: '002', tipo: 'Notas' },
          ],
        },
      })
    );
  }),
];
```

---

## Integração dos Handlers

### Arquivo: `src/tests/mocks/handlers/index.ts`

```typescript
import { seriesHandlers } from './seriesHandlers';
import { competenciasHandlers } from './competenciasHandlers';
import { authHandlers } from './authHandlers';

export const handlers = [
  ...authHandlers,
  ...competenciasHandlers,
  ...seriesHandlers,
];
```

---

## Uso em Desenvolvimento

### Arquivo: `src/main.tsx`

```typescript
import React from 'react';
import ReactDOM from 'react-dom/client';
import App from './App';

// Habilitar MSW em desenvolvimento
if (process.env.NODE_ENV === 'development') {
  const { worker } = await import('./mocks/browser');
  worker.start({
    onUnhandledRequest: 'bypass',
  });
}

ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);
```

---

## Helpers de Teste com MSW

### Override de Handler Específico

```typescript
import { server } from '@/tests/mocks/server';
import { rest } from 'msw';

test('deve lidar com erro 500', async () => {
  // Override temporário
  server.use(
    rest.get('/api/v1/competencias/:id/series', (req, res, ctx) => {
      return res(ctx.status(500));
    })
  );

  render(<SeriesListagem competenciaId="comp-001" />);

  await waitFor(() => {
    expect(screen.getByText(/erro ao carregar/i)).toBeInTheDocument();
  });
});
```

### Simular Latência

```typescript
server.use(
  rest.get('/api/v1/competencias/:id/series', (req, res, ctx) => {
    return res(
      ctx.delay(2000), // 2 segundos de delay
      ctx.json({ success: true, data: [] })
    );
  })
);
```

---

## Tipos TypeScript

### Arquivo: `src/types/serie.ts`

```typescript
export type SerieStatus = 'ATIVO' | 'INATIVO';

export type SerieTipo =
  | 'SEDE'
  | 'DISTRITO'
  | 'ARQUIVO'
  | 'INCORPORADO'
  | 'ESPECIAL';

export interface Serie {
  id: string;
  competenciaId: string;
  codigo: string;
  nome: string;
  descricao: string | null;
  tipo: SerieTipo;
  status: SerieStatus;
  isPadrao: boolean;
  cor: string;
  responsavel: {
    id: string;
    nome: string;
  } | null;
  metadata: Record<string, any> | null;
  observacoes: string | null;
  estatisticas: {
    totalLivros: number;
    livrosAbertos: number;
    ultimoAto: string | null;
  };
  criadoEm: string;
  criadoPor: {
    id: string;
    nome: string;
  };
  atualizadoEm: string;
  atualizadoPor: {
    id: string;
    nome: string;
  } | null;
  desativadoEm?: string | null;
  desativadoPor?: {
    id: string;
    nome: string;
  } | null;
  motivoDesativacao?: string | null;
  reativadoEm?: string | null;
  reativadoPor?: {
    id: string;
    nome: string;
  } | null;
}

export interface CreateSerieDTO {
  codigo: string;
  nome: string;
  descricao?: string;
  tipo: SerieTipo;
  isPadrao?: boolean;
  cor?: string;
  responsavel?: string;
  metadata?: Record<string, any>;
  observacoes?: string;
}

export interface UpdateSerieDTO {
  nome?: string;
  descricao?: string;
  isPadrao?: boolean;
  cor?: string;
  responsavel?: string;
  metadata?: Record<string, any>;
  observacoes?: string;
}
```

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Testing | Versão inicial com MSW handlers completos |
