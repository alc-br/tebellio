# Test Cases Backend - RF005

**Versão:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF005 - Gestão de Séries (Acervos)
**Framework:** Jest + Supertest + TypeORM
**Status:** Planejamento

---

## Configuração do Ambiente de Testes

### Dependências

```json
{
  "devDependencies": {
    "@types/jest": "^29.5.0",
    "@types/supertest": "^2.0.12",
    "jest": "^29.5.0",
    "supertest": "^6.3.3",
    "ts-jest": "^29.1.0",
    "typeorm": "^0.3.17",
    "pg": "^8.11.0"
  }
}
```

### Jest Config (`jest.config.js`)

```javascript
module.exports = {
  preset: 'ts-jest',
  testEnvironment: 'node',
  roots: ['<rootDir>/src'],
  testMatch: ['**/__tests__/**/*.test.ts'],
  collectCoverageFrom: [
    'src/**/*.ts',
    '!src/**/*.d.ts',
    '!src/**/__tests__/**'
  ],
  coverageThreshold: {
    global: {
      branches: 80,
      functions: 80,
      lines: 80,
      statements: 80
    }
  },
  setupFilesAfterEnv: ['<rootDir>/src/__tests__/setup.ts']
};
```

### Setup Global (`src/__tests__/setup.ts`)

```typescript
import { DataSource } from 'typeorm';
import { testDataSource } from './test-datasource';

let connection: DataSource;

beforeAll(async () => {
  connection = await testDataSource.initialize();
  await connection.runMigrations();
});

afterAll(async () => {
  await connection.dropDatabase();
  await connection.destroy();
});

afterEach(async () => {
  // Limpar todas as tabelas após cada teste
  const entities = connection.entityMetadatas;
  for (const entity of entities) {
    const repository = connection.getRepository(entity.name);
    await repository.query(`TRUNCATE TABLE "${entity.tableName}" RESTART IDENTITY CASCADE;`);
  }
});

// Mock de autenticação para testes
global.mockAuthToken = (userId: string, permissions: string[] = []) => {
  const jwt = require('jsonwebtoken');
  return jwt.sign(
    {
      userId,
      permissions,
      exp: Math.floor(Date.now() / 1000) + 3600
    },
    process.env.JWT_SECRET || 'test-secret'
  );
};
```

---

## TC-BE01: Listar Séries da Competência

### Cenário: CN-BE01

### Código do Teste

