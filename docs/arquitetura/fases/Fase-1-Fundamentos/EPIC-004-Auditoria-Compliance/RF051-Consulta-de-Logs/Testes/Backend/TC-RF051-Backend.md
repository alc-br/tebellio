# Test Cases - Backend API - RF051

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF051 - Consulta de Logs
**Framework:** Jest + Supertest
**Linguagem:** TypeScript

---

## Setup de Testes

### Dependencias

```json
{
  "devDependencies": {
    "@types/jest": "^29.5.0",
    "@types/node": "^20.0.0",
    "@types/supertest": "^2.0.16",
    "jest": "^29.5.0",
    "supertest": "^6.3.3",
    "ts-jest": "^29.1.0",
    "ts-node": "^10.9.1"
  }
}
```

### Configuracao Jest

```typescript
// jest.config.ts
import type { Config } from 'jest';

const config: Config = {
  preset: 'ts-jest',
  testEnvironment: 'node',
  roots: ['<rootDir>/src'],
  testMatch: ['**/__tests__/**/*.test.ts'],
  collectCoverageFrom: [
    'src/**/*.ts',
    '!src/**/*.d.ts',
    '!src/**/*.interface.ts'
  ],
  coverageThreshold: {
    global: {
      branches: 80,
      functions: 80,
      lines: 80,
      statements: 80
    }
  }
};

export default config;
```

### Setup Global

```typescript
// src/__tests__/setup.ts
import { PrismaClient } from '@prisma/client';
import { mockDeep, mockReset, DeepMockProxy } from 'jest-mock-extended';

export const prisma = mockDeep<PrismaClient>();

beforeEach(() => {
  mockReset(prisma);
});

afterAll(async () => {
  await prisma.$disconnect();
});
```

---

## Test Cases - Consulta de Logs

### TC-BACK-001: GET /api/v1/audit/logs - Consulta Simples

**Cenario:** CN-BACK-001
**Prioridade:** Alta

```typescript
// src/__tests__/audit-logs/get-logs.test.ts
import request from 'supertest';
import { app } from '../../app';
import { prisma } from '../setup';
import { generateToken } from '../helpers/auth-helper';

describe('GET /api/v1/audit/logs', () => {
  describe('TC-BACK-001: Consulta Simples', () => {
    it('deve retornar logs das ultimas 24h com paginacao', async () => {
      // Arrange
      const token = generateToken({
        userId: 'user-123',
        permissions: ['AUDIT_READ']
      });

      const mockLogs = [
        {
          id: 'log-1',
          timestamp: new Date('2025-12-01T10:00:00Z'),
          userId: 'user-456',
          userName: 'Joao Silva',
          action: 'UPDATE',
          resourceType: 'livro',
          resourceId: 'livro-1',
          status: 'SUCCESS',
          ipAddress: '192.168.1.100'
        },
        {
          id: 'log-2',
          timestamp: new Date('2025-12-01T09:00:00Z'),
          userId: 'user-789',
          userName: 'Maria Santos',
          action: 'CREATE',
          resourceType: 'ato',
          resourceId: 'ato-1',
          status: 'SUCCESS',
          ipAddress: '192.168.1.101'
        }
      ];

      prisma.auditLog.findMany.mockResolvedValue(mockLogs);
      prisma.auditLog.count.mockResolvedValue(150);

      // Act
      const response = await request(app)
        .get('/api/v1/audit/logs')
        .set('Authorization', `Bearer ${token}`)
        .expect(200);

      // Assert
      expect(response.body).toMatchObject({
        data: expect.arrayContaining([
          expect.objectContaining({
            id: 'log-1',
            user_name: 'Joao Silva',
            action: 'UPDATE'
          })
        ]),
        pagination: {
          page: 1,
          page_size: 20,
          total_records: 150,
          total_pages: 8
        }
      });

      expect(response.body.filters_applied).toHaveProperty('date_from');
      expect(response.body.filters_applied).toHaveProperty('date_to');
    });

    it('deve aplicar filtro default de 24 horas', async () => {
      // Arrange
      const token = generateToken({ permissions: ['AUDIT_READ'] });
      prisma.auditLog.findMany.mockResolvedValue([]);
      prisma.auditLog.count.mockResolvedValue(0);

      // Act
      await request(app)
        .get('/api/v1/audit/logs')
        .set('Authorization', `Bearer ${token}`)
        .expect(200);

      // Assert
      const whereClause = prisma.auditLog.findMany.mock.calls[0][0].where;
      expect(whereClause.timestamp).toHaveProperty('gte');
      expect(whereClause.timestamp).toHaveProperty('lte');

      const dateFrom = whereClause.timestamp.gte;
      const dateTo = whereClause.timestamp.lte;
      const diffHours = (dateTo - dateFrom) / (1000 * 60 * 60);

      expect(diffHours).toBe(24);
    });

    it('deve ordenar por timestamp DESC por padrao', async () => {
      // Arrange
      const token = generateToken({ permissions: ['AUDIT_READ'] });
      prisma.auditLog.findMany.mockResolvedValue([]);
      prisma.auditLog.count.mockResolvedValue(0);

      // Act
      await request(app)
        .get('/api/v1/audit/logs')
        .set('Authorization', `Bearer ${token}`)
        .expect(200);

      // Assert
      const orderBy = prisma.auditLog.findMany.mock.calls[0][0].orderBy;
      expect(orderBy).toEqual({ timestamp: 'desc' });
    });
  });
});
```

