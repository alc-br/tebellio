# Test Cases - RF050 Backend

**Versão:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF050 - Trilha de Auditoria Completa
**Framework:** Jest + Supertest + TypeORM
**Status:** Em Desenvolvimento

---

## Configuração do Ambiente de Testes

### Setup Global

```typescript
// tests/setup.ts
import { DataSource } from 'typeorm';
import { Redis } from 'ioredis';

let dataSource: DataSource;
let redis: Redis;

beforeAll(async () => {
  // Inicializar banco de testes
  dataSource = new DataSource({
    type: 'postgres',
    host: 'localhost',
    port: 5433,
    database: 'ged_test',
    username: 'test',
    password: 'test',
    entities: ['src/entities/**/*.ts'],
    synchronize: true,
    dropSchema: true,
  });

  await dataSource.initialize();

  // Inicializar Redis de testes
  redis = new Redis({
    host: 'localhost',
    port: 6380,
    db: 1,
  });
});

afterAll(async () => {
  await dataSource.destroy();
  await redis.quit();
});

beforeEach(async () => {
  // Limpar tabelas
  await dataSource.query('TRUNCATE TABLE audit_logs CASCADE');
  await redis.flushdb();
});

export { dataSource, redis };
```

### Helpers de Teste

```typescript
// tests/helpers/audit.helper.ts
import { AuditLog } from '@/entities/AuditLog';
import { dataSource } from '../setup';

export async function createTestAuditLog(
  overrides: Partial<AuditLog> = {}
): Promise<AuditLog> {
  const repo = dataSource.getRepository(AuditLog);

  const log = repo.create({
    tenant_id: '123e4567-e89b-12d3-a456-426614174000',
    user_id: '789e4567-e89b-12d3-a456-426614174111',
    action: 'CREATE',
    resource_type: 'livro',
    resource_id: '550e8400-e29b-41d4-a716-446655440000',
    status: 'SUCCESS',
    ip_address: '192.168.1.100',
    user_agent: 'Test Agent',
    ...overrides,
  });

  // Calcular hash antes de salvar
  log.hash = await calculateHash(log);

  return repo.save(log);
}

export async function createTestAuditChain(
  count: number
): Promise<AuditLog[]> {
  const logs: AuditLog[] = [];

  for (let i = 0; i < count; i++) {
    const previousHash = i > 0 ? logs[i - 1].hash : 'genesis';

    const log = await createTestAuditLog({
      previous_hash: previousHash,
      action: i % 2 === 0 ? 'CREATE' : 'UPDATE',
    });

    logs.push(log);
  }

  return logs;
}

export async function calculateHash(log: Partial<AuditLog>): Promise<string> {
  const crypto = await import('crypto');

  const data = {
    tenant_id: log.tenant_id,
    user_id: log.user_id,
    action: log.action,
    resource_type: log.resource_type,
    resource_id: log.resource_id,
    old_values: log.old_values,
    new_values: log.new_values,
    timestamp: log.timestamp,
  };

  const content = JSON.stringify(data, Object.keys(data).sort());
  return crypto.createHash('sha256').update(content).digest('hex');
}
```

---

## TC-BE-001: Registrar Evento de Auditoria Simples