```typescript
import request from 'supertest';
import { app } from '../../app';
import { createTestCompetencia, createTestSerie, createTestUser } from '../helpers/factories';

describe('GET /api/v1/competencias/:id/series', () => {
  let competenciaId: string;
  let token: string;

  beforeEach(async () => {
    // Criar usuário e competência
    const user = await createTestUser({
      nome: 'João Silva',
      email: 'joao@example.com'
    });

    const competencia = await createTestCompetencia({
      codigo: 'NOTAS',
      nome: 'Tabelionato de Notas',
      userId: user.id
    });
    competenciaId = competencia.id;

    // Criar séries de teste
    await createTestSerie({
      codigo: 'SEDE',
      nome: 'Série Principal',
      tipo: 'SEDE',
      status: 'ATIVO',
      isPadrao: true,
      competenciaId,
      estatisticas: {
        totalLivros: 5,
        livrosAbertos: 2,
        ultimoAto: '2025-11-30T14:30:00Z'
      }
    });

    await createTestSerie({
      codigo: 'DISTRITO',
      nome: 'Distrito de Vila Nova',
      tipo: 'DISTRITO',
      status: 'ATIVO',
      isPadrao: false,
      competenciaId,
      metadata: {
        nomeDistrito: 'Vila Nova',
        dataAnexacao: '2010-05-20',
        portaria: 'Portaria 123/2010'
      },
      estatisticas: {
        totalLivros: 2,
        livrosAbertos: 1
      }
    });

    await createTestSerie({
      codigo: 'ARQUIVO',
      nome: 'Arquivo Histórico',
      tipo: 'ARQUIVO',
      status: 'INATIVO',
      isPadrao: false,
      competenciaId,
      estatisticas: {
        totalLivros: 10,
        livrosAbertos: 0
      }
    });

    token = global.mockAuthToken(user.id, ['competencias:read']);
  });

  it('deve retornar todas as séries da competência', async () => {
    const response = await request(app)
      .get(`/api/v1/competencias/${competenciaId}/series`)
      .set('Authorization', `Bearer ${token}`)
      .expect(200);

    expect(response.body.success).toBe(true);
    expect(response.body.data).toHaveLength(3);

    // Verificar ordenação por código
    expect(response.body.data[0].codigo).toBe('ARQUIVO');
    expect(response.body.data[1].codigo).toBe('DISTRITO');
    expect(response.body.data[2].codigo).toBe('SEDE');
  });

  it('deve incluir estatísticas em cada série', async () => {
    const response = await request(app)
      .get(`/api/v1/competencias/${competenciaId}/series`)
      .set('Authorization', `Bearer ${token}`)
      .expect(200);

    const serieSede = response.body.data.find((s: any) => s.codigo === 'SEDE');

    expect(serieSede.estatisticas).toBeDefined();
    expect(serieSede.estatisticas.totalLivros).toBe(5);
    expect(serieSede.estatisticas.livrosAbertos).toBe(2);
    expect(serieSede.estatisticas.ultimoAto).toBe('2025-11-30T14:30:00Z');
  });

  it('deve identificar série padrão', async () => {
    const response = await request(app)
      .get(`/api/v1/competencias/${competenciaId}/series`)
      .set('Authorization', `Bearer ${token}`)
      .expect(200);

    const seriePadrao = response.body.data.find((s: any) => s.isPadrao === true);

    expect(seriePadrao).toBeDefined();
    expect(seriePadrao.codigo).toBe('SEDE');
  });

  it('deve incluir metadata no retorno', async () => {
    const response = await request(app)
      .get(`/api/v1/competencias/${competenciaId}/series`)
      .set('Authorization', `Bearer ${token}`)
      .expect(200);

    expect(response.body.metadata).toEqual({
      total: 3,
      ativas: 2,
      inativas: 1,
      seriePadrao: expect.any(String)
    });
  });

  it('deve incluir campos específicos por tipo', async () => {
    const response = await request(app)
      .get(`/api/v1/competencias/${competenciaId}/series`)
      .set('Authorization', `Bearer ${token}`)
      .expect(200);

    const serieDistrito = response.body.data.find((s: any) => s.tipo === 'DISTRITO');

    expect(serieDistrito.metadata).toEqual({
      nomeDistrito: 'Vila Nova',
      dataAnexacao: '2010-05-20',
      portaria: 'Portaria 123/2010'
    });
  });
});
```

---

## TC-BE02: Filtrar Séries por Status

### Cenário: CN-BE02

```typescript
describe('GET /api/v1/competencias/:id/series?status=ATIVO', () => {
  it('deve retornar apenas séries ativas', async () => {
    const response = await request(app)
      .get(`/api/v1/competencias/${competenciaId}/series?status=ATIVO`)
      .set('Authorization', `Bearer ${token}`)
      .expect(200);

    expect(response.body.data).toHaveLength(2);

    response.body.data.forEach((serie: any) => {
      expect(serie.status).toBe('ATIVO');
    });
  });

  it('deve retornar apenas séries inativas', async () => {
    const response = await request(app)
      .get(`/api/v1/competencias/${competenciaId}/series?status=INATIVO`)
      .set('Authorization', `Bearer ${token}`)
      .expect(200);

    expect(response.body.data).toHaveLength(1);
    expect(response.body.data[0].codigo).toBe('ARQUIVO');
    expect(response.body.data[0].status).toBe('INATIVO');
  });

  it('deve retornar erro para status inválido', async () => {
    const response = await request(app)
      .get(`/api/v1/competencias/${competenciaId}/series?status=INVALIDO`)
      .set('Authorization', `Bearer ${token}`)
      .expect(400);

    expect(response.body.success).toBe(false);
    expect(response.body.error.code).toBe('INVALID_PARAMETER');
  });
});
```

---

## TC-BE03: Buscar Série por Código/Nome

### Cenário: CN-BE03