---

### TC-BACK-002: Filtros Customizados

**Cenario:** CN-BACK-002 a CN-BACK-006
**Prioridade:** Alta

```typescript
describe('TC-BACK-002: Filtros Customizados', () => {
  describe('Filtro por Periodo', () => {
    it('deve aceitar periodo customizado valido', async () => {
      // Arrange
      const token = generateToken({ permissions: ['AUDIT_READ'] });
      prisma.auditLog.findMany.mockResolvedValue([]);
      prisma.auditLog.count.mockResolvedValue(0);

      const dateFrom = '2025-11-01T00:00:00Z';
      const dateTo = '2025-11-30T23:59:59Z';

      // Act
      const response = await request(app)
        .get('/api/v1/audit/logs')
        .query({ date_from: dateFrom, date_to: dateTo })
        .set('Authorization', `Bearer ${token}`)
        .expect(200);

      // Assert
      const whereClause = prisma.auditLog.findMany.mock.calls[0][0].where;
      expect(whereClause.timestamp.gte).toEqual(new Date(dateFrom));
      expect(whereClause.timestamp.lte).toEqual(new Date(dateTo));
    });

    it('deve rejeitar periodo maior que 90 dias', async () => {
      // Arrange
      const token = generateToken({ permissions: ['AUDIT_READ'] });
      const dateFrom = '2025-01-01T00:00:00Z';
      const dateTo = '2025-12-01T23:59:59Z';

      // Act
      const response = await request(app)
        .get('/api/v1/audit/logs')
        .query({ date_from: dateFrom, date_to: dateTo })
        .set('Authorization', `Bearer ${token}`)
        .expect(400);

      // Assert
      expect(response.body.error).toMatchObject({
        code: 'PERIOD_TOO_LARGE',
        message: expect.stringContaining('90 dias')
      });
    });

    it('deve rejeitar date_from maior que date_to', async () => {
      // Arrange
      const token = generateToken({ permissions: ['AUDIT_READ'] });

      // Act
      const response = await request(app)
        .get('/api/v1/audit/logs')
        .query({
          date_from: '2025-12-01T00:00:00Z',
          date_to: '2025-11-01T00:00:00Z'
        })
        .set('Authorization', `Bearer ${token}`)
        .expect(400);

      // Assert
      expect(response.body.error.code).toBe('INVALID_DATE_RANGE');
    });
  });

  describe('Filtro por Usuario', () => {
    it('deve filtrar logs por user_id', async () => {
      // Arrange
      const token = generateToken({ permissions: ['AUDIT_READ'] });
      const userId = 'user-123';

      prisma.auditLog.findMany.mockResolvedValue([]);
      prisma.auditLog.count.mockResolvedValue(0);

      // Act
      await request(app)
        .get('/api/v1/audit/logs')
        .query({ user_id: userId })
        .set('Authorization', `Bearer ${token}`)
        .expect(200);

      // Assert
      const whereClause = prisma.auditLog.findMany.mock.calls[0][0].where;
      expect(whereClause.userId).toBe(userId);
    });

    it('deve validar formato UUID do user_id', async () => {
      // Arrange
      const token = generateToken({ permissions: ['AUDIT_READ'] });

      // Act
      const response = await request(app)
        .get('/api/v1/audit/logs')
        .query({ user_id: 'invalid-uuid' })
        .set('Authorization', `Bearer ${token}`)
        .expect(400);

      // Assert
      expect(response.body.error.code).toBe('INVALID_UUID');
    });
  });

  describe('Filtro por Acoes', () => {
    it('deve filtrar por multiplas acoes', async () => {
      // Arrange
      const token = generateToken({ permissions: ['AUDIT_READ'] });
      prisma.auditLog.findMany.mockResolvedValue([]);
      prisma.auditLog.count.mockResolvedValue(0);

      // Act
      await request(app)
        .get('/api/v1/audit/logs')
        .query({ actions: 'CREATE,UPDATE,DELETE' })
        .set('Authorization', `Bearer ${token}`)
        .expect(200);

      // Assert
      const whereClause = prisma.auditLog.findMany.mock.calls[0][0].where;
      expect(whereClause.action).toEqual({
        in: ['CREATE', 'UPDATE', 'DELETE']
      });
    });

    it('deve rejeitar acoes invalidas', async () => {
      // Arrange
      const token = generateToken({ permissions: ['AUDIT_READ'] });

      // Act
      const response = await request(app)
        .get('/api/v1/audit/logs')
        .query({ actions: 'INVALID_ACTION' })
        .set('Authorization', `Bearer ${token}`)
        .expect(400);

      // Assert
      expect(response.body.error.code).toBe('INVALID_ACTION');
    });
  });

  describe('Filtro por Recurso', () => {
    it('deve filtrar por resource_type', async () => {
      // Arrange
      const token = generateToken({ permissions: ['AUDIT_READ'] });
      prisma.auditLog.findMany.mockResolvedValue([]);
      prisma.auditLog.count.mockResolvedValue(0);

      // Act
      await request(app)
        .get('/api/v1/audit/logs')
        .query({ resource_type: 'livro' })
        .set('Authorization', `Bearer ${token}`)
        .expect(200);

      // Assert
      const whereClause = prisma.auditLog.findMany.mock.calls[0][0].where;
      expect(whereClause.resourceType).toBe('livro');
    });

    it('deve filtrar por resource_id especifico', async () => {
      // Arrange
      const token = generateToken({ permissions: ['AUDIT_READ'] });
      const resourceId = 'livro-123';

      prisma.auditLog.findMany.mockResolvedValue([]);
      prisma.auditLog.count.mockResolvedValue(0);

      // Act
      await request(app)
        .get('/api/v1/audit/logs')
        .query({ resource_id: resourceId })
        .set('Authorization', `Bearer ${token}`)
        .expect(200);

      // Assert
      const whereClause = prisma.auditLog.findMany.mock.calls[0][0].where;
      expect(whereClause.resourceId).toBe(resourceId);
    });
  });

  describe('Filtros Combinados', () => {
    it('deve aplicar multiplos filtros com AND', async () => {
      // Arrange
      const token = generateToken({ permissions: ['AUDIT_READ'] });
      prisma.auditLog.findMany.mockResolvedValue([]);
      prisma.auditLog.count.mockResolvedValue(0);

      // Act
      await request(app)
        .get('/api/v1/audit/logs')
        .query({
          user_id: 'user-123',
          actions: 'UPDATE,DELETE',
          resource_type: 'livro',
          status: 'SUCCESS'
        })
        .set('Authorization', `Bearer ${token}`)
        .expect(200);

      // Assert
      const whereClause = prisma.auditLog.findMany.mock.calls[0][0].where;
      expect(whereClause).toMatchObject({
        userId: 'user-123',
        action: { in: ['UPDATE', 'DELETE'] },
        resourceType: 'livro',
        status: 'SUCCESS'
      });
    });
  });
});
```