```typescript
// tests/audit/create-audit-log.test.ts
import { describe, it, expect } from '@jest/globals';
import request from 'supertest';
import { app } from '@/app';
import { dataSource } from '../setup';
import { AuditLog } from '@/entities/AuditLog';

describe('POST /api/audit-logs', () => {
  it('deve criar um log de auditoria com campos mínimos', async () => {
    const payload = {
      tenant_id: '123e4567-e89b-12d3-a456-426614174000',
      user_id: '789e4567-e89b-12d3-a456-426614174111',
      action: 'CREATE',
      resource_type: 'livro',
      resource_id: '550e8400-e29b-41d4-a716-446655440000',
    };

    const response = await request(app)
      .post('/api/audit-logs')
      .send(payload)
      .expect(201);

    // Verificar resposta
    expect(response.body).toMatchObject({
      id: expect.any(String),
      timestamp: expect.any(String),
      tenant_id: payload.tenant_id,
      user_id: payload.user_id,
      action: payload.action,
      resource_type: payload.resource_type,
      resource_id: payload.resource_id,
      status: 'SUCCESS',
      hash: expect.stringMatching(/^[a-f0-9]{64}$/),
    });

    // Verificar se foi salvo no banco
    const repo = dataSource.getRepository(AuditLog);
    const saved = await repo.findOne({ where: { id: response.body.id } });

    expect(saved).toBeDefined();
    expect(saved!.hash).toBe(response.body.hash);
  });

  it('deve gerar timestamp em UTC', async () => {
    const payload = {
      tenant_id: '123e4567-e89b-12d3-a456-426614174000',
      user_id: '789e4567-e89b-12d3-a456-426614174111',
      action: 'CREATE',
      resource_type: 'livro',
      resource_id: '550e8400-e29b-41d4-a716-446655440000',
    };

    const beforeRequest = new Date();
    const response = await request(app)
      .post('/api/audit-logs')
      .send(payload)
      .expect(201);
    const afterRequest = new Date();

    const timestamp = new Date(response.body.timestamp);

    expect(timestamp).toBeInstanceOf(Date);
    expect(timestamp.getTime()).toBeGreaterThanOrEqual(beforeRequest.getTime());
    expect(timestamp.getTime()).toBeLessThanOrEqual(afterRequest.getTime());
    expect(timestamp.toISOString()).toContain('Z'); // UTC
  });

  it('deve calcular hash corretamente', async () => {
    const payload = {
      tenant_id: '123e4567-e89b-12d3-a456-426614174000',
      user_id: '789e4567-e89b-12d3-a456-426614174111',
      action: 'CREATE',
      resource_type: 'livro',
      resource_id: '550e8400-e29b-41d4-a716-446655440000',
    };

    const response = await request(app)
      .post('/api/audit-logs')
      .send(payload)
      .expect(201);

    const log = response.body;

    // Recalcular hash
    const crypto = await import('crypto');
    const data = {
      action: log.action,
      new_values: log.new_values,
      old_values: log.old_values,
      resource_id: log.resource_id,
      resource_type: log.resource_type,
      tenant_id: log.tenant_id,
      timestamp: log.timestamp,
      user_id: log.user_id,
    };

    const content = JSON.stringify(data, Object.keys(data).sort());
    const calculatedHash = crypto
      .createHash('sha256')
      .update(content)
      .digest('hex');

    expect(log.hash).toBe(calculatedHash);
  });
});
```

---

## TC-BE-002: Registrar Evento com Todos os Campos

```typescript
// tests/audit/create-full-audit-log.test.ts
import { describe, it, expect } from '@jest/globals';
import request from 'supertest';
import { app } from '@/app';

describe('POST /api/audit-logs - Campos Completos', () => {
  it('deve criar log com todos os campos opcionais', async () => {
    const payload = {
      tenant_id: '123e4567-e89b-12d3-a456-426614174000',
      user_id: '789e4567-e89b-12d3-a456-426614174111',
      session_id: '999e4567-e89b-12d3-a456-426614174222',
      action: 'UPDATE',
      resource_type: 'ato',
      resource_id: '550e8400-e29b-41d4-a716-446655440000',
      old_values: { status: 'RASCUNHO', numero: 1 },
      new_values: { status: 'PUBLICADO', numero: 1 },
      ip_address: '192.168.1.100',
      user_agent: 'Mozilla/5.0',
      request_id: 'req-12345',
      duration_ms: 156,
    };

    const response = await request(app)
      .post('/api/audit-logs')
      .send(payload)
      .expect(201);

    expect(response.body).toMatchObject({
      ...payload,
      id: expect.any(String),
      timestamp: expect.any(String),
      status: 'SUCCESS',
      hash: expect.any(String),
      previous_hash: expect.any(String),
    });

    // Verificar que JSONB foi salvo corretamente
    expect(response.body.old_values).toEqual(payload.old_values);
    expect(response.body.new_values).toEqual(payload.new_values);
  });

  it('deve vincular ao log anterior via hash chain', async () => {
    // Criar primeiro log
    const firstResponse = await request(app)
      .post('/api/audit-logs')
      .send({
        tenant_id: '123e4567-e89b-12d3-a456-426614174000',
        user_id: '789e4567-e89b-12d3-a456-426614174111',
        action: 'CREATE',
        resource_type: 'livro',
        resource_id: '550e8400-e29b-41d4-a716-446655440001',
      })
      .expect(201);

    // Criar segundo log
    const secondResponse = await request(app)
      .post('/api/audit-logs')
      .send({
        tenant_id: '123e4567-e89b-12d3-a456-426614174000',
        user_id: '789e4567-e89b-12d3-a456-426614174111',
        action: 'UPDATE',
        resource_type: 'livro',
        resource_id: '550e8400-e29b-41d4-a716-446655440002',
      })
      .expect(201);

    // Verificar que previous_hash do segundo = hash do primeiro
    expect(secondResponse.body.previous_hash).toBe(firstResponse.body.hash);
  });
});
```