```typescript
describe('GET /api/v1/competencias/:id/series?q=distrito', () => {
  it('deve buscar por código (case-insensitive)', async () => {
    const response = await request(app)
      .get(`/api/v1/competencias/${competenciaId}/series?q=distrito`)
      .set('Authorization', `Bearer ${token}`)
      .expect(200);

    expect(response.body.data).toHaveLength(1);
    expect(response.body.data[0].codigo).toBe('DISTRITO');
  });

  it('deve buscar por nome parcial', async () => {
    const response = await request(app)
      .get(`/api/v1/competencias/${competenciaId}/series?q=vila`)
      .set('Authorization', `Bearer ${token}`)
      .expect(200);

    expect(response.body.data).toHaveLength(1);
    expect(response.body.data[0].nome).toContain('Vila Nova');
  });

  it('deve retornar vazio para busca sem resultados', async () => {
    const response = await request(app)
      .get(`/api/v1/competencias/${competenciaId}/series?q=inexistente`)
      .set('Authorization', `Bearer ${token}`)
      .expect(200);

    expect(response.body.data).toHaveLength(0);
  });
});
```

---

## TC-BE04: Listar Séries Sem Acesso

### Cenário: CN-BE04

```typescript
describe('GET /api/v1/competencias/:id/series - Sem Permissão', () => {
  it('deve retornar 403 para usuário sem acesso', async () => {
    const outroUser = await createTestUser({
      nome: 'Maria Santos',
      email: 'maria@example.com'
    });
    const tokenSemAcesso = global.mockAuthToken(outroUser.id, []);

    const response = await request(app)
      .get(`/api/v1/competencias/${competenciaId}/series`)
      .set('Authorization', `Bearer ${tokenSemAcesso}`)
      .expect(403);

    expect(response.body.success).toBe(false);
    expect(response.body.error.code).toBe('FORBIDDEN');
    expect(response.body.error.message).toContain('Acesso negado');
  });

  it('deve retornar 401 sem token', async () => {
    const response = await request(app)
      .get(`/api/v1/competencias/${competenciaId}/series`)
      .expect(401);

    expect(response.body.success).toBe(false);
    expect(response.body.error.code).toBe('UNAUTHORIZED');
  });
});
```

---

## TC-BE05: Criar Série Básica

### Cenário: CN-BE05

```typescript
describe('POST /api/v1/competencias/:id/series', () => {
  let adminToken: string;

  beforeEach(async () => {
    const admin = await createTestUser({
      nome: 'Admin',
      email: 'admin@example.com',
      role: 'ADMIN'
    });
    adminToken = global.mockAuthToken(admin.id, ['series:write']);
  });

  it('deve criar série com dados básicos', async () => {
    const serieData = {
      codigo: 'SEDE',
      nome: 'Série Principal',
      descricao: 'Acervo principal do cartório',
      tipo: 'SEDE',
      isPadrao: true,
      cor: '#4CAF50'
    };

    const response = await request(app)
      .post(`/api/v1/competencias/${competenciaId}/series`)
      .set('Authorization', `Bearer ${adminToken}`)
      .send(serieData)
      .expect(201);

    expect(response.body.success).toBe(true);
    expect(response.body.data).toMatchObject({
      id: expect.any(String),
      codigo: 'SEDE',
      nome: 'Série Principal',
      tipo: 'SEDE',
      status: 'ATIVO',
      isPadrao: true,
      cor: '#4CAF50'
    });

    expect(response.body.data.criadoEm).toBeDefined();
    expect(response.body.data.atualizadoEm).toBeDefined();
  });

  it('deve criar série com status ATIVO por padrão', async () => {
    const response = await request(app)
      .post(`/api/v1/competencias/${competenciaId}/series`)
      .set('Authorization', `Bearer ${adminToken}`)
      .send({
        codigo: 'TESTE',
        nome: 'Teste',
        tipo: 'SEDE'
      })
      .expect(201);

    expect(response.body.data.status).toBe('ATIVO');
  });

  it('deve inicializar estatísticas zeradas', async () => {
    const response = await request(app)
      .post(`/api/v1/competencias/${competenciaId}/series`)
      .set('Authorization', `Bearer ${adminToken}`)
      .send({
        codigo: 'NOVA',
        nome: 'Nova Série',
        tipo: 'SEDE'
      })
      .expect(201);

    expect(response.body.data.estatisticas).toEqual({
      totalLivros: 0,
      livrosAbertos: 0,
      ultimoAto: null
    });
  });
});
```

---

## TC-BE06: Criar Série com Código Duplicado

### Cenário: CN-BE06