---

### TC-BACK-003: Paginacao e Ordenacao

**Cenario:** CN-BACK-007, CN-BACK-008
**Prioridade:** Alta

```typescript
describe('TC-BACK-003: Paginacao e Ordenacao', () => {
  describe('Paginacao', () => {
    it('deve paginar resultados corretamente', async () => {
      // Arrange
      const token = generateToken({ permissions: ['AUDIT_READ'] });
      prisma.auditLog.findMany.mockResolvedValue([]);
      prisma.auditLog.count.mockResolvedValue(500);

      const page = 3;
      const pageSize = 50;

      // Act
      const response = await request(app)
        .get('/api/v1/audit/logs')
        .query({ page, page_size: pageSize })
        .set('Authorization', `Bearer ${token}`)
        .expect(200);

      // Assert
      expect(response.body.pagination).toMatchObject({
        page: 3,
        page_size: 50,
        total_records: 500,
        total_pages: 10
      });

      const skip = prisma.auditLog.findMany.mock.calls[0][0].skip;
      const take = prisma.auditLog.findMany.mock.calls[0][0].take;

      expect(skip).toBe(100); // (3 - 1) * 50
      expect(take).toBe(50);
    });

    it('deve validar page_size minimo e maximo', async () => {
      // Arrange
      const token = generateToken({ permissions: ['AUDIT_READ'] });

      // Act & Assert - Minimo
      let response = await request(app)
        .get('/api/v1/audit/logs')
        .query({ page_size: 5 })
        .set('Authorization', `Bearer ${token}`)
        .expect(400);

      expect(response.body.error.details).toContainEqual(
        expect.objectContaining({
          field: 'page_size',
          error: expect.stringContaining('minimo: 10')
        })
      );

      // Act & Assert - Maximo
      response = await request(app)
        .get('/api/v1/audit/logs')
        .query({ page_size: 200 })
        .set('Authorization', `Bearer ${token}`)
        .expect(400);

      expect(response.body.error.details).toContainEqual(
        expect.objectContaining({
          field: 'page_size',
          error: expect.stringContaining('maximo: 100')
        })
      );
    });

    it('deve usar valores default quando nao especificado', async () => {
      // Arrange
      const token = generateToken({ permissions: ['AUDIT_READ'] });
      prisma.auditLog.findMany.mockResolvedValue([]);
      prisma.auditLog.count.mockResolvedValue(0);

      // Act
      await request(app)
        .get('/api/v1/audit/logs')
        .set('Authorization', `Bearer ${token}`)
        .expect(200);

      // Assert
      const skip = prisma.auditLog.findMany.mock.calls[0][0].skip;
      const take = prisma.auditLog.findMany.mock.calls[0][0].take;

      expect(skip).toBe(0);
      expect(take).toBe(20);
    });
  });

  describe('Ordenacao', () => {
    it('deve ordenar por campo especificado', async () => {
      // Arrange
      const token = generateToken({ permissions: ['AUDIT_READ'] });
      prisma.auditLog.findMany.mockResolvedValue([]);
      prisma.auditLog.count.mockResolvedValue(0);

      // Act
      await request(app)
        .get('/api/v1/audit/logs')
        .query({ sort_by: 'user_name', sort_order: 'asc' })
        .set('Authorization', `Bearer ${token}`)
        .expect(200);

      // Assert
      const orderBy = prisma.auditLog.findMany.mock.calls[0][0].orderBy;
      expect(orderBy).toEqual({ userName: 'asc' });
    });

    it('deve rejeitar campos nao ordenaveis', async () => {
      // Arrange
      const token = generateToken({ permissions: ['AUDIT_READ'] });

      // Act
      const response = await request(app)
        .get('/api/v1/audit/logs')
        .query({ sort_by: 'invalid_field' })
        .set('Authorization', `Bearer ${token}`)
        .expect(400);

      // Assert
      expect(response.body.error.code).toBe('INVALID_SORT_FIELD');
    });

    it('deve validar sort_order (asc/desc)', async () => {
      // Arrange
      const token = generateToken({ permissions: ['AUDIT_READ'] });

      // Act
      const response = await request(app)
        .get('/api/v1/audit/logs')
        .query({ sort_by: 'timestamp', sort_order: 'invalid' })
        .set('Authorization', `Bearer ${token}`)
        .expect(400);

      // Assert
      expect(response.body.error.code).toBe('INVALID_SORT_ORDER');
    });
  });
});
```