---

## TC-BE-003: Validar Campos Obrigatórios

```typescript
// tests/audit/validation.test.ts
import { describe, it, expect } from '@jest/globals';
import request from 'supertest';
import { app } from '@/app';

describe('POST /api/audit-logs - Validação', () => {
  it('deve rejeitar se tenant_id ausente', async () => {
    const payload = {
      user_id: '789e4567-e89b-12d3-a456-426614174111',
      action: 'CREATE',
      resource_type: 'livro',
    };

    const response = await request(app)
      .post('/api/audit-logs')
      .send(payload)
      .expect(400);

    expect(response.body).toMatchObject({
      error: 'Validation Error',
      message: expect.stringContaining('tenant_id'),
    });
  });

  it('deve rejeitar se user_id ausente', async () => {
    const payload = {
      tenant_id: '123e4567-e89b-12d3-a456-426614174000',
      action: 'CREATE',
      resource_type: 'livro',
    };

    const response = await request(app)
      .post('/api/audit-logs')
      .send(payload)
      .expect(400);

    expect(response.body.message).toContain('user_id');
  });

  it('deve rejeitar se action ausente', async () => {
    const payload = {
      tenant_id: '123e4567-e89b-12d3-a456-426614174000',
      user_id: '789e4567-e89b-12d3-a456-426614174111',
      resource_type: 'livro',
    };

    const response = await request(app)
      .post('/api/audit-logs')
      .send(payload)
      .expect(400);

    expect(response.body.message).toContain('action');
  });

  it('deve rejeitar action inválida', async () => {
    const payload = {
      tenant_id: '123e4567-e89b-12d3-a456-426614174000',
      user_id: '789e4567-e89b-12d3-a456-426614174111',
      action: 'INVALID_ACTION',
      resource_type: 'livro',
    };

    const response = await request(app)
      .post('/api/audit-logs')
      .send(payload)
      .expect(400);

    expect(response.body.message).toMatch(
      /action inválida|invalid action/i
    );
  });

  it('deve aceitar todas as actions válidas', async () => {
    const validActions = [
      'CREATE',
      'READ',
      'UPDATE',
      'DELETE',
      'LOGIN',
      'LOGOUT',
      'LOGIN_FAILED',
      'ACCESS_DENIED',
    ];

    for (const action of validActions) {
      const response = await request(app)
        .post('/api/audit-logs')
        .send({
          tenant_id: '123e4567-e89b-12d3-a456-426614174000',
          user_id: '789e4567-e89b-12d3-a456-426614174111',
          action,
          resource_type: 'livro',
          resource_id: '550e8400-e29b-41d4-a716-446655440000',
        })
        .expect(201);

      expect(response.body.action).toBe(action);
    }
  });
});
```

---

## TC-BE-004: Registrar Evento de Login Bem-Sucedido