```typescript
describe('POST /api/v1/competencias/:id/series - Código Duplicado', () => {
  beforeEach(async () => {
    // Criar série existente
    await createTestSerie({
      codigo: 'SEDE',
      nome: 'Série Existente',
      tipo: 'SEDE',
      competenciaId
    });
  });

  it('deve rejeitar código duplicado', async () => {
    const response = await request(app)
      .post(`/api/v1/competencias/${competenciaId}/series`)
      .set('Authorization', `Bearer ${adminToken}`)
      .send({
        codigo: 'SEDE',
        nome: 'Nova Série',
        tipo: 'SEDE'
      })
      .expect(409);

    expect(response.body.success).toBe(false);
    expect(response.body.error.code).toBe('DUPLICATE_CODE');
    expect(response.body.error.message).toContain('já utilizado');
    expect(response.body.error.field).toBe('codigo');
  });

  it('deve permitir mesmo código em competências diferentes', async () => {
    const outraCompetencia = await createTestCompetencia({
      codigo: 'CIVIL',
      nome: 'Registro Civil',
      userId: user.id
    });

    const response = await request(app)
      .post(`/api/v1/competencias/${outraCompetencia.id}/series`)
      .set('Authorization', `Bearer ${adminToken}`)
      .send({
        codigo: 'SEDE',
        nome: 'Sede CIVIL',
        tipo: 'SEDE'
      })
      .expect(201);

    expect(response.body.success).toBe(true);
  });
});
```

---

## TC-BE07: Criar Série Tipo DISTRITO

### Cenário: CN-BE07

```typescript
describe('POST /api/v1/competencias/:id/series - Tipo DISTRITO', () => {
  it('deve criar série DISTRITO com metadata', async () => {
    const serieData = {
      codigo: 'DIST-01',
      nome: 'Distrito de Vila Nova',
      tipo: 'DISTRITO',
      metadata: {
        nomeDistrito: 'Vila Nova',
        dataAnexacao: '2010-05-20',
        portaria: 'Portaria 123/2010 - CNJ'
      }
    };

    const response = await request(app)
      .post(`/api/v1/competencias/${competenciaId}/series`)
      .set('Authorization', `Bearer ${adminToken}`)
      .send(serieData)
      .expect(201);

    expect(response.body.data.tipo).toBe('DISTRITO');
    expect(response.body.data.metadata).toEqual(serieData.metadata);
  });

  it('deve validar data de anexação', async () => {
    const response = await request(app)
      .post(`/api/v1/competencias/${competenciaId}/series`)
      .set('Authorization', `Bearer ${adminToken}`)
      .send({
        codigo: 'DIST-02',
        nome: 'Distrito Teste',
        tipo: 'DISTRITO',
        metadata: {
          nomeDistrito: 'Teste',
          dataAnexacao: 'data-invalida'
        }
      })
      .expect(400);

    expect(response.body.error.code).toBe('VALIDATION_ERROR');
    expect(response.body.error.validationErrors).toContainEqual(
      expect.objectContaining({
        field: 'metadata.dataAnexacao',
        message: expect.stringContaining('data válida')
      })
    );
  });
});
```

---

## TC-BE08: Criar Série Tipo INCORPORADO

### Cenário: CN-BE08

```typescript
describe('POST /api/v1/competencias/:id/series - Tipo INCORPORADO', () => {
  it('deve criar série INCORPORADO com dados obrigatórios', async () => {
    const serieData = {
      codigo: 'INC-2OFICIO',
      nome: 'Incorporação 2º Ofício',
      tipo: 'INCORPORADO',
      metadata: {
        cartorioOrigem: '2º Ofício de Notas',
        cnsOrigem: '123456',
        dataIncorporacao: '2022-08-15',
        motivo: 'Extinção por aposentadoria'
      }
    };

    const response = await request(app)
      .post(`/api/v1/competencias/${competenciaId}/series`)
      .set('Authorization', `Bearer ${adminToken}`)
      .send(serieData)
      .expect(201);

    expect(response.body.data.tipo).toBe('INCORPORADO');
    expect(response.body.data.metadata.cartorioOrigem).toBe('2º Ofício de Notas');
    expect(response.body.data.metadata.dataIncorporacao).toBe('2022-08-15');
  });

  it('deve exigir campos obrigatórios do tipo INCORPORADO', async () => {
    const response = await request(app)
      .post(`/api/v1/competencias/${competenciaId}/series`)
      .set('Authorization', `Bearer ${adminToken}`)
      .send({
        codigo: 'INC-01',
        nome: 'Teste',
        tipo: 'INCORPORADO',
        metadata: {
          // Faltando cartorioOrigem e dataIncorporacao
          cnsOrigem: '123456'
        }
      })
      .expect(400);

    expect(response.body.error.validationErrors).toContainEqual(
      expect.objectContaining({ field: 'metadata.cartorioOrigem' })
    );
    expect(response.body.error.validationErrors).toContainEqual(
      expect.objectContaining({ field: 'metadata.dataIncorporacao' })
    );
  });
});
```