---

### TC-BACK-004: Seguranca e Autorizacao

**Cenario:** CN-BACK-016, CN-BACK-017
**Prioridade:** Alta

```typescript
describe('TC-BACK-004: Seguranca e Autorizacao', () => {
  it('deve rejeitar requisicao sem token', async () => {
    // Act
    const response = await request(app)
      .get('/api/v1/audit/logs')
      .expect(401);

    // Assert
    expect(response.body.error).toMatchObject({
      code: 'UNAUTHORIZED',
      message: expect.stringContaining('Token')
    });
  });

  it('deve rejeitar token invalido', async () => {
    // Act
    const response = await request(app)
      .get('/api/v1/audit/logs')
      .set('Authorization', 'Bearer invalid-token')
      .expect(401);

    // Assert
    expect(response.body.error.code).toBe('INVALID_TOKEN');
  });

  it('deve rejeitar token expirado', async () => {
    // Arrange
    const expiredToken = generateToken(
      { permissions: ['AUDIT_READ'] },
      { expiresIn: '-1h' }
    );

    // Act
    const response = await request(app)
      .get('/api/v1/audit/logs')
      .set('Authorization', `Bearer ${expiredToken}`)
      .expect(401);

    // Assert
    expect(response.body.error.code).toBe('TOKEN_EXPIRED');
  });

  it('deve rejeitar usuario sem permissao AUDIT_READ', async () => {
    // Arrange
    const token = generateToken({
      permissions: ['OTHER_PERMISSION']
    });

    // Act
    const response = await request(app)
      .get('/api/v1/audit/logs')
      .set('Authorization', `Bearer ${token}`)
      .expect(403);

    // Assert
    expect(response.body.error).toMatchObject({
      code: 'FORBIDDEN',
      message: expect.stringContaining('permissao'),
      required_permission: 'AUDIT_READ'
    });
  });

  it('deve permitir acesso com permissao correta', async () => {
    // Arrange
    const token = generateToken({
      permissions: ['AUDIT_READ']
    });
    prisma.auditLog.findMany.mockResolvedValue([]);
    prisma.auditLog.count.mockResolvedValue(0);

    // Act
    await request(app)
      .get('/api/v1/audit/logs')
      .set('Authorization', `Bearer ${token}`)
      .expect(200);
  });
});
```

---

### TC-BACK-005: Detalhe de Log

**Cenario:** CN-BACK-021 a CN-BACK-025
**Prioridade:** Alta

```typescript
describe('TC-BACK-005: Detalhe de Log', () => {
  it('deve retornar detalhes completos do log', async () => {
    // Arrange
    const token = generateToken({ permissions: ['AUDIT_READ'] });
    const logId = 'log-123';

    const mockLog = {
      id: logId,
      timestamp: new Date('2025-12-01T10:00:00Z'),
      severity: 'INFO',
      status: 'SUCCESS',
      userId: 'user-123',
      userName: 'Joao Silva',
      userEmail: 'joao@email.com',
      userProfile: 'Tabeliao',
      sessionId: 'session-123',
      ipAddress: '192.168.1.100',
      userAgent: 'Mozilla/5.0 Chrome/120',
      action: 'UPDATE',
      resourceType: 'livro',
      resourceId: 'livro-123',
      resourceName: 'Livro de Notas 001',
      oldValues: { status: 'ABERTO', folhas_usadas: 150 },
      newValues: { status: 'ENCERRADO', folhas_usadas: 200 },
      requestId: 'req-123',
      durationMs: 120,
      hash: 'sha256-hash',
      signatureValid: true
    };

    prisma.auditLog.findUnique.mockResolvedValue(mockLog);

    // Act
    const response = await request(app)
      .get(`/api/v1/audit/logs/${logId}`)
      .set('Authorization', `Bearer ${token}`)
      .expect(200);

    // Assert
    expect(response.body).toMatchObject({
      id: logId,
      timestamp: '2025-12-01T10:00:00.000Z',
      severity: 'INFO',
      status: 'SUCCESS',
      user: {
        id: 'user-123',
        name: 'Joao Silva',
        email: 'joao@email.com',
        profile: 'Tabeliao'
      },
      session: {
        id: 'session-123',
        ip_address: '192.168.1.100',
        user_agent: 'Mozilla/5.0 Chrome/120'
      },
      action: 'UPDATE',
      resource: {
        type: 'livro',
        id: 'livro-123',
        name: 'Livro de Notas 001'
      },
      changes: {
        old_values: {
          status: 'ABERTO',
          folhas_usadas: 150
        },
        new_values: {
          status: 'ENCERRADO',
          folhas_usadas: 200
        }
      },
      metadata: {
        request_id: 'req-123',
        duration_ms: 120,
        hash: 'sha256-hash',
        signature_valid: true
      }
    });
  });

  it('deve retornar 404 para log inexistente', async () => {
    // Arrange
    const token = generateToken({ permissions: ['AUDIT_READ'] });
    prisma.auditLog.findUnique.mockResolvedValue(null);

    // Act
    const response = await request(app)
      .get('/api/v1/audit/logs/non-existent')
      .set('Authorization', `Bearer ${token}`)
      .expect(404);

    // Assert
    expect(response.body.error).toMatchObject({
      code: 'LOG_NOT_FOUND',
      message: expect.stringContaining('nao encontrado')
    });
  });

  it('deve detectar hash invalido', async () => {
    // Arrange
    const token = generateToken({ permissions: ['AUDIT_READ'] });

    const mockLog = {
      id: 'log-123',
      timestamp: new Date(),
      userId: 'user-123',
      action: 'UPDATE',
      hash: 'wrong-hash',
      // ... outros campos
    };

    prisma.auditLog.findUnique.mockResolvedValue(mockLog);

    // Act
    const response = await request(app)
      .get('/api/v1/audit/logs/log-123')
      .set('Authorization', `Bearer ${token}`)
      .expect(200);

    // Assert
    expect(response.body.metadata.signature_valid).toBe(false);
    expect(response.body.warnings).toContainEqual(
      expect.objectContaining({
        code: 'INTEGRITY_CHECK_FAILED',
        severity: 'CRITICAL'
      })
    );
  });
});
```