```typescript
// tests/audit/login-audit.test.ts
import { describe, it, expect } from '@jest/globals';
import request from 'supertest';
import { app } from '@/app';
import { dataSource } from '../setup';
import { AuditLog } from '@/entities/AuditLog';

describe('Auditoria de Login', () => {
  it('deve registrar login bem-sucedido', async () => {
    // Simular login
    const loginResponse = await request(app)
      .post('/api/auth/login')
      .send({
        email: 'user@example.com',
        password: 'senha123',
      })
      .expect(200);

    expect(loginResponse.body).toMatchObject({
      token: expect.any(String),
      user: expect.objectContaining({
        id: expect.any(String),
        email: 'user@example.com',
      }),
    });

    // Verificar que log de auditoria foi criado
    const repo = dataSource.getRepository(AuditLog);
    const auditLog = await repo.findOne({
      where: {
        action: 'LOGIN_SUCCESS',
        user_id: loginResponse.body.user.id,
      },
    });

    expect(auditLog).toBeDefined();
    expect(auditLog!.status).toBe('SUCCESS');
    expect(auditLog!.session_id).toBeDefined();
    expect(auditLog!.ip_address).toBeDefined();
    expect(auditLog!.user_agent).toBeDefined();

    // Verificar new_values
    const newValues = auditLog!.new_values as any;
    expect(newValues).toMatchObject({
      auth_method: 'password',
      device_type: expect.any(String),
    });
  });

  it('deve capturar IP e user-agent do login', async () => {
    const loginResponse = await request(app)
      .post('/api/auth/login')
      .set('User-Agent', 'Mozilla/5.0 (Windows NT 10.0)')
      .set('X-Forwarded-For', '203.0.113.42')
      .send({
        email: 'user@example.com',
        password: 'senha123',
      })
      .expect(200);

    const repo = dataSource.getRepository(AuditLog);
    const auditLog = await repo.findOne({
      where: {
        action: 'LOGIN_SUCCESS',
        user_id: loginResponse.body.user.id,
      },
    });

    expect(auditLog!.ip_address).toBe('203.0.113.42');
    expect(auditLog!.user_agent).toContain('Mozilla/5.0');
    expect(auditLog!.user_agent).toContain('Windows NT 10.0');
  });
});
```

---

## TC-BE-005: Registrar Evento de Login Falho

```typescript
// tests/audit/login-failed-audit.test.ts
import { describe, it, expect } from '@jest/globals';
import request from 'supertest';
import { app } from '@/app';
import { dataSource } from '../setup';
import { AuditLog } from '@/entities/AuditLog';

describe('Auditoria de Login Falho', () => {
  it('deve registrar falha de login com senha incorreta', async () => {
    await request(app)
      .post('/api/auth/login')
      .send({
        email: 'user@example.com',
        password: 'senha_errada',
      })
      .expect(401);

    const repo = dataSource.getRepository(AuditLog);
    const auditLog = await repo.findOne({
      where: {
        action: 'LOGIN_FAILED',
      },
      order: { timestamp: 'DESC' },
    });

    expect(auditLog).toBeDefined();
    expect(auditLog!.status).toBe('ERROR');
    expect(auditLog!.error_message).toContain('Credenciais inválidas');

    const newValues = auditLog!.new_values as any;
    expect(newValues.failure_reason).toBe('invalid_password');
    expect(newValues.attempt_count).toBeGreaterThan(0);
  });

  it('deve registrar tentativa com usuário inexistente', async () => {
    await request(app)
      .post('/api/auth/login')
      .send({
        email: 'naoexiste@example.com',
        password: 'senha123',
      })
      .expect(401);

    const repo = dataSource.getRepository(AuditLog);
    const auditLog = await repo.findOne({
      where: {
        action: 'LOGIN_FAILED',
      },
      order: { timestamp: 'DESC' },
    });

    const newValues = auditLog!.new_values as any;
    expect(newValues.failure_reason).toBe('user_not_found');
    expect(newValues.email_attempted).toBe('naoexiste@example.com');
  });

  it('deve bloquear conta após 5 tentativas falhas', async () => {
    const email = 'blocked@example.com';

    // 5 tentativas falhas
    for (let i = 0; i < 5; i++) {
      await request(app)
        .post('/api/auth/login')
        .send({
          email,
          password: 'senha_errada',
        })
        .expect(401);
    }

    // 6ª tentativa deve retornar conta bloqueada
    const response = await request(app)
      .post('/api/auth/login')
      .send({
        email,
        password: 'senha_correta',
      })
      .expect(403);

    expect(response.body.message).toContain('bloqueada');

    const repo = dataSource.getRepository(AuditLog);
    const auditLog = await repo.findOne({
      where: {
        action: 'LOGIN_FAILED',
        status: 'DENIED',
      },
      order: { timestamp: 'DESC' },
    });

    const newValues = auditLog!.new_values as any;
    expect(newValues.failure_reason).toBe('account_blocked');
    expect(newValues.blocked_until).toBeDefined();
  });
});
```