---

## TC-BE09: Marcar Série como Padrão

### Cenário: CN-BE09

```typescript
describe('POST /api/v1/competencias/:id/series - Série Padrão', () => {
  it('deve desmarcar série padrão anterior ao criar nova', async () => {
    // Criar série padrão inicial
    const serie1 = await createTestSerie({
      codigo: 'SEDE-1',
      nome: 'Primeira Sede',
      tipo: 'SEDE',
      isPadrao: true,
      competenciaId
    });

    // Criar nova série como padrão
    const response = await request(app)
      .post(`/api/v1/competencias/${competenciaId}/series`)
      .set('Authorization', `Bearer ${adminToken}`)
      .send({
        codigo: 'SEDE-2',
        nome: 'Segunda Sede',
        tipo: 'SEDE',
        isPadrao: true
      })
      .expect(201);

    expect(response.body.data.isPadrao).toBe(true);

    // Verificar que anterior foi desmarcada
    const serie1Atualizada = await request(app)
      .get(`/api/v1/series/${serie1.id}`)
      .set('Authorization', `Bearer ${adminToken}`)
      .expect(200);

    expect(serie1Atualizada.body.data.isPadrao).toBe(false);
  });

  it('deve garantir apenas uma série padrão por competência', async () => {
    await createTestSerie({
      codigo: 'S1',
      nome: 'Serie 1',
      tipo: 'SEDE',
      isPadrao: true,
      competenciaId
    });

    await createTestSerie({
      codigo: 'S2',
      nome: 'Serie 2',
      tipo: 'SEDE',
      isPadrao: true,
      competenciaId
    });

    // Listar séries
    const response = await request(app)
      .get(`/api/v1/competencias/${competenciaId}/series`)
      .set('Authorization', `Bearer ${adminToken}`)
      .expect(200);

    const seriesPadrao = response.body.data.filter((s: any) => s.isPadrao);
    expect(seriesPadrao).toHaveLength(1);
  });
});
```

---

## TC-BE10: Validar Campos Obrigatórios

### Cenário: CN-BE10

```typescript
describe('POST /api/v1/competencias/:id/series - Validações', () => {
  it('deve exigir campo codigo', async () => {
    const response = await request(app)
      .post(`/api/v1/competencias/${competenciaId}/series`)
      .set('Authorization', `Bearer ${adminToken}`)
      .send({
        nome: 'Teste',
        tipo: 'SEDE'
      })
      .expect(400);

    expect(response.body.error.validationErrors).toContainEqual(
      expect.objectContaining({
        field: 'codigo',
        message: 'Campo obrigatório',
        constraint: 'required'
      })
    );
  });

  it('deve exigir campo nome', async () => {
    const response = await request(app)
      .post(`/api/v1/competencias/${competenciaId}/series`)
      .set('Authorization', `Bearer ${adminToken}`)
      .send({
        codigo: 'TESTE',
        tipo: 'SEDE'
      })
      .expect(400);

    expect(response.body.error.validationErrors).toContainEqual(
      expect.objectContaining({ field: 'nome' })
    );
  });

  it('deve exigir campo tipo', async () => {
    const response = await request(app)
      .post(`/api/v1/competencias/${competenciaId}/series`)
      .set('Authorization', `Bearer ${adminToken}`)
      .send({
        codigo: 'TESTE',
        nome: 'Teste'
      })
      .expect(400);

    expect(response.body.error.validationErrors).toContainEqual(
      expect.objectContaining({ field: 'tipo' })
    );
  });

  it('deve validar tamanho máximo do codigo (20 chars)', async () => {
    const response = await request(app)
      .post(`/api/v1/competencias/${competenciaId}/series`)
      .set('Authorization', `Bearer ${adminToken}`)
      .send({
        codigo: 'A'.repeat(21),
        nome: 'Teste',
        tipo: 'SEDE'
      })
      .expect(400);

    expect(response.body.error.validationErrors).toContainEqual(
      expect.objectContaining({
        field: 'codigo',
        constraint: 'maxLength'
      })
    );
  });

  it('deve validar tipo válido', async () => {
    const response = await request(app)
      .post(`/api/v1/competencias/${competenciaId}/series`)
      .set('Authorization', `Bearer ${adminToken}`)
      .send({
        codigo: 'TESTE',
        nome: 'Teste',
        tipo: 'TIPO_INVALIDO'
      })
      .expect(400);

    expect(response.body.error.validationErrors).toContainEqual(
      expect.objectContaining({
        field: 'tipo',
        message: expect.stringContaining('SEDE, DISTRITO, ARQUIVO, INCORPORADO, ESPECIAL')
      })
    );
  });
});
```