---

### TC-BACK-006: Exportacao

**Cenario:** CN-BACK-026 a CN-BACK-033
**Prioridade:** Alta

```typescript
describe('TC-BACK-006: Exportacao', () => {
  describe('POST /api/v1/audit/logs/export', () => {
    it('deve criar job de exportacao CSV', async () => {
      // Arrange
      const token = generateToken({ permissions: ['AUDIT_EXPORT'] });

      const exportRequest = {
        format: 'csv',
        filters: {
          date_from: '2025-11-01',
          date_to: '2025-11-30'
        },
        fields: ['timestamp', 'user_name', 'action', 'resource_type', 'status']
      };

      const mockExport = {
        id: 'export-123',
        status: 'PROCESSING',
        format: 'csv',
        estimatedRecords: 1500
      };

      prisma.auditExport.create.mockResolvedValue(mockExport);

      // Act
      const response = await request(app)
        .post('/api/v1/audit/logs/export')
        .set('Authorization', `Bearer ${token}`)
        .send(exportRequest)
        .expect(202);

      // Assert
      expect(response.body).toMatchObject({
        export_id: 'export-123',
        status: 'PROCESSING',
        format: 'csv',
        estimated_records: 1500,
        status_url: '/api/v1/audit/exports/export-123/status'
      });
    });

    it('deve rejeitar usuario sem permissao AUDIT_EXPORT', async () => {
      // Arrange
      const token = generateToken({ permissions: ['AUDIT_READ'] });

      // Act
      const response = await request(app)
        .post('/api/v1/audit/logs/export')
        .set('Authorization', `Bearer ${token}`)
        .send({ format: 'csv' })
        .expect(403);

      // Assert
      expect(response.body.error).toMatchObject({
        code: 'FORBIDDEN',
        required_permission: 'AUDIT_EXPORT'
      });
    });

    it('deve rejeitar exportacao acima do limite', async () => {
      // Arrange
      const token = generateToken({ permissions: ['AUDIT_EXPORT'] });

      prisma.auditLog.count.mockResolvedValue(150000);

      // Act
      const response = await request(app)
        .post('/api/v1/audit/logs/export')
        .set('Authorization', `Bearer ${token}`)
        .send({
          format: 'csv',
          filters: {
            date_from: '2020-01-01',
            date_to: '2025-12-01'
          }
        })
        .expect(400);

      // Assert
      expect(response.body.error).toMatchObject({
        code: 'EXPORT_LIMIT_EXCEEDED',
        limit: 100000,
        estimated: 150000
      });
    });

    it('deve criar exportacao JSON com changes', async () => {
      // Arrange
      const token = generateToken({ permissions: ['AUDIT_EXPORT'] });

      const mockExport = {
        id: 'export-456',
        status: 'PROCESSING',
        format: 'json'
      };

      prisma.auditExport.create.mockResolvedValue(mockExport);

      // Act
      const response = await request(app)
        .post('/api/v1/audit/logs/export')
        .set('Authorization', `Bearer ${token}`)
        .send({
          format: 'json',
          fields: ['*'],
          include_changes: true
        })
        .expect(202);

      // Assert
      expect(response.body.export_id).toBe('export-456');

      const createCall = prisma.auditExport.create.mock.calls[0][0].data;
      expect(createCall.includeChanges).toBe(true);
    });
  });

  describe('GET /api/v1/audit/exports/:id/status', () => {
    it('deve retornar status de exportacao completa', async () => {
      // Arrange
      const token = generateToken({ permissions: ['AUDIT_EXPORT'] });
      const exportId = 'export-123';

      const mockExport = {
        id: exportId,
        status: 'COMPLETED',
        format: 'csv',
        totalRecords: 1500,
        fileSizeBytes: 245000,
        createdAt: new Date('2025-12-01T10:00:00Z'),
        completedAt: new Date('2025-12-01T10:00:30Z'),
        expiresAt: new Date('2025-12-02T10:00:00Z')
      };

      prisma.auditExport.findUnique.mockResolvedValue(mockExport);

      // Act
      const response = await request(app)
        .get(`/api/v1/audit/exports/${exportId}/status`)
        .set('Authorization', `Bearer ${token}`)
        .expect(200);

      // Assert
      expect(response.body).toMatchObject({
        export_id: exportId,
        status: 'COMPLETED',
        format: 'csv',
        total_records: 1500,
        file_size_bytes: 245000,
        download_url: `/api/v1/audit/exports/${exportId}/download`
      });
    });
  });

  describe('GET /api/v1/audit/exports/:id/download', () => {
    it('deve fazer download de arquivo CSV', async () => {
      // Arrange
      const token = generateToken({ permissions: ['AUDIT_EXPORT'] });
      const exportId = 'export-123';

      const mockExport = {
        id: exportId,
        status: 'COMPLETED',
        format: 'csv',
        filePath: '/exports/logs-export-123.csv'
      };

      prisma.auditExport.findUnique.mockResolvedValue(mockExport);

      // Act
      const response = await request(app)
        .get(`/api/v1/audit/exports/${exportId}/download`)
        .set('Authorization', `Bearer ${token}`)
        .expect(200);

      // Assert
      expect(response.headers['content-type']).toBe('text/csv');
      expect(response.headers['content-disposition']).toContain('attachment');
      expect(response.headers['content-disposition']).toContain('.csv');
    });

    it('deve rejeitar download de exportacao expirada', async () => {
      // Arrange
      const token = generateToken({ permissions: ['AUDIT_EXPORT'] });

      const mockExport = {
        id: 'export-123',
        status: 'COMPLETED',
        expiresAt: new Date('2025-11-01T00:00:00Z') // Expirada
      };

      prisma.auditExport.findUnique.mockResolvedValue(mockExport);

      // Act
      const response = await request(app)
        .get('/api/v1/audit/exports/export-123/download')
        .set('Authorization', `Bearer ${token}`)
        .expect(410);

      // Assert
      expect(response.body.error.code).toBe('EXPORT_EXPIRED');
    });
  });
});
```