---

## TC-BE-007: Registrar Alteração de Dados (UPDATE)

```typescript
// tests/audit/update-audit.test.ts
import { describe, it, expect, beforeEach } from '@jest/globals';
import request from 'supertest';
import { app } from '@/app';
import { dataSource } from '../setup';
import { AuditLog } from '@/entities/AuditLog';
import { Livro } from '@/entities/Livro';

describe('Auditoria de Alterações', () => {
  let livroId: string;
  let authToken: string;

  beforeEach(async () => {
    // Criar livro de teste
    const livroRepo = dataSource.getRepository(Livro);
    const livro = livroRepo.create({
      nome: 'Livro de Notas 1',
      numero: 1,
      status: 'ABERTO',
      data_abertura: new Date('2025-01-01'),
      tenant_id: '123e4567-e89b-12d3-a456-426614174000',
    });
    const saved = await livroRepo.save(livro);
    livroId = saved.id;

    // Fazer login para obter token
    const loginRes = await request(app)
      .post('/api/auth/login')
      .send({
        email: 'user@example.com',
        password: 'senha123',
      });
    authToken = loginRes.body.token;
  });

  it('deve registrar UPDATE com old_values e new_values', async () => {
    const updates = {
      nome: 'Livro de Notas 001',
      status: 'ENCERRADO',
      data_encerramento: '2025-12-01',
    };

    await request(app)
      .put(`/api/livros/${livroId}`)
      .set('Authorization', `Bearer ${authToken}`)
      .send(updates)
      .expect(200);

    // Verificar log de auditoria
    const repo = dataSource.getRepository(AuditLog);
    const auditLog = await repo.findOne({
      where: {
        action: 'UPDATE',
        resource_type: 'livro',
        resource_id: livroId,
      },
    });

    expect(auditLog).toBeDefined();
    expect(auditLog!.old_values).toMatchObject({
      nome: 'Livro de Notas 1',
      status: 'ABERTO',
      data_encerramento: null,
    });
    expect(auditLog!.new_values).toMatchObject({
      nome: 'Livro de Notas 001',
      status: 'ENCERRADO',
      data_encerramento: '2025-12-01',
    });
  });

  it('deve registrar apenas campos alterados', async () => {
    const updates = {
      status: 'ENCERRADO',
    };

    await request(app)
      .put(`/api/livros/${livroId}`)
      .set('Authorization', `Bearer ${authToken}`)
      .send(updates)
      .expect(200);

    const repo = dataSource.getRepository(AuditLog);
    const auditLog = await repo.findOne({
      where: {
        action: 'UPDATE',
        resource_type: 'livro',
        resource_id: livroId,
      },
    });

    const oldValues = auditLog!.old_values as any;
    const newValues = auditLog!.new_values as any;

    // Apenas status deve estar no diff
    expect(Object.keys(oldValues)).toContain('status');
    expect(Object.keys(newValues)).toContain('status');

    // Nome não deve aparecer (não foi alterado)
    expect(oldValues.nome).toBeUndefined();
    expect(newValues.nome).toBeUndefined();
  });

  it('deve salvar alteração e log em mesma transação', async () => {
    // Simular erro durante save do log
    const repo = dataSource.getRepository(AuditLog);
    const originalSave = repo.save;

    jest.spyOn(repo, 'save').mockImplementationOnce(() => {
      throw new Error('Falha ao salvar log');
    });

    await request(app)
      .put(`/api/livros/${livroId}`)
      .set('Authorization', `Bearer ${authToken}`)
      .send({ status: 'ENCERRADO' })
      .expect(500);

    // Verificar que alteração também foi revertida
    const livroRepo = dataSource.getRepository(Livro);
    const livro = await livroRepo.findOne({ where: { id: livroId } });

    expect(livro!.status).toBe('ABERTO'); // Status original

    // Restaurar mock
    repo.save = originalSave;
  });
});
```