---

## TC-BE11: Editar Série Existente

### Cenário: CN-BE11

```typescript
describe('PUT /api/v1/series/:id', () => {
  let serieId: string;

  beforeEach(async () => {
    const serie = await createTestSerie({
      codigo: 'SEDE',
      nome: 'Nome Original',
      descricao: 'Descrição original',
      tipo: 'SEDE',
      cor: '#4CAF50',
      competenciaId
    });
    serieId = serie.id;
  });

  it('deve atualizar campos editáveis', async () => {
    const updateData = {
      nome: 'Nome Atualizado',
      descricao: 'Nova descrição',
      cor: '#FF5722'
    };

    const response = await request(app)
      .put(`/api/v1/series/${serieId}`)
      .set('Authorization', `Bearer ${adminToken}`)
      .send(updateData)
      .expect(200);

    expect(response.body.data).toMatchObject({
      id: serieId,
      codigo: 'SEDE', // Não muda
      nome: 'Nome Atualizado',
      descricao: 'Nova descrição',
      cor: '#FF5722'
    });

    expect(response.body.data.atualizadoEm).not.toBe(response.body.data.criadoEm);
  });

  it('deve registrar usuário que atualizou', async () => {
    const response = await request(app)
      .put(`/api/v1/series/${serieId}`)
      .set('Authorization', `Bearer ${adminToken}`)
      .send({ nome: 'Novo Nome' })
      .expect(200);

    expect(response.body.data.atualizadoPor).toBeDefined();
    expect(response.body.data.atualizadoPor.id).toBeDefined();
  });
});
```

---

## TC-BE12: Impedir Edição de Código

### Cenário: CN-BE12

```typescript
describe('PUT /api/v1/series/:id - Código Imutável', () => {
  it('deve rejeitar tentativa de alterar código', async () => {
    const response = await request(app)
      .put(`/api/v1/series/${serieId}`)
      .set('Authorization', `Bearer ${adminToken}`)
      .send({
        codigo: 'NOVO-CODIGO',
        nome: 'Teste'
      })
      .expect(400);

    expect(response.body.error.code).toBe('IMMUTABLE_FIELD');
    expect(response.body.error.message).toContain('codigo');
    expect(response.body.error.field).toBe('codigo');
  });

  it('deve ignorar codigo se for igual ao atual', async () => {
    const response = await request(app)
      .put(`/api/v1/series/${serieId}`)
      .set('Authorization', `Bearer ${adminToken}`)
      .send({
        codigo: 'SEDE', // Mesmo código
        nome: 'Nome Atualizado'
      })
      .expect(200);

    expect(response.body.success).toBe(true);
  });
});
```

---

## TC-BE15: Desativar Série

### Cenário: CN-BE15

```typescript
describe('PATCH /api/v1/series/:id/status', () => {
  let serieId: string;

  beforeEach(async () => {
    const serie = await createTestSerie({
      codigo: 'ARQUIVO',
      nome: 'Arquivo',
      tipo: 'ARQUIVO',
      status: 'ATIVO',
      competenciaId
    });
    serieId = serie.id;

    // Garantir que há outra série ativa
    await createTestSerie({
      codigo: 'SEDE',
      nome: 'Sede',
      tipo: 'SEDE',
      status: 'ATIVO',
      competenciaId
    });
  });

  it('deve desativar série sem restrições', async () => {
    const response = await request(app)
      .patch(`/api/v1/series/${serieId}/status`)
      .set('Authorization', `Bearer ${adminToken}`)
      .send({
        status: 'INATIVO',
        motivo: 'Manutenção temporária'
      })
      .expect(200);

    expect(response.body.data.status).toBe('INATIVO');
    expect(response.body.data.desativadoEm).toBeDefined();
    expect(response.body.data.motivo).toBe('Manutenção temporária');
  });
});
```

