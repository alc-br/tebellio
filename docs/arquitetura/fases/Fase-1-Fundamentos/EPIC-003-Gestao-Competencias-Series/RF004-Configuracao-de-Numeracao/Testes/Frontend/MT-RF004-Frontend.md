# Massa de Teste Frontend - RF004

**Versão:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF004 - Configuração de Numeração
**Tipo:** MSW Mocks & Test Data

---

## Índice

1. [Setup MSW](#setup-msw)
2. [Mocks de API - Configuração](#mocks-de-api---configuração)
3. [Mocks de API - Geração](#mocks-de-api---geração)
4. [Mocks de API - Histórico](#mocks-de-api---histórico)
5. [Mocks de API - Reserva](#mocks-de-api---reserva)
6. [Mocks de API - Correção](#mocks-de-api---correção)
7. [Fixtures de Dados](#fixtures-de-dados)
8. [Mocks de Erro](#mocks-de-erro)

---

## Setup MSW

### Arquivo: `src/test/mocks/server.ts`

```typescript
import { setupServer } from 'msw/node';
import { handlers } from './handlers';

export const server = setupServer(...handlers);
```

### Arquivo: `src/test/mocks/browser.ts`

```typescript
import { setupWorker } from 'msw/browser';
import { handlers } from './handlers';

export const worker = setupWorker(...handlers);
```

---

## Mocks de API - Configuração

### Arquivo: `src/test/mocks/handlers/configuracao-numeracao.handlers.ts`

```typescript
import { http, HttpResponse } from 'msw';
import { configuracoesFixture } from '../fixtures/configuracoes';

const baseUrl = '/api/v1';

export const configuracaoNumeracaoHandlers = [
  // GET - Buscar configuração de competência
  http.get(
    `${baseUrl}/competencias/:competenciaId/numeracao/configuracao`,
    ({ params }) => {
      const { competenciaId } = params;

      const config = configuracoesFixture.find(
        (c) => c.competenciaId === competenciaId,
      );

      if (!config) {
        return HttpResponse.json(
          { message: 'Configuração não encontrada' },
          { status: 404 },
        );
      }

      return HttpResponse.json(config);
    },
  ),

  // POST - Criar configuração
  http.post(
    `${baseUrl}/competencias/:competenciaId/numeracao/configuracao`,
    async ({ request, params }) => {
      const { competenciaId } = params;
      const body = await request.json();

      // Validações
      if (!body.tipo) {
        return HttpResponse.json(
          { message: ['Tipo de numeração é obrigatório'] },
          { status: 400 },
        );
      }

      if (!body.digitos || body.digitos < 1 || body.digitos > 10) {
        return HttpResponse.json(
          { message: ['Número de dígitos deve estar entre 1 e 10'] },
          { status: 400 },
        );
      }

      if (!body.proximoNumero || body.proximoNumero < 1) {
        return HttpResponse.json(
          { message: ['Próximo número deve ser maior que zero'] },
          { status: 400 },
        );
      }

      // Simular criação bem-sucedida
      const newConfig = {
        id: `config-${Date.now()}`,
        tenantId: 'tenant-uuid',
        competenciaId,
        ...body,
        previewFormato: gerarPreview(body),
        criadoEm: new Date().toISOString(),
        criadoPor: 'admin@cartorio.com',
      };

      return HttpResponse.json(newConfig, { status: 201 });
    },
  ),

  // PUT - Atualizar configuração
  http.put(
    `${baseUrl}/competencias/:competenciaId/numeracao/configuracao/:configId`,
    async ({ request, params }) => {
      const { competenciaId, configId } = params;
      const body = await request.json();

      const config = configuracoesFixture.find((c) => c.id === configId);

      if (!config) {
        return HttpResponse.json(
          { message: 'Configuração não encontrada' },
          { status: 404 },
        );
      }

      // Verificar se há atos gerados
      if (config.totalAtosGerados > 0) {
        // Retornar com flag de alerta
        const updatedConfig = {
          ...config,
          ...body,
          previewFormato: gerarPreview({ ...config, ...body }),
          atualizadoEm: new Date().toISOString(),
          alteracaoComImpacto: true,
        };

        return HttpResponse.json(updatedConfig);
      }

      const updatedConfig = {
        ...config,
        ...body,
        previewFormato: gerarPreview({ ...config, ...body }),
        atualizadoEm: new Date().toISOString(),
      };

      return HttpResponse.json(updatedConfig);
    },
  ),

  // GET - Listar competências para importação
  http.get(`${baseUrl}/competencias`, ({ request }) => {
    const url = new URL(request.url);
    const tenantId = url.searchParams.get('tenantId');

    return HttpResponse.json({
      items: [
        {
          id: 'comp-1',
          codigo: 'NOTAS',
          nome: 'Tabelionato de Notas',
          temConfiguracao: true,
        },
        {
          id: 'comp-2',
          codigo: 'REGISTRO_CIVIL',
          nome: 'Registro Civil',
          temConfiguracao: true,
        },
        {
          id: 'comp-3',
          codigo: 'IMOVEIS',
          nome: 'Registro de Imóveis',
          temConfiguracao: false,
        },
      ],
    });
  }),

  // POST - Importar configuração
  http.post(
    `${baseUrl}/competencias/:competenciaId/numeracao/importar`,
    async ({ request, params }) => {
      const { competenciaId } = params;
      const body = await request.json();

      const configOrigem = configuracoesFixture.find(
        (c) => c.competenciaId === body.competenciaOrigemId,
      );

      if (!configOrigem) {
        return HttpResponse.json(
          { message: 'Configuração de origem não encontrada' },
          { status: 404 },
        );
      }

      const configImportada = {
        ...configOrigem,
        id: `config-${Date.now()}`,
        competenciaId,
        proximoNumero: 1,
        ultimoNumeroGerado: 0,
        criadoEm: new Date().toISOString(),
      };

      return HttpResponse.json(configImportada, { status: 201 });
    },
  ),
];

// Helper para gerar preview
function gerarPreview(config: any): string {
  const { tipo, prefixo = '', sufixo = '', digitos, separador = '', proximoNumero, incluirAno, formatoAno } = config;

  if (!digitos || !proximoNumero) return '';

  let numero = String(proximoNumero).padStart(digitos, '0');
  let partes: string[] = [];

  if (prefixo) partes.push(prefixo);

  if (tipo === 'SEQUENCIAL_ANO' && incluirAno) {
    const ano = formatoAno === 'YY'
      ? new Date().getFullYear().toString().slice(-2)
      : new Date().getFullYear().toString();
    partes.push(ano);
  }

  partes.push(numero);

  if (sufixo) partes.push(sufixo);

  return partes.join(separador);
}
```

---

## Mocks de API - Geração

### Arquivo: `src/test/mocks/handlers/geracao-numero.handlers.ts`

```typescript
import { http, HttpResponse } from 'msw';

const baseUrl = '/api/v1';
let ultimoNumero = 0;

export const geracaoNumeroHandlers = [
  // POST - Gerar próximo número
  http.post(
    `${baseUrl}/competencias/:competenciaId/numeracao/gerar`,
    async ({ params }) => {
      const { competenciaId } = params;

      // Simular delay de processamento
      await new Promise((resolve) => setTimeout(resolve, 100));

      ultimoNumero++;

      const numero = {
        id: `numero-${ultimoNumero}`,
        numero: `DOC-${String(ultimoNumero).padStart(6, '0')}`,
        numeroSequencial: ultimoNumero,
        formato: {
          prefixo: 'DOC',
          sequencia: String(ultimoNumero).padStart(6, '0'),
          separador: '-',
        },
        geradoEm: new Date().toISOString(),
        geradoPor: 'operador@cartorio.com',
      };

      return HttpResponse.json(numero);
    },
  ),

  // POST - Gerar número por série
  http.post(
    `${baseUrl}/competencias/:competenciaId/series/:serieId/numeracao/gerar`,
    async ({ params }) => {
      const { serieId } = params;

      await new Promise((resolve) => setTimeout(resolve, 100));

      ultimoNumero++;

      const prefixos: Record<string, string> = {
        'serie-1': 'LN',
        'serie-2': 'LP',
        'serie-3': 'MAT',
      };

      const prefixo = prefixos[serieId as string] || 'SER';

      const numero = {
        id: `numero-${ultimoNumero}`,
        numero: `${prefixo}/2025/${String(ultimoNumero).padStart(4, '0')}`,
        numeroSequencial: ultimoNumero,
        serieId,
        ano: 2025,
        geradoEm: new Date().toISOString(),
      };

      return HttpResponse.json(numero);
    },
  ),
];
```

---

## Mocks de API - Histórico

### Arquivo: `src/test/mocks/handlers/historico-numeracao.handlers.ts`

```typescript
import { http, HttpResponse } from 'msw';
import { historicoFixture } from '../fixtures/historico';

const baseUrl = '/api/v1';

export const historicoNumeracaoHandlers = [
  // GET - Consultar histórico
  http.get(
    `${baseUrl}/competencias/:competenciaId/numeracao/historico`,
    ({ request, params }) => {
      const url = new URL(request.url);
      const page = parseInt(url.searchParams.get('page') || '1');
      const limit = parseInt(url.searchParams.get('limit') || '20');
      const dataInicio = url.searchParams.get('dataInicio');
      const dataFim = url.searchParams.get('dataFim');

      let items = [...historicoFixture];

      // Aplicar filtros
      if (dataInicio || dataFim) {
        items = items.filter((item) => {
          const itemDate = new Date(item.geradoEm);
          if (dataInicio && itemDate < new Date(dataInicio)) return false;
          if (dataFim && itemDate > new Date(dataFim)) return false;
          return true;
        });
      }

      // Paginação
      const start = (page - 1) * limit;
      const end = start + limit;
      const paginatedItems = items.slice(start, end);

      return HttpResponse.json({
        items: paginatedItems,
        total: items.length,
        page,
        limit,
        totalPages: Math.ceil(items.length / limit),
      });
    },
  ),

  // GET - Consultar anomalias
  http.get(
    `${baseUrl}/competencias/:competenciaId/numeracao/historico/anomalias`,
    () => {
      return HttpResponse.json({
        anomalias: [
          {
            tipo: 'LACUNA',
            numerosPulados: [4],
            motivo: 'RESERVA_EXPIRADA',
            detalhes: {
              reservaId: 'res-uuid',
              expiradaEm: '2025-11-30',
            },
          },
          {
            tipo: 'LACUNA',
            numerosPulados: [7],
            motivo: 'CORRECAO',
            detalhes: {
              correcaoId: 'cor-uuid',
              executadaEm: '2025-11-28',
            },
          },
        ],
        totalAnomalias: 2,
        totalNumerosPulados: 2,
      });
    },
  ),

  // GET - Detalhes de número específico
  http.get(
    `${baseUrl}/competencias/:competenciaId/numeracao/historico/:numeroId`,
    ({ params }) => {
      const { numeroId } = params;

      const item = historicoFixture.find((h) => h.id === numeroId);

      if (!item) {
        return HttpResponse.json(
          { message: 'Número não encontrado' },
          { status: 404 },
        );
      }

      return HttpResponse.json({
        ...item,
        auditoria: [
          {
            acao: 'GERACAO',
            usuario: 'operador@cartorio.com',
            timestamp: item.geradoEm,
          },
        ],
      });
    },
  ),

  // GET - Exportar histórico
  http.get(
    `${baseUrl}/competencias/:competenciaId/numeracao/historico/exportar`,
    ({ request }) => {
      const url = new URL(request.url);
      const formato = url.searchParams.get('formato') || 'pdf';

      // Simular geração de arquivo
      const blob = new Blob(['Relatório de Histórico de Numeração'], {
        type: formato === 'pdf' ? 'application/pdf' : 'application/vnd.ms-excel',
      });

      return new HttpResponse(blob, {
        headers: {
          'Content-Type': formato === 'pdf' ? 'application/pdf' : 'application/vnd.ms-excel',
          'Content-Disposition': `attachment; filename="historico-numeracao.${formato}"`,
        },
      });
    },
  ),
];
```

---

## Mocks de API - Reserva

### Arquivo: `src/test/mocks/handlers/reserva-numeracao.handlers.ts`

```typescript
import { http, HttpResponse } from 'msw';
import { reservasFixture } from '../fixtures/reservas';

const baseUrl = '/api/v1';

export const reservaNumeracaoHandlers = [
  // POST - Criar reserva
  http.post(
    `${baseUrl}/competencias/:competenciaId/numeracao/reservar`,
    async ({ request, params }) => {
      const { competenciaId } = params;
      const body = await request.json();

      // Validações
      if (!body.quantidade || body.quantidade < 1 || body.quantidade > 100) {
        return HttpResponse.json(
          { message: ['Quantidade deve estar entre 1 e 100'] },
          { status: 400 },
        );
      }

      if (!body.motivo) {
        return HttpResponse.json(
          { message: ['Motivo é obrigatório'] },
          { status: 400 },
        );
      }

      if (!body.validade) {
        return HttpResponse.json(
          { message: ['Validade é obrigatória'] },
          { status: 400 },
        );
      }

      // Simular reserva
      const ultimoNumero = 200;
      const numeroInicial = ultimoNumero + 1;
      const numeroFinal = numeroInicial + body.quantidade - 1;

      const reserva = {
        id: `reserva-${Date.now()}`,
        competenciaId,
        numeroInicial,
        numeroFinal,
        quantidade: body.quantidade,
        formatoInicial: `DOC-${String(numeroInicial).padStart(6, '0')}`,
        formatoFinal: `DOC-${String(numeroFinal).padStart(6, '0')}`,
        motivo: body.motivo,
        validade: body.validade,
        status: 'ATIVA',
        numerosUtilizados: 0,
        reservadoPor: 'admin@cartorio.com',
        reservadoEm: new Date().toISOString(),
        comprovante: 'data:application/pdf;base64,JVBERi0xLjQK...', // Base64 mock
      };

      return HttpResponse.json(reserva, { status: 201 });
    },
  ),

  // GET - Listar reservas
  http.get(
    `${baseUrl}/competencias/:competenciaId/numeracao/reservas`,
    ({ request }) => {
      const url = new URL(request.url);
      const status = url.searchParams.get('status');

      let items = [...reservasFixture];

      if (status) {
        items = items.filter((r) => r.status === status);
      }

      return HttpResponse.json({
        items,
        total: items.length,
      });
    },
  ),

  // DELETE - Cancelar reserva
  http.delete(
    `${baseUrl}/competencias/:competenciaId/numeracao/reservas/:reservaId`,
    ({ params }) => {
      const { reservaId } = params;

      const reserva = reservasFixture.find((r) => r.id === reservaId);

      if (!reserva) {
        return HttpResponse.json(
          { message: 'Reserva não encontrada' },
          { status: 404 },
        );
      }

      if (reserva.status !== 'ATIVA') {
        return HttpResponse.json(
          { message: 'Apenas reservas ativas podem ser canceladas' },
          { status: 400 },
        );
      }

      return HttpResponse.json(
        {
          message: 'Reserva cancelada com sucesso',
          numerosDevolvidos: reserva.quantidade - reserva.numerosUtilizados,
        },
        { status: 200 },
      );
    },
  ),

  // GET - Baixar comprovante
  http.get(
    `${baseUrl}/competencias/:competenciaId/numeracao/reservas/:reservaId/comprovante`,
    () => {
      const blob = new Blob(['Comprovante de Reserva de Numeração'], {
        type: 'application/pdf',
      });

      return new HttpResponse(blob, {
        headers: {
          'Content-Type': 'application/pdf',
          'Content-Disposition': 'attachment; filename="comprovante-reserva.pdf"',
        },
      });
    },
  ),
];
```

---

## Mocks de API - Correção

### Arquivo: `src/test/mocks/handlers/correcao-numeracao.handlers.ts`

```typescript
import { http, HttpResponse, delay } from 'msw';

const baseUrl = '/api/v1';

export const correcaoNumeracaoHandlers = [
  // POST - Aplicar correção
  http.post(
    `${baseUrl}/competencias/:competenciaId/numeracao/corrigir`,
    async ({ request, params }) => {
      const { competenciaId } = params;
      const body = await request.json();

      // Validações
      if (!body.tipoCorrecao) {
        return HttpResponse.json(
          { message: ['Tipo de correção é obrigatório'] },
          { status: 400 },
        );
      }

      if (!body.novoValor) {
        return HttpResponse.json(
          { message: ['Novo valor é obrigatório'] },
          { status: 400 },
        );
      }

      if (!body.justificativa || body.justificativa.length < 20) {
        return HttpResponse.json(
          { message: ['Justificativa deve ter no mínimo 20 caracteres'] },
          { status: 400 },
        );
      }

      if (!body.senha) {
        return HttpResponse.json(
          { message: ['Senha é obrigatória'] },
          { status: 400 },
        );
      }

      // Validar senha
      if (body.senha !== 'senha123') {
        return HttpResponse.json(
          { message: ['Senha incorreta'] },
          { status: 401 },
        );
      }

      // Validar correção RETROCEDER (alto risco)
      if (body.tipoCorrecao === 'RETROCEDER_CONTADOR') {
        if (!body.documentoComprobatorio) {
          return HttpResponse.json(
            { message: ['Documento comprobatório é obrigatório para operações de alto risco'] },
            { status: 400 },
          );
        }

        // Simular verificação de aprovação
        if (!body.aprovadoPor) {
          return HttpResponse.json(
            {
              message: ['Esta operação requer aprovação de Super Admin'],
              requerAprovacao: true,
            },
            { status: 403 },
          );
        }
      }

      // Simular processamento
      await delay(500);

      const correcao = {
        id: `correcao-${Date.now()}`,
        competenciaId,
        tipoCorrecao: body.tipoCorrecao,
        valorAnterior: body.valorAtual,
        valorNovo: body.novoValor,
        numerosPulados:
          body.tipoCorrecao === 'AVANCAR_CONTADOR'
            ? body.novoValor - body.valorAtual
            : 0,
        justificativa: body.justificativa,
        documentoComprobatorio: body.documentoComprobatorio,
        risco:
          body.tipoCorrecao === 'RETROCEDER_CONTADOR' ||
          body.tipoCorrecao === 'CORRIGIR_DUPLICIDADE'
            ? 'ALTO'
            : 'BAIXO',
        backupId: `backup-${Date.now()}`,
        executadoPor: 'admin@cartorio.com',
        executadoEm: new Date().toISOString(),
        logAuditoriaId: `log-${Date.now()}`,
      };

      return HttpResponse.json(correcao, { status: 200 });
    },
  ),

  // GET - Listar correções
  http.get(
    `${baseUrl}/competencias/:competenciaId/numeracao/correcoes`,
    () => {
      return HttpResponse.json({
        items: [
          {
            id: 'cor-1',
            tipoCorrecao: 'AVANCAR_CONTADOR',
            valorAnterior: 500,
            valorNovo: 600,
            executadoPor: 'admin@cartorio.com',
            executadoEm: '2025-11-28T10:00:00Z',
            risco: 'BAIXO',
          },
        ],
        total: 1,
      });
    },
  ),

  // POST - Solicitar aprovação
  http.post(
    `${baseUrl}/competencias/:competenciaId/numeracao/correcoes/:correcaoId/solicitar-aprovacao`,
    async ({ params }) => {
      const { correcaoId } = params;

      await delay(300);

      return HttpResponse.json({
        message: 'Solicitação de aprovação enviada para Super Admin',
        solicitacaoId: `sol-${Date.now()}`,
        pendente: true,
      });
    },
  ),
];
```

---

## Fixtures de Dados

### Arquivo: `src/test/mocks/fixtures/configuracoes.ts`

```typescript
export const configuracoesFixture = [
  {
    id: 'config-1',
    tenantId: 'tenant-1',
    competenciaId: 'comp-1',
    tipo: 'SEQUENCIAL_SIMPLES',
    prefixo: 'ESC',
    sufixo: '',
    digitos: 6,
    separador: '-',
    incluirAno: false,
    proximoNumero: 7,
    ultimoNumeroGerado: 6,
    totalAtosGerados: 250,
    previewFormato: 'ESC-000007',
    criadoEm: '2025-01-15T10:00:00Z',
    criadoPor: 'admin@cartorio.com',
  },
  {
    id: 'config-2',
    tenantId: 'tenant-1',
    competenciaId: 'comp-2',
    tipo: 'SEQUENCIAL_ANO',
    prefixo: 'RC',
    sufixo: '',
    digitos: 5,
    separador: '/',
    incluirAno: true,
    formatoAno: 'YYYY',
    proximoNumero: 4,
    anoAtual: 2025,
    ultimoNumeroGerado: 3,
    totalAtosGerados: 3,
    previewFormato: 'RC/2025/00004',
    criadoEm: '2025-01-10T09:00:00Z',
    criadoPor: 'admin@cartorio.com',
  },
  {
    id: 'config-3',
    tenantId: 'tenant-1',
    competenciaId: 'comp-3',
    tipo: 'POR_LIVRO',
    digitos: 4,
    separador: '/',
    incluirAno: true,
    formatoAno: 'YYYY',
    proximoNumero: 1,
    series: [
      {
        serieId: 'serie-1',
        prefixo: 'MAT',
        proximoNumero: 4,
        ultimoNumeroGerado: 3,
        previewFormato: 'MAT/2025/0004',
      },
      {
        serieId: 'serie-2',
        prefixo: 'AVB',
        proximoNumero: 3,
        ultimoNumeroGerado: 2,
        previewFormato: 'AVB/2025/0003',
      },
    ],
    criadoEm: '2025-01-05T08:00:00Z',
    criadoPor: 'admin@cartorio.com',
  },
];
```

### Arquivo: `src/test/mocks/fixtures/historico.ts`

```typescript
export const historicoFixture = [
  {
    id: 'hist-1',
    competenciaId: 'comp-1',
    numero: 'ESC-000001',
    numeroSequencial: 1,
    tipo: 'GERACAO_AUTOMATICA',
    atoId: 'ato-1',
    geradoEm: '2025-01-15T10:00:00Z',
    geradoPor: 'operador@cartorio.com',
  },
  {
    id: 'hist-2',
    competenciaId: 'comp-1',
    numero: 'ESC-000002',
    numeroSequencial: 2,
    tipo: 'GERACAO_AUTOMATICA',
    atoId: 'ato-2',
    geradoEm: '2025-01-15T11:00:00Z',
    geradoPor: 'operador@cartorio.com',
  },
  {
    id: 'hist-3',
    competenciaId: 'comp-1',
    numero: 'ESC-000003',
    numeroSequencial: 3,
    tipo: 'GERACAO_AUTOMATICA',
    atoId: 'ato-3',
    geradoEm: '2025-01-15T12:00:00Z',
    geradoPor: 'operador@cartorio.com',
  },
  // Número 4 pulado (lacuna intencional)
  {
    id: 'hist-5',
    competenciaId: 'comp-1',
    numero: 'ESC-000005',
    numeroSequencial: 5,
    tipo: 'GERACAO_AUTOMATICA',
    atoId: 'ato-5',
    geradoEm: '2025-01-15T14:00:00Z',
    geradoPor: 'operador@cartorio.com',
  },
  {
    id: 'hist-6',
    competenciaId: 'comp-1',
    numero: 'ESC-000006',
    numeroSequencial: 6,
    tipo: 'GERACAO_AUTOMATICA',
    atoId: 'ato-6',
    geradoEm: '2025-01-15T15:00:00Z',
    geradoPor: 'operador@cartorio.com',
  },
];
```

### Arquivo: `src/test/mocks/fixtures/reservas.ts`

```typescript
export const reservasFixture = [
  {
    id: 'reserva-1',
    competenciaId: 'comp-1',
    numeroInicial: 10,
    numeroFinal: 19,
    quantidade: 10,
    formatoInicial: 'ESC-000010',
    formatoFinal: 'ESC-000019',
    motivo: 'Trabalho offline - cartório auxiliar',
    validade: '2025-12-31',
    status: 'ATIVA',
    numerosUtilizados: 3,
    reservadoPor: 'admin@cartorio.com',
    reservadoEm: '2025-11-01T10:00:00Z',
  },
  {
    id: 'reserva-2',
    competenciaId: 'comp-1',
    numeroInicial: 4,
    numeroFinal: 4,
    quantidade: 1,
    formatoInicial: 'ESC-000004',
    formatoFinal: 'ESC-000004',
    motivo: 'Reserva para processo específico',
    validade: '2025-11-30',
    status: 'EXPIRADA',
    numerosUtilizados: 0,
    reservadoPor: 'admin@cartorio.com',
    reservadoEm: '2025-10-15T09:00:00Z',
  },
];
```

---

## Mocks de Erro

### Arquivo: `src/test/mocks/handlers/error-scenarios.ts`

```typescript
import { http, HttpResponse, delay } from 'msw';

const baseUrl = '/api/v1';

// Cenários de erro para testes
export const errorHandlers = {
  // Timeout
  timeout: http.post(
    `${baseUrl}/competencias/:id/numeracao/gerar`,
    async () => {
      await delay('infinite');
    },
  ),

  // Server Error
  serverError: http.post(
    `${baseUrl}/competencias/:id/numeracao/configuracao`,
    () => {
      return HttpResponse.json(
        { message: 'Erro interno do servidor' },
        { status: 500 },
      );
    },
  ),

  // Validation Error
  validationError: http.post(
    `${baseUrl}/competencias/:id/numeracao/configuracao`,
    () => {
      return HttpResponse.json(
        {
          message: [
            'Número de dígitos deve estar entre 1 e 10',
            'Próximo número deve ser maior que zero',
          ],
        },
        { status: 400 },
      );
    },
  ),

  // Not Found
  notFound: http.get(
    `${baseUrl}/competencias/:id/numeracao/configuracao`,
    () => {
      return HttpResponse.json(
        { message: 'Configuração não encontrada' },
        { status: 404 },
      );
    },
  ),

  // Unauthorized
  unauthorized: http.post(
    `${baseUrl}/competencias/:id/numeracao/corrigir`,
    () => {
      return HttpResponse.json(
        { message: 'Senha incorreta' },
        { status: 401 },
      );
    },
  ),

  // Forbidden
  forbidden: http.post(
    `${baseUrl}/competencias/:id/numeracao/corrigir`,
    () => {
      return HttpResponse.json(
        {
          message: 'Esta operação requer aprovação de Super Admin',
          requerAprovacao: true,
        },
        { status: 403 },
      );
    },
  ),

  // Conflict
  conflict: http.post(
    `${baseUrl}/competencias/:id/numeracao/configuracao`,
    () => {
      return HttpResponse.json(
        { message: 'Já existe uma configuração para esta competência' },
        { status: 409 },
      );
    },
  ),
};
```

---

## Handlers Principais

### Arquivo: `src/test/mocks/handlers/index.ts`

```typescript
import { configuracaoNumeracaoHandlers } from './configuracao-numeracao.handlers';
import { geracaoNumeroHandlers } from './geracao-numero.handlers';
import { historicoNumeracaoHandlers } from './historico-numeracao.handlers';
import { reservaNumeracaoHandlers } from './reserva-numeracao.handlers';
import { correcaoNumeracaoHandlers } from './correcao-numeracao.handlers';

export const handlers = [
  ...configuracaoNumeracaoHandlers,
  ...geracaoNumeroHandlers,
  ...historicoNumeracaoHandlers,
  ...reservaNumeracaoHandlers,
  ...correcaoNumeracaoHandlers,
];
```

---

## Uso nos Testes

### Exemplo: Sobrescrever Handler em Teste Específico

```typescript
import { server } from '@/test/mocks/server';
import { http, HttpResponse } from 'msw';

it('deve tratar erro de validação', async () => {
  // Sobrescrever handler apenas para este teste
  server.use(
    http.post('/api/v1/competencias/:id/numeracao/configuracao', () => {
      return HttpResponse.json(
        { message: ['Erro de validação customizado'] },
        { status: 400 },
      );
    }),
  );

  // ... resto do teste
});
```

---

## Resumo de Massa de Teste

### Fixtures Criados
- **Configurações:** 3 tipos diferentes
- **Histórico:** 5 registros + lacuna intencional
- **Reservas:** 2 (1 ativa + 1 expirada)
- **Handlers:** 25+ endpoints mockados
- **Cenários de Erro:** 7 tipos

### Cobertura
- Todos os endpoints da API
- Todos os cenários de sucesso
- Todos os cenários de erro
- Validações e edge cases

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Claude Code | Versão inicial |