---

## TC-BE-009: Mascarar Campos Sensíveis

```typescript
// tests/audit/mask-sensitive-data.test.ts
import { describe, it, expect } from '@jest/globals';
import { maskSensitiveFields } from '@/services/audit/mask-sensitive';

describe('Mascaramento de Dados Sensíveis', () => {
  it('deve mascarar senha completamente', () => {
    const data = {
      password: 'senha123',
      password_hash: '$2b$10$abc...',
      email: 'user@example.com',
    };

    const masked = maskSensitiveFields(data);

    expect(masked.password).toBe('***MASKED***');
    expect(masked.password_hash).toBe('***MASKED***');
    expect(masked.email).toBe('user@example.com'); // Não sensível
  });

  it('deve mascarar parcialmente CPF', () => {
    const data = {
      cpf: '123.456.789-00',
      nome: 'João Silva',
    };

    const masked = maskSensitiveFields(data);

    expect(masked.cpf).toBe('***.***.789-00');
    expect(masked.nome).toBe('João Silva');
  });

  it('deve mascarar dados bancários completamente', () => {
    const data = {
      conta_bancaria: '12345-6',
      agencia: '1234',
      banco: '001',
    };

    const masked = maskSensitiveFields(data);

    expect(masked.conta_bancaria).toBe('***MASKED***');
    expect(masked.agencia).toBe('***MASKED***');
    expect(masked.banco).toBe('001'); // Código do banco não é sensível
  });

  it('deve mascarar campos sensíveis em objetos aninhados', () => {
    const data = {
      user: {
        nome: 'João',
        cpf: '123.456.789-00',
        endereco: {
          rua: 'Rua A',
          numero: '123',
        },
      },
      payment: {
        conta_bancaria: '12345-6',
      },
    };

    const masked = maskSensitiveFields(data);

    expect(masked.user.cpf).toBe('***.***.789-00');
    expect(masked.payment.conta_bancaria).toBe('***MASKED***');
    expect(masked.user.nome).toBe('João');
    expect(masked.user.endereco.rua).toBe('Rua A');
  });

  it('deve preservar valores null e undefined', () => {
    const data = {
      cpf: null,
      password: undefined,
      email: 'test@example.com',
    };

    const masked = maskSensitiveFields(data);

    expect(masked.cpf).toBeNull();
    expect(masked.password).toBeUndefined();
  });
});
```

---

## TC-BE-012: Bloquear UPDATE em Logs

```typescript
// tests/audit/immutability.test.ts
import { describe, it, expect } from '@jest/globals';
import { dataSource } from '../setup';
import { createTestAuditLog } from '../helpers/audit.helper';

describe('Imutabilidade de Logs', () => {
  it('deve bloquear UPDATE direto no banco', async () => {
    const log = await createTestAuditLog();

    // Tentar UPDATE via query
    await expect(
      dataSource.query(
        `UPDATE audit_logs SET action = 'MODIFIED' WHERE id = $1`,
        [log.id]
      )
    ).rejects.toThrow(/não permitida|not allowed|immutable/i);
  });

  it('deve bloquear UPDATE via ORM', async () => {
    const repo = dataSource.getRepository(AuditLog);
    const log = await createTestAuditLog();

    log.action = 'MODIFIED' as any;

    await expect(repo.save(log)).rejects.toThrow();
  });

  it('deve registrar tentativa de alteração', async () => {
    const log = await createTestAuditLog();

    try {
      await dataSource.query(
        `UPDATE audit_logs SET action = 'MODIFIED' WHERE id = $1`,
        [log.id]
      );
    } catch (error) {
      // Esperado
    }

    // Verificar se tentativa foi registrada em log de segurança
    const securityLogs = await dataSource.query(
      `SELECT * FROM security_events WHERE event_type = 'TAMPERING_ATTEMPT'`
    );

    expect(securityLogs.length).toBeGreaterThan(0);
  });
});
```