---

## TC-BE16: Desativar Série com Livros Abertos

### Cenário: CN-BE16

```typescript
describe('PATCH /api/v1/series/:id/status - Livros Abertos', () => {
  it('deve bloquear desativação com livros abertos', async () => {
    const serie = await createTestSerie({
      codigo: 'SEDE',
      nome: 'Sede',
      tipo: 'SEDE',
      status: 'ATIVO',
      competenciaId
    });

    // Criar livros abertos
    await createTestLivro({
      numero: '001',
      tipo: 'Notas',
      status: 'ABERTO',
      serieId: serie.id
    });

    await createTestLivro({
      numero: '002',
      tipo: 'Procurações',
      status: 'ABERTO',
      serieId: serie.id
    });

    const response = await request(app)
      .patch(`/api/v1/series/${serie.id}/status`)
      .set('Authorization', `Bearer ${adminToken}`)
      .send({ status: 'INATIVO' })
      .expect(409);

    expect(response.body.error.code).toBe('HAS_OPEN_BOOKS');
    expect(response.body.error.details).toContain('2 livro(s)');
    expect(response.body.error.openBooks).toHaveLength(2);
  });
});
```

---

## TC-BE17: Desativar Única Série Ativa

### Cenário: CN-BE17

```typescript
describe('PATCH /api/v1/series/:id/status - Última Série', () => {
  it('deve bloquear desativação da última série ativa', async () => {
    const serie = await createTestSerie({
      codigo: 'SEDE',
      nome: 'Única Sede',
      tipo: 'SEDE',
      status: 'ATIVO',
      competenciaId
    });

    const response = await request(app)
      .patch(`/api/v1/series/${serie.id}/status`)
      .set('Authorization', `Bearer ${adminToken}`)
      .send({ status: 'INATIVO' })
      .expect(409);

    expect(response.body.error.code).toBe('LAST_ACTIVE_SERIE');
    expect(response.body.error.message).toContain('ao menos uma série ativa');
  });
});
```

---

## TC-BE19: Transferir Livros Entre Séries

### Cenário: CN-BE19

```typescript
describe('POST /api/v1/series/transferencias', () => {
  let serieOrigem: any;
  let serieDestino: any;
  let livros: any[];

  beforeEach(async () => {
    serieOrigem = await createTestSerie({
      codigo: 'ORIGEM',
      nome: 'Série Origem',
      tipo: 'SEDE',
      status: 'ATIVO',
      competenciaId
    });

    serieDestino = await createTestSerie({
      codigo: 'DESTINO',
      nome: 'Série Destino',
      tipo: 'DISTRITO',
      status: 'ATIVO',
      competenciaId
    });

    livros = await Promise.all([
      createTestLivro({ numero: '001', tipo: 'Notas', serieId: serieOrigem.id }),
      createTestLivro({ numero: '002', tipo: 'Notas', serieId: serieOrigem.id }),
      createTestLivro({ numero: '001', tipo: 'Procurações', serieId: serieOrigem.id })
    ]);
  });

  it('deve transferir livros com sucesso', async () => {
    const transferData = {
      serieOrigem: serieOrigem.id,
      serieDestino: serieDestino.id,
      livros: [livros[0].id, livros[1].id],
      motivo: 'Reorganização do acervo',
      opcoes: {
        manterNumeracao: true
      }
    };

    const response = await request(app)
      .post('/api/v1/series/transferencias')
      .set('Authorization', `Bearer ${adminToken}`)
      .send(transferData)
      .expect(200);

    expect(response.body.success).toBe(true);
    expect(response.body.data.totalTransferido).toBe(2);
    expect(response.body.data.livrosTransferidos).toHaveLength(2);

    // Verificar que livros estão na nova série
    const livro1 = await request(app)
      .get(`/api/v1/livros/${livros[0].id}`)
      .set('Authorization', `Bearer ${adminToken}`);

    expect(livro1.body.data.serieId).toBe(serieDestino.id);
  });

  it('deve criar histórico de transferência', async () => {
    await request(app)
      .post('/api/v1/series/transferencias')
      .set('Authorization', `Bearer ${adminToken}`)
      .send({
        serieOrigem: serieOrigem.id,
        serieDestino: serieDestino.id,
        livros: [livros[0].id],
        motivo: 'Teste'
      })
      .expect(200);

    const historico = await request(app)
      .get(`/api/v1/livros/${livros[0].id}/historico`)
      .set('Authorization', `Bearer ${adminToken}`);

    expect(historico.body.data.historico).toContainEqual(
      expect.objectContaining({
        tipo: 'TRANSFERENCIA',
        serieOrigem: expect.objectContaining({ id: serieOrigem.id }),
        serieDestino: expect.objectContaining({ id: serieDestino.id }),
        motivo: 'Teste'
      })
    );
  });
});
```