---

### TC-BACK-007: Historico de Recurso

**Cenario:** CN-BACK-034 a CN-BACK-037
**Prioridade:** Alta

```typescript
describe('TC-BACK-007: Historico de Recurso', () => {
  it('deve retornar historico completo do recurso', async () => {
    // Arrange
    const token = generateToken({ permissions: ['AUDIT_READ'] });
    const resourceType = 'livro';
    const resourceId = 'livro-123';

    const mockHistory = [
      {
        id: 'log-1',
        timestamp: new Date('2025-11-01T09:00:00Z'),
        action: 'CREATE',
        userName: 'Admin',
        oldValues: null,
        newValues: {
          nome: 'Livro de Notas 1',
          status: 'ABERTO'
        }
      },
      {
        id: 'log-2',
        timestamp: new Date('2025-11-15T14:30:00Z'),
        action: 'UPDATE',
        userName: 'Maria',
        oldValues: { nome: 'Livro de Notas 1' },
        newValues: { nome: 'Livro de Notas 001' }
      },
      {
        id: 'log-3',
        timestamp: new Date('2025-12-01T10:00:00Z'),
        action: 'UPDATE',
        userName: 'Joao',
        oldValues: { status: 'ABERTO', folhas_usadas: 150 },
        newValues: { status: 'ENCERRADO', folhas_usadas: 200 }
      }
    ];

    prisma.auditLog.findMany.mockResolvedValue(mockHistory);

    // Act
    const response = await request(app)
      .get(`/api/v1/audit/logs/resource/${resourceType}/${resourceId}/history`)
      .set('Authorization', `Bearer ${token}`)
      .expect(200);

    // Assert
    expect(response.body).toMatchObject({
      resource: {
        type: 'livro',
        id: 'livro-123'
      },
      history: expect.arrayContaining([
        expect.objectContaining({
          action: 'CREATE',
          user_name: 'Admin'
        }),
        expect.objectContaining({
          action: 'UPDATE',
          user_name: 'Maria'
        })
      ]),
      total_changes: 3
    });

    // Verificar ordenacao cronologica (ASC)
    expect(response.body.history[0].timestamp).toBeLessThan(
      response.body.history[1].timestamp
    );
  });

  it('deve retornar array vazio para recurso sem historico', async () => {
    // Arrange
    const token = generateToken({ permissions: ['AUDIT_READ'] });
    prisma.auditLog.findMany.mockResolvedValue([]);

    // Act
    const response = await request(app)
      .get('/api/v1/audit/logs/resource/livro/inexistente/history')
      .set('Authorization', `Bearer ${token}`)
      .expect(200);

    // Assert
    expect(response.body).toMatchObject({
      resource: {
        type: 'livro',
        id: 'inexistente'
      },
      history: [],
      total_changes: 0
    });
  });

  it('deve incluir informacao de recurso deletado', async () => {
    // Arrange
    const token = generateToken({ permissions: ['AUDIT_READ'] });

    const mockHistory = [
      {
        id: 'log-1',
        action: 'CREATE',
        timestamp: new Date('2025-11-01T00:00:00Z')
      },
      {
        id: 'log-2',
        action: 'DELETE',
        timestamp: new Date('2025-11-30T15:00:00Z'),
        userName: 'Admin'
      }
    ];

    prisma.auditLog.findMany.mockResolvedValue(mockHistory);

    // Act
    const response = await request(app)
      .get('/api/v1/audit/logs/resource/livro/livro-123/history')
      .set('Authorization', `Bearer ${token}`)
      .expect(200);

    // Assert
    expect(response.body.resource).toMatchObject({
      deleted: true,
      deleted_at: '2025-11-30T15:00:00.000Z'
    });
  });

  it('deve comparar duas versoes do recurso', async () => {
    // Arrange
    const token = generateToken({ permissions: ['AUDIT_READ'] });
    const resourceType = 'livro';
    const resourceId = 'livro-123';

    const mockLog1 = {
      id: 'log-1',
      timestamp: new Date('2025-11-01T00:00:00Z'),
      newValues: {
        nome: 'Livro de Notas 1',
        status: 'ABERTO',
        folhas_usadas: 100
      }
    };

    const mockLog2 = {
      id: 'log-2',
      timestamp: new Date('2025-12-01T00:00:00Z'),
      newValues: {
        nome: 'Livro de Notas 001',
        status: 'ENCERRADO',
        folhas_usadas: 200
      }
    };

    prisma.auditLog.findUnique
      .mockResolvedValueOnce(mockLog1)
      .mockResolvedValueOnce(mockLog2);

    // Act
    const response = await request(app)
      .get(`/api/v1/audit/logs/resource/${resourceType}/${resourceId}/diff`)
      .query({ from_log: 'log-1', to_log: 'log-2' })
      .set('Authorization', `Bearer ${token}`)
      .expect(200);

    // Assert
    expect(response.body).toMatchObject({
      from: {
        log_id: 'log-1',
        values: expect.objectContaining({
          nome: 'Livro de Notas 1'
        })
      },
      to: {
        log_id: 'log-2',
        values: expect.objectContaining({
          nome: 'Livro de Notas 001'
        })
      },
      diff: {
        nome: {
          from: 'Livro de Notas 1',
          to: 'Livro de Notas 001',
          changed: true
        },
        status: {
          from: 'ABERTO',
          to: 'ENCERRADO',
          changed: true
        }
      }
    });
  });
});
```