---

## TC-BE-013: Bloquear DELETE em Logs

```typescript
// tests/audit/prevent-delete.test.ts
import { describe, it, expect } from '@jest/globals';
import { dataSource } from '../setup';
import { createTestAuditLog } from '../helpers/audit.helper';
import { AuditLog } from '@/entities/AuditLog';

describe('Prevenir Exclusão de Logs', () => {
  it('deve bloquear DELETE direto no banco', async () => {
    const log = await createTestAuditLog();

    await expect(
      dataSource.query(`DELETE FROM audit_logs WHERE id = $1`, [log.id])
    ).rejects.toThrow(/não permitida|not allowed|cannot delete/i);
  });

  it('deve bloquear DELETE via ORM', async () => {
    const repo = dataSource.getRepository(AuditLog);
    const log = await createTestAuditLog();

    await expect(repo.remove(log)).rejects.toThrow();
  });

  it('deve bloquear TRUNCATE', async () => {
    await createTestAuditLog();

    await expect(
      dataSource.query(`TRUNCATE audit_logs`)
    ).rejects.toThrow();
  });

  it('deve preservar logs mesmo com DELETE em cascata', async () => {
    const log = await createTestAuditLog({
      tenant_id: '123e4567-e89b-12d3-a456-426614174000',
    });

    // Tentar deletar tenant (que tem FK para audit_logs)
    await dataSource.query(
      `DELETE FROM tenants WHERE id = $1`,
      ['123e4567-e89b-12d3-a456-426614174000']
    );

    // Log deve continuar existindo
    const repo = dataSource.getRepository(AuditLog);
    const stillExists = await repo.findOne({ where: { id: log.id } });

    expect(stillExists).toBeDefined();
  });
});
```

---

## TC-BE-011: Validar Hash Chain

```typescript
// tests/audit/hash-chain.test.ts
import { describe, it, expect } from '@jest/globals';
import { createTestAuditChain } from '../helpers/audit.helper';
import { verifyHashChain } from '@/services/audit/integrity';

describe('Hash Chain Validation', () => {
  it('deve validar chain correta', async () => {
    const logs = await createTestAuditChain(10);

    const result = await verifyHashChain(logs);

    expect(result.valid).toBe(true);
    expect(result.logs_verified).toBe(10);
    expect(result.broken_links).toHaveLength(0);
  });

  it('deve detectar quebra na chain', async () => {
    const logs = await createTestAuditChain(10);

    // Quebrar chain alterando previous_hash do log 5
    logs[5].previous_hash = 'invalid-hash';

    const result = await verifyHashChain(logs);

    expect(result.valid).toBe(false);
    expect(result.broken_links).toHaveLength(1);
    expect(result.broken_links[0]).toMatchObject({
      log_id: logs[5].id,
      position: 5,
      issue: 'chain_broken',
    });
  });

  it('deve detectar hash adulterado', async () => {
    const logs = await createTestAuditChain(10);

    // Adulterar hash do log 3
    logs[3].hash = 'tampered-hash';

    const result = await verifyHashChain(logs);

    expect(result.valid).toBe(false);
    expect(result.broken_links[0].issue).toBe('hash_mismatch');
  });

  it('deve validar que primeiro log referencia genesis', async () => {
    const logs = await createTestAuditChain(5);

    expect(logs[0].previous_hash).toBe('genesis');
  });
});
```

---

## TC-BE-026: Verificar Integridade de Log Individual

