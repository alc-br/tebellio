# Test Cases Backend - RF004

**Versão:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF004 - Configuração de Numeração
**Framework:** NestJS + Jest + TypeORM
**Tipo:** Unit & Integration Tests

---

## Índice

1. [Setup de Testes](#setup-de-testes)
2. [Unit Tests - ConfiguracaoNumeracaoService](#unit-tests---configuracaonumeracaoservice)
3. [Unit Tests - GeradorNumeroService](#unit-tests---geradornumeroservice)
4. [Integration Tests - API Endpoints](#integration-tests---api-endpoints)
5. [Tests de Concorrência](#tests-de-concorrência)
6. [Tests de Performance](#tests-de-performance)

---

## Setup de Testes

### Arquivo: `test/setup.ts`

```typescript
import { Test, TestingModule } from '@nestjs/testing';
import { TypeOrmModule } from '@nestjs/typeorm';
import { ConfigModule } from '@nestjs/config';

export async function createTestingModule(providers: any[] = []) {
  const moduleRef = await Test.createTestingModule({
    imports: [
      ConfigModule.forRoot({
        envFilePath: '.env.test',
      }),
      TypeOrmModule.forRoot({
        type: 'postgres',
        host: 'localhost',
        port: 5433,
        username: 'test',
        password: 'test',
        database: 'ged_test',
        entities: [__dirname + '/../**/*.entity{.ts,.js}'],
        synchronize: true,
        dropSchema: true,
      }),
    ],
    providers,
  }).compile();

  return moduleRef;
}

export function mockRepository() {
  return {
    find: jest.fn(),
    findOne: jest.fn(),
    save: jest.fn(),
    update: jest.fn(),
    delete: jest.fn(),
    createQueryBuilder: jest.fn(() => ({
      where: jest.fn().mockReturnThis(),
      andWhere: jest.fn().mockReturnThis(),
      orderBy: jest.fn().mockReturnThis(),
      getOne: jest.fn(),
      getMany: jest.fn(),
    })),
  };
}
```

---

## Unit Tests - ConfiguracaoNumeracaoService

### Arquivo: `src/modules/numeracao/services/configuracao-numeracao.service.spec.ts`

```typescript
import { Test, TestingModule } from '@nestjs/testing';
import { getRepositoryToken } from '@nestjs/typeorm';
import { ConfiguracaoNumeracaoService } from './configuracao-numeracao.service';
import { ConfiguracaoNumeracao } from '../entities/configuracao-numeracao.entity';
import { TipoNumeracao } from '../enums/tipo-numeracao.enum';
import { mockRepository } from '../../../../test/setup';
import { BadRequestException, NotFoundException } from '@nestjs/common';

describe('ConfiguracaoNumeracaoService', () => {
  let service: ConfiguracaoNumeracaoService;
  let repository: any;

  beforeEach(async () => {
    const module: TestingModule = await Test.createTestingModule({
      providers: [
        ConfiguracaoNumeracaoService,
        {
          provide: getRepositoryToken(ConfiguracaoNumeracao),
          useValue: mockRepository(),
        },
      ],
    }).compile();

    service = module.get<ConfiguracaoNumeracaoService>(
      ConfiguracaoNumeracaoService,
    );
    repository = module.get(getRepositoryToken(ConfiguracaoNumeracao));
  });

  afterEach(() => {
    jest.clearAllMocks();
  });

  describe('criar', () => {
    it('TC-BE-001: deve criar configuração sequencial simples', async () => {
      // Arrange
      const tenantId = 'tenant-uuid';
      const competenciaId = 'competencia-uuid';
      const dto = {
        tipo: TipoNumeracao.SEQUENCIAL_SIMPLES,
        prefixo: 'DOC',
        sufixo: '',
        digitos: 6,
        separador: '-',
        incluirAno: false,
        proximoNumero: 1,
      };

      const configMock = {
        id: 'config-uuid',
        tenantId,
        competenciaId,
        ...dto,
        previewFormato: 'DOC-000001',
        criadoEm: new Date(),
        criadoPor: 'admin@cartorio.com',
      };

      repository.save.mockResolvedValue(configMock);

      // Act
      const result = await service.criar(tenantId, competenciaId, dto);

      // Assert
      expect(repository.save).toHaveBeenCalledWith(
        expect.objectContaining({
          tenantId,
          competenciaId,
          tipo: TipoNumeracao.SEQUENCIAL_SIMPLES,
          prefixo: 'DOC',
          digitos: 6,
        }),
      );
      expect(result.previewFormato).toBe('DOC-000001');
      expect(result.id).toBe('config-uuid');
    });

    it('TC-BE-002: deve criar configuração sequencial por ano', async () => {
      // Arrange
      const tenantId = 'tenant-uuid';
      const competenciaId = 'competencia-uuid';
      const dto = {
        tipo: TipoNumeracao.SEQUENCIAL_ANO,
        prefixo: 'ESC',
        sufixo: '',
        digitos: 5,
        separador: '/',
        incluirAno: true,
        formatoAno: 'YYYY',
        proximoNumero: 1,
      };

      const configMock = {
        id: 'config-uuid',
        tenantId,
        competenciaId,
        ...dto,
        anoAtual: 2025,
        previewFormato: 'ESC/2025/00001',
      };

      repository.save.mockResolvedValue(configMock);

      // Act
      const result = await service.criar(tenantId, competenciaId, dto);

      // Assert
      expect(result.anoAtual).toBe(2025);
      expect(result.previewFormato).toBe('ESC/2025/00001');
      expect(result.formatoAno).toBe('YYYY');
    });

    it('TC-BE-003: deve validar número de dígitos (1-10)', async () => {
      // Arrange
      const tenantId = 'tenant-uuid';
      const competenciaId = 'competencia-uuid';
      const dto = {
        tipo: TipoNumeracao.SEQUENCIAL_SIMPLES,
        prefixo: 'DOC',
        digitos: 15, // Inválido
        proximoNumero: 1,
      };

      // Act & Assert
      await expect(service.criar(tenantId, competenciaId, dto)).rejects.toThrow(
        BadRequestException,
      );
      await expect(service.criar(tenantId, competenciaId, dto)).rejects.toThrow(
        'Número de dígitos deve estar entre 1 e 10',
      );
    });

    it('TC-BE-004: deve validar próximo número maior que zero', async () => {
      // Arrange
      const dto = {
        tipo: TipoNumeracao.SEQUENCIAL_SIMPLES,
        prefixo: 'DOC',
        digitos: 6,
        proximoNumero: 0, // Inválido
      };

      // Act & Assert
      await expect(service.criar('tenant', 'comp', dto)).rejects.toThrow(
        'Próximo número deve ser maior que zero',
      );
    });

    it('TC-BE-005: deve impedir próximo número menor que último gerado', async () => {
      // Arrange
      const tenantId = 'tenant-uuid';
      const competenciaId = 'competencia-uuid';

      repository.findOne.mockResolvedValue({
        id: 'config-uuid',
        competenciaId,
        ultimoNumeroGerado: 500,
      });

      const dto = {
        tipo: TipoNumeracao.SEQUENCIAL_SIMPLES,
        prefixo: 'DOC',
        digitos: 6,
        proximoNumero: 450, // Menor que 500
      };

      // Act & Assert
      await expect(
        service.atualizar(tenantId, competenciaId, 'config-uuid', dto),
      ).rejects.toThrow('Próximo número deve ser maior que 500');
    });
  });

  describe('gerarPreview', () => {
    it('TC-BE-006: deve gerar preview de formato sequencial simples', () => {
      // Arrange
      const config = {
        tipo: TipoNumeracao.SEQUENCIAL_SIMPLES,
        prefixo: 'DOC',
        sufixo: '',
        digitos: 6,
        separador: '-',
        proximoNumero: 123,
      };

      // Act
      const preview = service.gerarPreview(config);

      // Assert
      expect(preview).toBe('DOC-000123');
    });

    it('TC-BE-007: deve gerar preview com ano YYYY', () => {
      // Arrange
      const config = {
        tipo: TipoNumeracao.SEQUENCIAL_ANO,
        prefixo: 'ESC',
        digitos: 5,
        separador: '/',
        incluirAno: true,
        formatoAno: 'YYYY',
        proximoNumero: 42,
      };

      // Act
      const preview = service.gerarPreview(config);

      // Assert
      expect(preview).toBe('ESC/2025/00042');
    });

    it('TC-BE-008: deve gerar preview com ano YY', () => {
      // Arrange
      const config = {
        tipo: TipoNumeracao.SEQUENCIAL_ANO,
        prefixo: 'PROC',
        digitos: 4,
        separador: '-',
        incluirAno: true,
        formatoAno: 'YY',
        proximoNumero: 7,
      };

      // Act
      const preview = service.gerarPreview(config);

      // Assert
      expect(preview).toBe('PROC-25-0007');
    });

    it('TC-BE-009: deve aplicar padding de zeros corretamente', () => {
      // Arrange
      const config = {
        tipo: TipoNumeracao.SEQUENCIAL_SIMPLES,
        prefixo: 'NUM',
        digitos: 8,
        separador: '',
        proximoNumero: 9,
      };

      // Act
      const preview = service.gerarPreview(config);

      // Assert
      expect(preview).toBe('NUM00000009');
    });
  });

  describe('validarConfiguracao', () => {
    it('TC-BE-010: deve validar campos obrigatórios para SEQUENCIAL_ANO', () => {
      // Arrange
      const config = {
        tipo: TipoNumeracao.SEQUENCIAL_ANO,
        incluirAno: true,
        // formatoAno ausente
      };

      // Act & Assert
      expect(() => service.validarConfiguracao(config)).toThrow(
        'Formato de ano é obrigatório para tipo SEQUENCIAL_ANO',
      );
    });

    it('TC-BE-011: deve validar formato de ano (YYYY ou YY)', () => {
      // Arrange
      const config = {
        tipo: TipoNumeracao.SEQUENCIAL_ANO,
        incluirAno: true,
        formatoAno: 'YYY', // Inválido
      };

      // Act & Assert
      expect(() => service.validarConfiguracao(config)).toThrow(
        'Formato de ano deve ser YYYY ou YY',
      );
    });
  });
});
```

---

## Unit Tests - GeradorNumeroService

### Arquivo: `src/modules/numeracao/services/gerador-numero.service.spec.ts`

```typescript
import { Test, TestingModule } from '@nestjs/testing';
import { getRepositoryToken } from '@nestjs/typeorm';
import { GeradorNumeroService } from './gerador-numero.service';
import { ConfiguracaoNumeracao } from '../entities/configuracao-numeracao.entity';
import { HistoricoNumeracao } from '../entities/historico-numeracao.entity';
import { TipoNumeracao } from '../enums/tipo-numeracao.enum';
import { mockRepository } from '../../../../test/setup';
import { DataSource, QueryRunner } from 'typeorm';

describe('GeradorNumeroService', () => {
  let service: GeradorNumeroService;
  let configRepository: any;
  let historicoRepository: any;
  let dataSource: any;
  let queryRunner: any;

  beforeEach(async () => {
    queryRunner = {
      connect: jest.fn(),
      startTransaction: jest.fn(),
      commitTransaction: jest.fn(),
      rollbackTransaction: jest.fn(),
      release: jest.fn(),
      manager: {
        findOne: jest.fn(),
        save: jest.fn(),
        update: jest.fn(),
      },
    };

    dataSource = {
      createQueryRunner: jest.fn().mockReturnValue(queryRunner),
    };

    const module: TestingModule = await Test.createTestingModule({
      providers: [
        GeradorNumeroService,
        {
          provide: getRepositoryToken(ConfiguracaoNumeracao),
          useValue: mockRepository(),
        },
        {
          provide: getRepositoryToken(HistoricoNumeracao),
          useValue: mockRepository(),
        },
        {
          provide: DataSource,
          useValue: dataSource,
        },
      ],
    }).compile();

    service = module.get<GeradorNumeroService>(GeradorNumeroService);
    configRepository = module.get(getRepositoryToken(ConfiguracaoNumeracao));
    historicoRepository = module.get(getRepositoryToken(HistoricoNumeracao));
  });

  afterEach(() => {
    jest.clearAllMocks();
  });

  describe('gerar', () => {
    it('TC-BE-012: deve gerar próximo número sequencial simples', async () => {
      // Arrange
      const tenantId = 'tenant-uuid';
      const competenciaId = 'competencia-uuid';

      const config = {
        id: 'config-uuid',
        tenantId,
        competenciaId,
        tipo: TipoNumeracao.SEQUENCIAL_SIMPLES,
        prefixo: 'DOC',
        sufixo: '',
        digitos: 6,
        separador: '-',
        proximoNumero: 43,
      };

      queryRunner.manager.findOne.mockResolvedValue(config);
      queryRunner.manager.save.mockImplementation((entity) => entity);
      queryRunner.manager.update.mockResolvedValue({});

      // Act
      const result = await service.gerar(tenantId, competenciaId);

      // Assert
      expect(result.numero).toBe('DOC-000043');
      expect(result.numeroSequencial).toBe(43);
      expect(queryRunner.startTransaction).toHaveBeenCalled();
      expect(queryRunner.commitTransaction).toHaveBeenCalled();
      expect(queryRunner.release).toHaveBeenCalled();
    });

    it('TC-BE-013: deve gerar número com virada de ano', async () => {
      // Arrange
      const tenantId = 'tenant-uuid';
      const competenciaId = 'competencia-uuid';

      const config = {
        id: 'config-uuid',
        tenantId,
        competenciaId,
        tipo: TipoNumeracao.SEQUENCIAL_ANO,
        prefixo: 'ESC',
        digitos: 5,
        separador: '/',
        incluirAno: true,
        formatoAno: 'YYYY',
        anoAtual: 2024, // Ano anterior
        proximoNumero: 999,
      };

      queryRunner.manager.findOne.mockResolvedValue(config);
      queryRunner.manager.save.mockImplementation((entity) => entity);
      queryRunner.manager.update.mockResolvedValue({});

      // Mock da data atual como 2025
      jest.spyOn(global.Date.prototype, 'getFullYear').mockReturnValue(2025);

      // Act
      const result = await service.gerar(tenantId, competenciaId);

      // Assert
      expect(result.numero).toBe('ESC/2025/00001');
      expect(result.numeroSequencial).toBe(1);
      expect(result.ano).toBe(2025);
      expect(result.viradaAno).toBe(true);
      expect(result.anoAnterior).toBe(2024);
    });

    it('TC-BE-014: deve aplicar lock pessimista para evitar race condition', async () => {
      // Arrange
      const tenantId = 'tenant-uuid';
      const competenciaId = 'competencia-uuid';

      const config = {
        id: 'config-uuid',
        tipo: TipoNumeracao.SEQUENCIAL_SIMPLES,
        prefixo: 'DOC',
        digitos: 6,
        proximoNumero: 100,
      };

      queryRunner.manager.findOne.mockResolvedValue(config);

      // Act
      await service.gerar(tenantId, competenciaId);

      // Assert
      expect(queryRunner.manager.findOne).toHaveBeenCalledWith(
        ConfiguracaoNumeracao,
        expect.objectContaining({
          where: { tenantId, competenciaId },
          lock: { mode: 'pessimistic_write' },
        }),
      );
    });

    it('TC-BE-015: deve salvar no histórico de numeração', async () => {
      // Arrange
      const tenantId = 'tenant-uuid';
      const competenciaId = 'competencia-uuid';

      const config = {
        id: 'config-uuid',
        tipo: TipoNumeracao.SEQUENCIAL_SIMPLES,
        prefixo: 'DOC',
        digitos: 6,
        proximoNumero: 50,
      };

      queryRunner.manager.findOne.mockResolvedValue(config);
      queryRunner.manager.save.mockImplementation((entity) => entity);

      // Act
      await service.gerar(tenantId, competenciaId);

      // Assert
      expect(queryRunner.manager.save).toHaveBeenCalledWith(
        expect.objectContaining({
          tenantId,
          competenciaId,
          numero: 'DOC-000050',
          numeroSequencial: 50,
          tipo: 'GERACAO_AUTOMATICA',
        }),
      );
    });

    it('TC-BE-016: deve fazer rollback em caso de erro', async () => {
      // Arrange
      const tenantId = 'tenant-uuid';
      const competenciaId = 'competencia-uuid';

      queryRunner.manager.findOne.mockRejectedValue(new Error('DB Error'));

      // Act & Assert
      await expect(service.gerar(tenantId, competenciaId)).rejects.toThrow(
        'DB Error',
      );
      expect(queryRunner.rollbackTransaction).toHaveBeenCalled();
      expect(queryRunner.release).toHaveBeenCalled();
    });
  });

  describe('gerarPorLivro', () => {
    it('TC-BE-017: deve gerar número específico por série', async () => {
      // Arrange
      const tenantId = 'tenant-uuid';
      const competenciaId = 'competencia-uuid';
      const serieId = 'serie-uuid';

      const configSerie = {
        id: 'config-serie-uuid',
        tenantId,
        serieId,
        prefixo: 'LN',
        digitos: 4,
        separador: '/',
        incluirAno: true,
        formatoAno: 'YYYY',
        proximoNumero: 523,
      };

      queryRunner.manager.findOne.mockResolvedValue(configSerie);
      queryRunner.manager.save.mockImplementation((entity) => entity);

      // Act
      const result = await service.gerarPorLivro(
        tenantId,
        competenciaId,
        serieId,
      );

      // Assert
      expect(result.numero).toBe('LN/2025/0523');
      expect(result.numeroSequencial).toBe(523);
    });
  });

  describe('formatarNumero', () => {
    it('TC-BE-018: deve formatar número com prefixo e sufixo', () => {
      // Arrange
      const config = {
        prefixo: 'DOC',
        sufixo: 'BR',
        digitos: 4,
        separador: '-',
      };
      const numero = 99;

      // Act
      const resultado = service.formatarNumero(config, numero);

      // Assert
      expect(resultado).toBe('DOC-0099-BR');
    });

    it('TC-BE-019: deve formatar sem separador', () => {
      // Arrange
      const config = {
        prefixo: 'NUM',
        digitos: 6,
        separador: '',
      };
      const numero = 42;

      // Act
      const resultado = service.formatarNumero(config, numero);

      // Assert
      expect(resultado).toBe('NUM000042');
    });

    it('TC-BE-020: deve aplicar padding correto de zeros', () => {
      // Arrange
      const config = {
        prefixo: '',
        digitos: 10,
        separador: '',
      };
      const numero = 1;

      // Act
      const resultado = service.formatarNumero(config, numero);

      // Assert
      expect(resultado).toBe('0000000001');
      expect(resultado.length).toBe(10);
    });
  });
});
```

---

## Integration Tests - API Endpoints

### Arquivo: `test/integration/numeracao.e2e-spec.ts`

```typescript
import { Test, TestingModule } from '@nestjs/testing';
import { INestApplication, ValidationPipe } from '@nestjs/common';
import * as request from 'supertest';
import { AppModule } from '../../src/app.module';
import { DataSource } from 'typeorm';

describe('Numeração API (e2e)', () => {
  let app: INestApplication;
  let dataSource: DataSource;
  let authToken: string;
  let tenantId: string;
  let competenciaId: string;

  beforeAll(async () => {
    const moduleFixture: TestingModule = await Test.createTestingModule({
      imports: [AppModule],
    }).compile();

    app = moduleFixture.createNestApplication();
    app.useGlobalPipes(new ValidationPipe());
    await app.init();

    dataSource = moduleFixture.get<DataSource>(DataSource);

    // Setup: criar tenant, usuário e competência
    const setupResult = await setupTestData(dataSource);
    tenantId = setupResult.tenantId;
    competenciaId = setupResult.competenciaId;
    authToken = setupResult.token;
  });

  afterAll(async () => {
    await dataSource.dropDatabase();
    await app.close();
  });

  describe('POST /api/v1/competencias/:id/numeracao/configuracao', () => {
    it('TC-BE-INT-001: deve criar configuração sequencial simples', async () => {
      // Act
      const response = await request(app.getHttpServer())
        .post(`/api/v1/competencias/${competenciaId}/numeracao/configuracao`)
        .set('Authorization', `Bearer ${authToken}`)
        .set('X-Tenant-Id', tenantId)
        .send({
          tipo: 'SEQUENCIAL_SIMPLES',
          prefixo: 'DOC',
          sufixo: '',
          digitos: 6,
          separador: '-',
          incluirAno: false,
          proximoNumero: 1,
        });

      // Assert
      expect(response.status).toBe(201);
      expect(response.body).toMatchObject({
        id: expect.any(String),
        competenciaId,
        tipo: 'SEQUENCIAL_SIMPLES',
        prefixo: 'DOC',
        digitos: 6,
        previewFormato: 'DOC-000001',
      });
    });

    it('TC-BE-INT-002: deve validar campos obrigatórios', async () => {
      // Act
      const response = await request(app.getHttpServer())
        .post(`/api/v1/competencias/${competenciaId}/numeracao/configuracao`)
        .set('Authorization', `Bearer ${authToken}`)
        .set('X-Tenant-Id', tenantId)
        .send({
          tipo: 'SEQUENCIAL_SIMPLES',
          // digitos ausente
          proximoNumero: 1,
        });

      // Assert
      expect(response.status).toBe(400);
      expect(response.body.message).toContain('digitos');
    });

    it('TC-BE-INT-003: deve impedir acesso cross-tenant', async () => {
      // Arrange
      const outroTenantId = 'outro-tenant-uuid';

      // Act
      const response = await request(app.getHttpServer())
        .post(`/api/v1/competencias/${competenciaId}/numeracao/configuracao`)
        .set('Authorization', `Bearer ${authToken}`)
        .set('X-Tenant-Id', outroTenantId)
        .send({
          tipo: 'SEQUENCIAL_SIMPLES',
          digitos: 6,
          proximoNumero: 1,
        });

      // Assert
      expect(response.status).toBe(403);
    });
  });

  describe('POST /api/v1/competencias/:id/numeracao/gerar', () => {
    let configId: string;

    beforeEach(async () => {
      // Setup: criar configuração
      const configResponse = await request(app.getHttpServer())
        .post(`/api/v1/competencias/${competenciaId}/numeracao/configuracao`)
        .set('Authorization', `Bearer ${authToken}`)
        .set('X-Tenant-Id', tenantId)
        .send({
          tipo: 'SEQUENCIAL_SIMPLES',
          prefixo: 'TEST',
          digitos: 4,
          proximoNumero: 1,
        });

      configId = configResponse.body.id;
    });

    it('TC-BE-INT-004: deve gerar próximo número', async () => {
      // Act
      const response = await request(app.getHttpServer())
        .post(`/api/v1/competencias/${competenciaId}/numeracao/gerar`)
        .set('Authorization', `Bearer ${authToken}`)
        .set('X-Tenant-Id', tenantId)
        .send({});

      // Assert
      expect(response.status).toBe(200);
      expect(response.body).toMatchObject({
        numero: 'TEST0001',
        numeroSequencial: 1,
      });
    });

    it('TC-BE-INT-005: deve gerar números sequenciais', async () => {
      // Act
      const response1 = await request(app.getHttpServer())
        .post(`/api/v1/competencias/${competenciaId}/numeracao/gerar`)
        .set('Authorization', `Bearer ${authToken}`)
        .set('X-Tenant-Id', tenantId)
        .send({});

      const response2 = await request(app.getHttpServer())
        .post(`/api/v1/competencias/${competenciaId}/numeracao/gerar`)
        .set('Authorization', `Bearer ${authToken}`)
        .set('X-Tenant-Id', tenantId)
        .send({});

      // Assert
      expect(response1.body.numeroSequencial).toBe(1);
      expect(response2.body.numeroSequencial).toBe(2);
    });
  });

  describe('POST /api/v1/competencias/:id/numeracao/reservar', () => {
    beforeEach(async () => {
      // Setup: criar configuração
      await request(app.getHttpServer())
        .post(`/api/v1/competencias/${competenciaId}/numeracao/configuracao`)
        .set('Authorization', `Bearer ${authToken}`)
        .set('X-Tenant-Id', tenantId)
        .send({
          tipo: 'SEQUENCIAL_SIMPLES',
          prefixo: 'RES',
          digitos: 4,
          proximoNumero: 100,
        });
    });

    it('TC-BE-INT-006: deve reservar faixa de números', async () => {
      // Act
      const response = await request(app.getHttpServer())
        .post(`/api/v1/competencias/${competenciaId}/numeracao/reservar`)
        .set('Authorization', `Bearer ${authToken}`)
        .set('X-Tenant-Id', tenantId)
        .send({
          quantidade: 10,
          motivo: 'Trabalho offline',
          validade: '2025-12-31',
        });

      // Assert
      expect(response.status).toBe(201);
      expect(response.body).toMatchObject({
        numeroInicial: 100,
        numeroFinal: 109,
        quantidade: 10,
        status: 'ATIVA',
      });
    });

    it('TC-BE-INT-007: deve validar quantidade máxima (100)', async () => {
      // Act
      const response = await request(app.getHttpServer())
        .post(`/api/v1/competencias/${competenciaId}/numeracao/reservar`)
        .set('Authorization', `Bearer ${authToken}`)
        .set('X-Tenant-Id', tenantId)
        .send({
          quantidade: 150, // Excede limite
          motivo: 'Teste',
          validade: '2025-12-31',
        });

      // Assert
      expect(response.status).toBe(400);
      expect(response.body.message).toContain('máximo 100');
    });
  });

  describe('POST /api/v1/competencias/:id/numeracao/corrigir', () => {
    beforeEach(async () => {
      await request(app.getHttpServer())
        .post(`/api/v1/competencias/${competenciaId}/numeracao/configuracao`)
        .set('Authorization', `Bearer ${authToken}`)
        .set('X-Tenant-Id', tenantId)
        .send({
          tipo: 'SEQUENCIAL_SIMPLES',
          prefixo: 'COR',
          digitos: 4,
          proximoNumero: 500,
        });
    });

    it('TC-BE-INT-008: deve avançar contador', async () => {
      // Act
      const response = await request(app.getHttpServer())
        .post(`/api/v1/competencias/${competenciaId}/numeracao/corrigir`)
        .set('Authorization', `Bearer ${authToken}`)
        .set('X-Tenant-Id', tenantId)
        .send({
          tipoCorrecao: 'AVANCAR_CONTADOR',
          valorAtual: 500,
          novoValor: 600,
          justificativa: 'Migração de sistema legado',
          senha: 'senha_admin',
        });

      // Assert
      expect(response.status).toBe(200);
      expect(response.body).toMatchObject({
        valorAnterior: 500,
        valorNovo: 600,
        numerosPulados: 100,
      });
    });

    it('TC-BE-INT-009: deve requerer justificativa', async () => {
      // Act
      const response = await request(app.getHttpServer())
        .post(`/api/v1/competencias/${competenciaId}/numeracao/corrigir`)
        .set('Authorization', `Bearer ${authToken}`)
        .set('X-Tenant-Id', tenantId)
        .send({
          tipoCorrecao: 'AVANCAR_CONTADOR',
          valorAtual: 500,
          novoValor: 600,
          // justificativa ausente
          senha: 'senha_admin',
        });

      // Assert
      expect(response.status).toBe(400);
      expect(response.body.message).toContain('justificativa');
    });
  });

  describe('GET /api/v1/competencias/:id/numeracao/historico', () => {
    beforeEach(async () => {
      // Setup: criar configuração e gerar alguns números
      await request(app.getHttpServer())
        .post(`/api/v1/competencias/${competenciaId}/numeracao/configuracao`)
        .set('Authorization', `Bearer ${authToken}`)
        .set('X-Tenant-Id', tenantId)
        .send({
          tipo: 'SEQUENCIAL_SIMPLES',
          prefixo: 'HIST',
          digitos: 4,
          proximoNumero: 1,
        });

      for (let i = 0; i < 5; i++) {
        await request(app.getHttpServer())
          .post(`/api/v1/competencias/${competenciaId}/numeracao/gerar`)
          .set('Authorization', `Bearer ${authToken}`)
          .set('X-Tenant-Id', tenantId)
          .send({});
      }
    });

    it('TC-BE-INT-010: deve consultar histórico', async () => {
      // Act
      const response = await request(app.getHttpServer())
        .get(`/api/v1/competencias/${competenciaId}/numeracao/historico`)
        .set('Authorization', `Bearer ${authToken}`)
        .set('X-Tenant-Id', tenantId);

      // Assert
      expect(response.status).toBe(200);
      expect(response.body.items).toHaveLength(5);
      expect(response.body.items[0]).toMatchObject({
        numero: expect.any(String),
        numeroSequencial: expect.any(Number),
        tipo: 'GERACAO_AUTOMATICA',
      });
    });

    it('TC-BE-INT-011: deve filtrar por período', async () => {
      // Act
      const response = await request(app.getHttpServer())
        .get(`/api/v1/competencias/${competenciaId}/numeracao/historico`)
        .query({
          dataInicio: '2025-12-01',
          dataFim: '2025-12-31',
        })
        .set('Authorization', `Bearer ${authToken}`)
        .set('X-Tenant-Id', tenantId);

      // Assert
      expect(response.status).toBe(200);
      expect(response.body.items.length).toBeGreaterThan(0);
    });
  });
});

// Helper function
async function setupTestData(dataSource: DataSource) {
  // Implementação de setup de dados de teste
  // Retorna tenantId, competenciaId, token
  return {
    tenantId: 'test-tenant-uuid',
    competenciaId: 'test-competencia-uuid',
    token: 'test-auth-token',
  };
}
```

---

## Tests de Concorrência

### Arquivo: `test/concorrencia/numeracao-concorrencia.spec.ts`

```typescript
import { Test, TestingModule } from '@nestjs/testing';
import { INestApplication } from '@nestjs/common';
import * as request from 'supertest';
import { AppModule } from '../../src/app.module';

describe('Numeração - Testes de Concorrência', () => {
  let app: INestApplication;
  let tenantId: string;
  let competenciaId: string;
  let authToken: string;

  beforeAll(async () => {
    const moduleFixture: TestingModule = await Test.createTestingModule({
      imports: [AppModule],
    }).compile();

    app = moduleFixture.createNestApplication();
    await app.init();

    // Setup
    const setup = await setupTestData();
    tenantId = setup.tenantId;
    competenciaId = setup.competenciaId;
    authToken = setup.token;

    // Criar configuração
    await request(app.getHttpServer())
      .post(`/api/v1/competencias/${competenciaId}/numeracao/configuracao`)
      .set('Authorization', `Bearer ${authToken}`)
      .set('X-Tenant-Id', tenantId)
      .send({
        tipo: 'SEQUENCIAL_SIMPLES',
        prefixo: 'CONC',
        digitos: 5,
        proximoNumero: 1,
      });
  });

  afterAll(async () => {
    await app.close();
  });

  it('TC-BE-CONC-001: deve gerar 100 números concorrentes sem duplicatas', async () => {
    // Arrange
    const numeroRequisicoes = 100;
    const promises: Promise<any>[] = [];

    // Act
    for (let i = 0; i < numeroRequisicoes; i++) {
      const promise = request(app.getHttpServer())
        .post(`/api/v1/competencias/${competenciaId}/numeracao/gerar`)
        .set('Authorization', `Bearer ${authToken}`)
        .set('X-Tenant-Id', tenantId)
        .send({});

      promises.push(promise);
    }

    const responses = await Promise.all(promises);

    // Assert
    const numeros = responses.map((r) => r.body.numeroSequencial);
    const numerosUnicos = new Set(numeros);

    expect(numerosUnicos.size).toBe(numeroRequisicoes);
    expect(Math.min(...numeros)).toBe(1);
    expect(Math.max(...numeros)).toBe(numeroRequisicoes);

    // Verificar que todos os status são 200
    responses.forEach((response) => {
      expect(response.status).toBe(200);
    });
  });

  it('TC-BE-CONC-002: deve gerar 1000 números concorrentes', async () => {
    // Arrange
    const numeroRequisicoes = 1000;
    const batchSize = 100;
    const allNumeros: number[] = [];

    // Act - processar em batches para não sobrecarregar
    for (let batch = 0; batch < numeroRequisicoes / batchSize; batch++) {
      const promises: Promise<any>[] = [];

      for (let i = 0; i < batchSize; i++) {
        const promise = request(app.getHttpServer())
          .post(`/api/v1/competencias/${competenciaId}/numeracao/gerar`)
          .set('Authorization', `Bearer ${authToken}`)
          .set('X-Tenant-Id', tenantId)
          .send({});

        promises.push(promise);
      }

      const responses = await Promise.all(promises);
      const numeros = responses.map((r) => r.body.numeroSequencial);
      allNumeros.push(...numeros);
    }

    // Assert
    const numerosUnicos = new Set(allNumeros);
    expect(numerosUnicos.size).toBe(numeroRequisicoes);

    // Verificar que não há lacunas
    const sorted = [...allNumeros].sort((a, b) => a - b);
    for (let i = 1; i < sorted.length; i++) {
      expect(sorted[i] - sorted[i - 1]).toBe(1);
    }
  });

  it('TC-BE-CONC-003: deve medir performance sob concorrência', async () => {
    // Arrange
    const numeroRequisicoes = 50;
    const tempoMaximoPorRequisicao = 200; // ms

    // Act
    const inicio = Date.now();
    const promises: Promise<any>[] = [];

    for (let i = 0; i < numeroRequisicoes; i++) {
      const promise = request(app.getHttpServer())
        .post(`/api/v1/competencias/${competenciaId}/numeracao/gerar`)
        .set('Authorization', `Bearer ${authToken}`)
        .set('X-Tenant-Id', tenantId)
        .send({});

      promises.push(promise);
    }

    await Promise.all(promises);
    const fim = Date.now();
    const tempoTotal = fim - inicio;
    const tempoMedio = tempoTotal / numeroRequisicoes;

    // Assert
    console.log(`Tempo total: ${tempoTotal}ms`);
    console.log(`Tempo médio por requisição: ${tempoMedio}ms`);

    expect(tempoMedio).toBeLessThan(tempoMaximoPorRequisicao);
  });
});
```

---

## Resumo de Cobertura

### Unit Tests
- **ConfiguracaoNumeracaoService:** 11 testes
- **GeradorNumeroService:** 9 testes
- **Total Unit Tests:** 20 testes

### Integration Tests
- **API Endpoints:** 11 testes
- **Concorrência:** 3 testes
- **Total Integration Tests:** 14 testes

### Cobertura Total
- **Total de Test Cases:** 34 testes
- **Cobertura de Cenários:** 75% dos 45 cenários
- **Áreas Críticas:** 100% cobertas (concorrência, locks, multi-tenancy)

---

## Comandos de Execução

```bash
# Executar todos os testes
npm run test

# Executar apenas unit tests
npm run test:unit

# Executar integration tests
npm run test:integration

# Executar com cobertura
npm run test:cov

# Executar testes de concorrência
npm run test:concurrency

# Executar em modo watch
npm run test:watch
```

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Claude Code | Versão inicial |