---

## TC-BE20: Transferir para Série Inativa

### Cenário: CN-BE20

```typescript
describe('POST /api/v1/series/transferencias - Destino Inativo', () => {
  it('deve bloquear transferência para série inativa', async () => {
    const serieInativa = await createTestSerie({
      codigo: 'INATIVA',
      nome: 'Série Inativa',
      tipo: 'ARQUIVO',
      status: 'INATIVO',
      competenciaId
    });

    const response = await request(app)
      .post('/api/v1/series/transferencias')
      .set('Authorization', `Bearer ${adminToken}`)
      .send({
        serieOrigem: serieOrigem.id,
        serieDestino: serieInativa.id,
        livros: [livros[0].id],
        motivo: 'Teste'
      })
      .expect(409);

    expect(response.body.error.code).toBe('INACTIVE_DESTINATION');
    expect(response.body.error.message).toContain('inativa');
  });
});
```

---

## Helpers de Teste (`src/__tests__/helpers/factories.ts`)

```typescript
import { Repository } from 'typeorm';
import { testDataSource } from '../test-datasource';
import { User, Competencia, Serie, Livro } from '../../entities';

export async function createTestUser(data: Partial<User>): Promise<User> {
  const userRepo: Repository<User> = testDataSource.getRepository(User);
  const user = userRepo.create({
    nome: 'Test User',
    email: `test-${Date.now()}@example.com`,
    senha: 'hashed-password',
    role: 'USER',
    status: 'ATIVO',
    ...data
  });
  return await userRepo.save(user);
}

export async function createTestCompetencia(data: Partial<Competencia>): Promise<Competencia> {
  const compRepo: Repository<Competencia> = testDataSource.getRepository(Competencia);
  const competencia = compRepo.create({
    codigo: `COMP-${Date.now()}`,
    nome: 'Competência Teste',
    tipo: 'NOTAS',
    status: 'ATIVO',
    ...data
  });
  return await compRepo.save(competencia);
}

export async function createTestSerie(data: Partial<Serie>): Promise<Serie> {
  const serieRepo: Repository<Serie> = testDataSource.getRepository(Serie);
  const serie = serieRepo.create({
    codigo: `SERIE-${Date.now()}`,
    nome: 'Série Teste',
    tipo: 'SEDE',
    status: 'ATIVO',
    isPadrao: false,
    cor: '#000000',
    estatisticas: {
      totalLivros: 0,
      livrosAbertos: 0,
      ultimoAto: null
    },
    ...data
  });
  return await serieRepo.save(serie);
}

export async function createTestLivro(data: Partial<Livro>): Promise<Livro> {
  const livroRepo: Repository<Livro> = testDataSource.getRepository(Livro);
  const livro = livroRepo.create({
    numero: `${Date.now()}`,
    tipo: 'Notas',
    status: 'ABERTO',
    folhasTotal: 100,
    folhasUtilizadas: 0,
    ...data
  });
  return await livroRepo.save(livro);
}
```

---

## Cobertura de Testes

### Executar Testes

```bash
# Todos os testes
npm test

# Com cobertura
npm run test:coverage

# Watch mode
npm run test:watch

# Específico
npm test -- series.test.ts
```

### Relatório de Cobertura Esperado

```
--------------------|---------|----------|---------|---------|
File                | % Stmts | % Branch | % Funcs | % Lines |
--------------------|---------|----------|---------|---------|
series.controller   | 95.2    | 92.3     | 100     | 95.0    |
series.service      | 96.8    | 94.1     | 100     | 96.5    |
series.repository   | 98.5    | 96.7     | 100     | 98.2    |
--------------------|---------|----------|---------|---------|
```

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Testing | Versão inicial |