```typescript
// tests/audit/verify-integrity.test.ts
import { describe, it, expect } from '@jest/globals';
import request from 'supertest';
import { app } from '@/app';
import { createTestAuditLog, calculateHash } from '../helpers/audit.helper';
import { dataSource } from '../setup';
import { AuditLog } from '@/entities/AuditLog';

describe('POST /api/audit-logs/:id/verify-integrity', () => {
  it('deve validar log íntegro', async () => {
    const log = await createTestAuditLog();

    const response = await request(app)
      .post(`/api/audit-logs/${log.id}/verify-integrity`)
      .expect(200);

    expect(response.body).toMatchObject({
      log_id: log.id,
      integrity: 'VALID',
      match: true,
      stored_hash: log.hash,
      calculated_hash: log.hash,
    });
  });

  it('deve detectar log adulterado', async () => {
    const log = await createTestAuditLog();

    // Adulterar log diretamente no banco (simulando SQL injection)
    // NOTA: Isso só é possível em ambiente de teste sem triggers
    await dataSource.query(
      `UPDATE audit_logs SET hash = 'tampered' WHERE id = $1`,
      [log.id]
    );

    const response = await request(app)
      .post(`/api/audit-logs/${log.id}/verify-integrity`)
      .expect(200);

    expect(response.body).toMatchObject({
      integrity: 'INVALID',
      match: false,
      alert: expect.stringContaining('CRITICAL'),
    });
  });
});
```

---

## TC-BE-020: Consultar Logs por Tenant

```typescript
// tests/audit/query-logs.test.ts
import { describe, it, expect, beforeEach } from '@jest/globals';
import request from 'supertest';
import { app } from '@/app';
import { createTestAuditLog } from '../helpers/audit.helper';

describe('GET /api/audit-logs - Filtros', () => {
  beforeEach(async () => {
    // Criar logs de múltiplos tenants
    await createTestAuditLog({
      tenant_id: 'tenant-A',
      action: 'CREATE',
    });
    await createTestAuditLog({
      tenant_id: 'tenant-A',
      action: 'UPDATE',
    });
    await createTestAuditLog({
      tenant_id: 'tenant-B',
      action: 'CREATE',
    });
  });

  it('deve filtrar logs por tenant', async () => {
    const response = await request(app)
      .get('/api/audit-logs')
      .query({ tenant_id: 'tenant-A' })
      .expect(200);

    expect(response.body.data).toHaveLength(2);
    expect(response.body.data.every(log => log.tenant_id === 'tenant-A')).toBe(true);
  });

  it('deve paginar resultados', async () => {
    // Criar 25 logs
    for (let i = 0; i < 25; i++) {
      await createTestAuditLog({ tenant_id: 'tenant-A' });
    }

    const response = await request(app)
      .get('/api/audit-logs')
      .query({
        tenant_id: 'tenant-A',
        limit: 20,
        offset: 0,
      })
      .expect(200);

    expect(response.body.data).toHaveLength(20);
    expect(response.body.pagination).toMatchObject({
      total: 27, // 2 + 25
      limit: 20,
      offset: 0,
      pages: 2,
    });
  });
});
```

---

## Resumo de Cobertura de Testes

```typescript
// Jest configuration
export default {
  preset: 'ts-jest',
  testEnvironment: 'node',
  setupFilesAfterEnv: ['<rootDir>/tests/setup.ts'],
  collectCoverageFrom: [
    'src/services/audit/**/*.ts',
    'src/controllers/audit/**/*.ts',
    'src/entities/AuditLog.ts',
  ],
  coverageThreshold: {
    global: {
      branches: 80,
      functions: 80,
      lines: 80,
      statements: 80,
    },
  },
};
```

---

## Scripts de Teste

```json
{
  "scripts": {
    "test": "jest",
    "test:watch": "jest --watch",
    "test:coverage": "jest --coverage",
    "test:audit": "jest tests/audit",
    "test:integration": "jest tests/integration",
    "test:e2e": "jest tests/e2e"
  }
}
```

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Sistema | Criação inicial dos test cases |