---

### TC-BACK-008: Filtros Salvos

**Cenario:** CN-BACK-038 a CN-BACK-044
**Prioridade:** Media

```typescript
describe('TC-BACK-008: Filtros Salvos', () => {
  describe('POST /api/v1/audit/saved-filters', () => {
    it('deve salvar novo filtro', async () => {
      // Arrange
      const token = generateToken({
        userId: 'user-123',
        permissions: ['AUDIT_READ']
      });

      const filterRequest = {
        name: 'Erros de Hoje',
        description: 'Logs com status ERROR das ultimas 24h',
        filters: {
          status: 'ERROR',
          date_from: '{{today-24h}}',
          date_to: '{{now}}'
        },
        shared: false,
        color: '#FF0000'
      };

      const mockFilter = {
        id: 'filter-123',
        ...filterRequest,
        ownerId: 'user-123',
        createdAt: new Date('2025-12-01T10:00:00Z')
      };

      prisma.auditSavedFilter.create.mockResolvedValue(mockFilter);

      // Act
      const response = await request(app)
        .post('/api/v1/audit/saved-filters')
        .set('Authorization', `Bearer ${token}`)
        .send(filterRequest)
        .expect(201);

      // Assert
      expect(response.body).toMatchObject({
        id: 'filter-123',
        name: 'Erros de Hoje',
        filters: expect.objectContaining({
          status: 'ERROR'
        }),
        owner_id: 'user-123'
      });
    });

    it('deve rejeitar nome duplicado', async () => {
      // Arrange
      const token = generateToken({
        userId: 'user-123',
        permissions: ['AUDIT_READ']
      });

      prisma.auditSavedFilter.findFirst.mockResolvedValue({
        id: 'existing-filter',
        name: 'Erros de Hoje'
      });

      // Act
      const response = await request(app)
        .post('/api/v1/audit/saved-filters')
        .set('Authorization', `Bearer ${token}`)
        .send({
          name: 'Erros de Hoje',
          filters: {}
        })
        .expect(409);

      // Assert
      expect(response.body.error.code).toBe('DUPLICATE_FILTER_NAME');
    });
  });

  describe('GET /api/v1/audit/saved-filters', () => {
    it('deve listar filtros do usuario e compartilhados', async () => {
      // Arrange
      const token = generateToken({
        userId: 'user-123',
        permissions: ['AUDIT_READ']
      });

      const mockFilters = [
        {
          id: 'filter-1',
          name: 'Meus Erros',
          ownerId: 'user-123',
          shared: false
        },
        {
          id: 'filter-2',
          name: 'Alteracoes Criticas',
          ownerId: 'admin-456',
          shared: true,
          ownerEmail: 'admin@email.com'
        }
      ];

      prisma.auditSavedFilter.findMany.mockResolvedValue(mockFilters);

      // Act
      const response = await request(app)
        .get('/api/v1/audit/saved-filters')
        .set('Authorization', `Bearer ${token}`)
        .expect(200);

      // Assert
      expect(response.body.data).toHaveLength(2);
      expect(response.body.data[0]).toMatchObject({
        id: 'filter-1',
        owner: 'current'
      });
      expect(response.body.data[1]).toMatchObject({
        id: 'filter-2',
        owner: 'admin@email.com',
        shared: true
      });
    });
  });

  describe('PUT /api/v1/audit/saved-filters/:id', () => {
    it('deve atualizar filtro proprio', async () => {
      // Arrange
      const token = generateToken({
        userId: 'user-123',
        permissions: ['AUDIT_READ']
      });

      const mockFilter = {
        id: 'filter-123',
        ownerId: 'user-123'
      };

      prisma.auditSavedFilter.findUnique.mockResolvedValue(mockFilter);
      prisma.auditSavedFilter.update.mockResolvedValue({
        ...mockFilter,
        name: 'Erros Recentes'
      });

      // Act
      const response = await request(app)
        .put('/api/v1/audit/saved-filters/filter-123')
        .set('Authorization', `Bearer ${token}`)
        .send({ name: 'Erros Recentes' })
        .expect(200);

      // Assert
      expect(response.body.name).toBe('Erros Recentes');
    });

    it('deve rejeitar atualizacao de filtro de outro usuario', async () => {
      // Arrange
      const token = generateToken({
        userId: 'user-123',
        permissions: ['AUDIT_READ']
      });

      const mockFilter = {
        id: 'filter-123',
        ownerId: 'other-user-456'
      };

      prisma.auditSavedFilter.findUnique.mockResolvedValue(mockFilter);

      // Act
      const response = await request(app)
        .put('/api/v1/audit/saved-filters/filter-123')
        .set('Authorization', `Bearer ${token}`)
        .send({ name: 'Novo Nome' })
        .expect(403);

      // Assert
      expect(response.body.error.code).toBe('FORBIDDEN');
    });
  });

  describe('DELETE /api/v1/audit/saved-filters/:id', () => {
    it('deve deletar filtro proprio', async () => {
      // Arrange
      const token = generateToken({
        userId: 'user-123',
        permissions: ['AUDIT_READ']
      });

      prisma.auditSavedFilter.findUnique.mockResolvedValue({
        id: 'filter-123',
        ownerId: 'user-123'
      });

      prisma.auditSavedFilter.delete.mockResolvedValue({});

      // Act
      await request(app)
        .delete('/api/v1/audit/saved-filters/filter-123')
        .set('Authorization', `Bearer ${token}`)
        .expect(200);

      // Assert
      expect(prisma.auditSavedFilter.delete).toHaveBeenCalledWith({
        where: { id: 'filter-123' }
      });
    });
  });

  describe('PATCH /api/v1/audit/saved-filters/:id/share', () => {
    it('deve compartilhar filtro', async () => {
      // Arrange
      const token = generateToken({
        userId: 'user-123',
        permissions: ['AUDIT_READ']
      });

      prisma.auditSavedFilter.findUnique.mockResolvedValue({
        id: 'filter-123',
        ownerId: 'user-123',
        shared: false
      });

      prisma.auditSavedFilter.update.mockResolvedValue({
        id: 'filter-123',
        shared: true
      });

      // Act
      const response = await request(app)
        .patch('/api/v1/audit/saved-filters/filter-123/share')
        .set('Authorization', `Bearer ${token}`)
        .send({ shared: true })
        .expect(200);

      // Assert
      expect(response.body.shared).toBe(true);
    });
  });
});
```

---

## Helpers de Teste

### Auth Helper

```typescript
// src/__tests__/helpers/auth-helper.ts
import jwt from 'jsonwebtoken';

interface TokenPayload {
  userId?: string;
  permissions: string[];
}

interface TokenOptions {
  expiresIn?: string;
}

export function generateToken(
  payload: TokenPayload,
  options: TokenOptions = { expiresIn: '1h' }
): string {
  const secret = process.env.JWT_SECRET || 'test-secret';

  return jwt.sign(
    {
      user_id: payload.userId || 'test-user',
      permissions: payload.permissions
    },
    secret,
    options
  );
}
```

### Log Factory

```typescript
// src/__tests__/helpers/log-factory.ts
export function createMockLog(overrides = {}) {
  return {
    id: 'log-' + Math.random(),
    timestamp: new Date(),
    userId: 'user-123',
    userName: 'Test User',
    action: 'UPDATE',
    resourceType: 'livro',
    resourceId: 'resource-123',
    status: 'SUCCESS',
    ipAddress: '192.168.1.100',
    ...overrides
  };
}

export function createMockLogs(count: number, overrides = {}) {
  return Array.from({ length: count }, (_, i) =>
    createMockLog({ id: `log-${i}`, ...overrides })
  );
}
```

---

## Scripts Package.json

```json
{
  "scripts": {
    "test": "jest",
    "test:watch": "jest --watch",
    "test:coverage": "jest --coverage",
    "test:ci": "jest --ci --coverage --maxWorkers=2",
    "test:backend": "jest src/__tests__/audit-logs"
  }
}
```

---

## Cobertura de Testes

### Meta de Cobertura

| Tipo | Meta |
|------|------|
| Lines | 80% |
| Functions | 80% |
| Branches | 80% |
| Statements | 80% |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial - Test Cases Backend |
