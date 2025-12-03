# Massa de Teste E2E - RF005

**Versão:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF005 - Gestão de Séries (Acervos)
**Tipo:** Seeds, Fixtures e Database Setup
**Status:** Planejamento

---

## Estrutura de Seeds E2E

### Organização de Arquivos

```
cypress/
├── fixtures/
│   ├── series/
│   │   ├── serie-sede.json
│   │   ├── serie-distrito.json
│   │   ├── serie-incorporado.json
│   │   └── lista-series.json
│   ├── competencias/
│   │   └── competencia-notas.json
│   └── usuarios/
│       └── usuario-admin.json
└── support/
    └── database/
        ├── seeds.ts
        └── reset.ts
```

---

## Fixtures JSON

### Fixture: Usuário Admin (`cypress/fixtures/usuarios/usuario-admin.json`)

```json
{
  "id": "user-admin-e2e",
  "nome": "Admin E2E",
  "email": "admin@cartorio.com.br",
  "senha": "$2b$10$XYZ...",
  "role": "ADMIN",
  "status": "ATIVO",
  "criadoEm": "2024-01-01T10:00:00Z"
}
```

### Fixture: Competência NOTAS (`cypress/fixtures/competencias/competencia-notas.json`)

```json
{
  "id": "comp-001",
  "codigo": "NOTAS",
  "nome": "Tabelionato de Notas",
  "tipo": "NOTAS",
  "status": "ATIVO",
  "cns": "123456",
  "uf": "SP",
  "municipio": "São Paulo",
  "criadoEm": "2024-01-01T10:00:00Z",
  "criadoPor": "user-admin-e2e"
}
```

### Fixture: Série SEDE (`cypress/fixtures/series/serie-sede.json`)

```json
{
  "id": "serie-sede-e2e",
  "competenciaId": "comp-001",
  "codigo": "SEDE",
  "nome": "Série Principal",
  "descricao": "Acervo principal do cartório de notas",
  "tipo": "SEDE",
  "status": "ATIVO",
  "isPadrao": true,
  "cor": "#4CAF50",
  "responsavel": null,
  "metadata": null,
  "observacoes": null,
  "estatisticas": {
    "totalLivros": 0,
    "livrosAbertos": 0,
    "ultimoAto": null
  },
  "criadoEm": "2024-01-15T10:00:00Z",
  "criadoPor": "user-admin-e2e",
  "atualizadoEm": "2024-01-15T10:00:00Z"
}
```

### Fixture: Série DISTRITO (`cypress/fixtures/series/serie-distrito.json`)

```json
{
  "id": "serie-distrito-e2e",
  "competenciaId": "comp-001",
  "codigo": "DISTRITO",
  "nome": "Distrito de Vila Nova",
  "descricao": "Acervo do distrito anexado",
  "tipo": "DISTRITO",
  "status": "ATIVO",
  "isPadrao": false,
  "cor": "#2196F3",
  "responsavel": null,
  "metadata": {
    "nomeDistrito": "Vila Nova",
    "dataAnexacao": "2010-05-20",
    "portaria": "Portaria CNJ 123/2010"
  },
  "observacoes": null,
  "estatisticas": {
    "totalLivros": 0,
    "livrosAbertos": 0,
    "ultimoAto": null
  },
  "criadoEm": "2024-03-10T11:00:00Z",
  "criadoPor": "user-admin-e2e",
  "atualizadoEm": "2024-03-10T11:00:00Z"
}
```

### Fixture: Série INCORPORADO (`cypress/fixtures/series/serie-incorporado.json`)

```json
{
  "id": "serie-incorporado-e2e",
  "competenciaId": "comp-001",
  "codigo": "INC-2OFICIO",
  "nome": "Incorporação 2º Ofício",
  "descricao": "Acervo incorporado do cartório extinto",
  "tipo": "INCORPORADO",
  "status": "ATIVO",
  "isPadrao": false,
  "cor": "#FF9800",
  "responsavel": null,
  "metadata": {
    "cartorioOrigem": "2º Ofício de Notas de São Paulo",
    "cnsOrigem": "654321",
    "dataIncorporacao": "2022-08-15",
    "motivo": "Extinção por aposentadoria do titular"
  },
  "observacoes": null,
  "estatisticas": {
    "totalLivros": 0,
    "livrosAbertos": 0,
    "ultimoAto": null
  },
  "criadoEm": "2022-08-20T09:00:00Z",
  "criadoPor": "user-admin-e2e",
  "atualizadoEm": "2022-08-20T09:00:00Z"
}
```

### Fixture: Lista de Séries (`cypress/fixtures/series/lista-series.json`)

```json
{
  "success": true,
  "data": [
    {
      "id": "serie-sede-e2e",
      "competenciaId": "comp-001",
      "codigo": "SEDE",
      "nome": "Série Principal",
      "tipo": "SEDE",
      "status": "ATIVO",
      "isPadrao": true,
      "cor": "#4CAF50",
      "estatisticas": {
        "totalLivros": 5,
        "livrosAbertos": 2,
        "ultimoAto": "2025-11-30T14:30:00Z"
      }
    },
    {
      "id": "serie-distrito-e2e",
      "competenciaId": "comp-001",
      "codigo": "DISTRITO",
      "nome": "Distrito de Vila Nova",
      "tipo": "DISTRITO",
      "status": "ATIVO",
      "isPadrao": false,
      "cor": "#2196F3",
      "metadata": {
        "nomeDistrito": "Vila Nova",
        "dataAnexacao": "2010-05-20",
        "portaria": "Portaria CNJ 123/2010"
      },
      "estatisticas": {
        "totalLivros": 2,
        "livrosAbertos": 1,
        "ultimoAto": "2025-11-25T09:15:00Z"
      }
    },
    {
      "id": "serie-arquivo-e2e",
      "competenciaId": "comp-001",
      "codigo": "ARQUIVO",
      "nome": "Arquivo Histórico",
      "tipo": "ARQUIVO",
      "status": "INATIVO",
      "isPadrao": false,
      "cor": "#9E9E9E",
      "estatisticas": {
        "totalLivros": 10,
        "livrosAbertos": 0,
        "ultimoAto": "2020-12-31T23:59:00Z"
      }
    }
  ],
  "metadata": {
    "total": 3,
    "ativas": 2,
    "inativas": 1,
    "seriePadrao": "serie-sede-e2e"
  }
}
```

---

## Database Seeds

### Arquivo: `cypress/support/database/seeds.ts`

```typescript
import { Pool } from 'pg';

const pool = new Pool({
  host: process.env.DB_HOST || 'localhost',
  port: parseInt(process.env.DB_PORT || '5432'),
  database: process.env.DB_NAME_E2E || 'ged_e2e',
  user: process.env.DB_USER || 'postgres',
  password: process.env.DB_PASSWORD || 'postgres',
});

export async function seedDatabase() {
  const client = await pool.connect();

  try {
    await client.query('BEGIN');

    // 1. Limpar dados existentes (ordem importa por FK)
    await client.query('TRUNCATE atos CASCADE');
    await client.query('TRUNCATE livros_historico CASCADE');
    await client.query('TRUNCATE series_transferencias CASCADE');
    await client.query('TRUNCATE livros CASCADE');
    await client.query('TRUNCATE series CASCADE');
    await client.query('TRUNCATE competencias CASCADE');
    await client.query('TRUNCATE usuarios CASCADE');

    // 2. Inserir usuário admin
    await client.query(`
      INSERT INTO usuarios (id, nome, email, senha, role, status, criado_em)
      VALUES (
        'user-admin-e2e',
        'Admin E2E',
        'admin@cartorio.com.br',
        '$2b$10$XYZ...', -- senha hasheada: Admin@123
        'ADMIN',
        'ATIVO',
        NOW()
      )
    `);

    // 3. Inserir competência
    await client.query(`
      INSERT INTO competencias (
        id, codigo, nome, tipo, status, cns, uf, municipio,
        criado_em, criado_por
      )
      VALUES (
        'comp-001',
        'NOTAS',
        'Tabelionato de Notas',
        'NOTAS',
        'ATIVO',
        '123456',
        'SP',
        'São Paulo',
        NOW(),
        'user-admin-e2e'
      )
    `);

    // 4. Inserir série SEDE (padrão)
    await client.query(`
      INSERT INTO series (
        id, competencia_id, codigo, nome, descricao, tipo, status,
        is_padrao, cor, criado_em, criado_por, atualizado_em
      )
      VALUES (
        'serie-sede-e2e',
        'comp-001',
        'SEDE',
        'Série Principal',
        'Acervo principal do cartório de notas',
        'SEDE',
        'ATIVO',
        true,
        '#4CAF50',
        NOW(),
        'user-admin-e2e',
        NOW()
      )
    `);

    // 5. Inserir série DISTRITO
    await client.query(`
      INSERT INTO series (
        id, competencia_id, codigo, nome, descricao, tipo, status,
        is_padrao, cor, metadata, criado_em, criado_por, atualizado_em
      )
      VALUES (
        'serie-distrito-e2e',
        'comp-001',
        'DISTRITO',
        'Distrito de Vila Nova',
        'Acervo do distrito anexado',
        'DISTRITO',
        'ATIVO',
        false,
        '#2196F3',
        '{"nomeDistrito": "Vila Nova", "dataAnexacao": "2010-05-20", "portaria": "Portaria CNJ 123/2010"}'::jsonb,
        NOW(),
        'user-admin-e2e',
        NOW()
      )
    `);

    // 6. Inserir série ARQUIVO (inativa)
    await client.query(`
      INSERT INTO series (
        id, competencia_id, codigo, nome, descricao, tipo, status,
        is_padrao, cor, criado_em, criado_por, atualizado_em,
        desativado_em, desativado_por, motivo_desativacao
      )
      VALUES (
        'serie-arquivo-e2e',
        'comp-001',
        'ARQUIVO',
        'Arquivo Histórico',
        'Livros arquivados e findos',
        'ARQUIVO',
        'INATIVO',
        false,
        '#9E9E9E',
        NOW(),
        'user-admin-e2e',
        NOW(),
        NOW(),
        'user-admin-e2e',
        'Arquivamento permanente'
      )
    `);

    await client.query('COMMIT');
    console.log('✓ Database seeded successfully for E2E tests');
  } catch (error) {
    await client.query('ROLLBACK');
    console.error('✗ Error seeding database:', error);
    throw error;
  } finally {
    client.release();
  }
}

export async function resetDatabase() {
  const client = await pool.connect();

  try {
    await client.query('BEGIN');

    await client.query('TRUNCATE atos CASCADE');
    await client.query('TRUNCATE livros_historico CASCADE');
    await client.query('TRUNCATE series_transferencias CASCADE');
    await client.query('TRUNCATE livros CASCADE');
    await client.query('TRUNCATE series CASCADE');
    await client.query('TRUNCATE competencias CASCADE');
    await client.query('TRUNCATE usuarios CASCADE');

    await client.query('COMMIT');
    console.log('✓ Database reset successfully');
  } catch (error) {
    await client.query('ROLLBACK');
    console.error('✗ Error resetting database:', error);
    throw error;
  } finally {
    client.release();
  }
}

export async function closePool() {
  await pool.end();
}
```

---

## Cypress Tasks para Database

### Arquivo: `cypress.config.ts` (atualizado)

```typescript
import { defineConfig } from 'cypress';
import { seedDatabase, resetDatabase, closePool } from './cypress/support/database/seeds';

export default defineConfig({
  e2e: {
    baseUrl: 'http://localhost:3000',
    setupNodeEvents(on, config) {
      // Database tasks
      on('task', {
        'db:seed': async () => {
          await seedDatabase();
          return null;
        },

        'db:reset': async () => {
          await resetDatabase();
          return null;
        },

        'db:seed:reset': async () => {
          await resetDatabase();
          await seedDatabase();
          return null;
        },
      });

      // Cleanup ao terminar
      on('after:run', async () => {
        await closePool();
      });

      return config;
    },
  },
});
```

---

## Seeds Específicos por Cenário

### Seed: Competência Sem Séries

```typescript
export async function seedCompetenciaSemSeries() {
  const client = await pool.connect();

  try {
    await client.query('BEGIN');

    // Limpar séries da competência
    await client.query("DELETE FROM series WHERE competencia_id = 'comp-001'");

    await client.query('COMMIT');
  } catch (error) {
    await client.query('ROLLBACK');
    throw error;
  } finally {
    client.release();
  }
}
```

### Seed: Série com Livros Abertos

```typescript
export async function seedSerieComLivrosAbertos() {
  const client = await pool.connect();

  try {
    await client.query('BEGIN');

    // Criar série
    const serieResult = await client.query(`
      INSERT INTO series (
        id, competencia_id, codigo, nome, tipo, status, is_padrao,
        criado_em, criado_por
      )
      VALUES (
        'serie-com-livros-e2e',
        'comp-001',
        'COM-LIVROS',
        'Série com Livros Abertos',
        'SEDE',
        'ATIVO',
        false,
        NOW(),
        'user-admin-e2e'
      )
      RETURNING id
    `);

    const serieId = serieResult.rows[0].id;

    // Criar 2 livros abertos
    for (let i = 1; i <= 2; i++) {
      await client.query(`
        INSERT INTO livros (
          id, serie_id, numero, tipo, folhas_total, folhas_utilizadas,
          status, data_abertura, criado_em
        )
        VALUES (
          'livro-aberto-${i}',
          $1,
          $2,
          'Notas',
          100,
          ${i * 20},
          'ABERTO',
          NOW(),
          NOW()
        )
      `, [serieId, String(i).padStart(3, '0')]);
    }

    await client.query('COMMIT');
  } catch (error) {
    await client.query('ROLLBACK');
    throw error;
  } finally {
    client.release();
  }
}
```

### Seed: Cenário de Transferência

```typescript
export async function seedCenarioTransferencia() {
  const client = await pool.connect();

  try {
    await client.query('BEGIN');

    // Criar série origem com 5 livros
    await client.query(`
      INSERT INTO series (
        id, competencia_id, codigo, nome, tipo, status, criado_em, criado_por
      )
      VALUES (
        'serie-origem-transf',
        'comp-001',
        'ORIGEM',
        'Série Origem',
        'SEDE',
        'ATIVO',
        NOW(),
        'user-admin-e2e'
      )
    `);

    for (let i = 1; i <= 5; i++) {
      await client.query(`
        INSERT INTO livros (
          id, serie_id, numero, tipo, folhas_total, folhas_utilizadas,
          status, data_abertura, criado_em
        )
        VALUES (
          'livro-origem-${i}',
          'serie-origem-transf',
          $1,
          'Notas',
          100,
          0,
          'ABERTO',
          NOW(),
          NOW()
        )
      `, [String(i).padStart(3, '0')]);
    }

    // Criar série destino vazia
    await client.query(`
      INSERT INTO series (
        id, competencia_id, codigo, nome, tipo, status, criado_em, criado_por
      )
      VALUES (
        'serie-destino-transf',
        'comp-001',
        'DESTINO',
        'Série Destino',
        'DISTRITO',
        'ATIVO',
        NOW(),
        'user-admin-e2e'
      )
    `);

    await client.query('COMMIT');
  } catch (error) {
    await client.query('ROLLBACK');
    throw error;
  } finally {
    client.release();
  }
}
```

---

## Uso em Testes Cypress

### Exemplo: Usar Seed Antes do Teste

```typescript
describe('Criar Primeira Série', () => {
  before(() => {
    // Resetar e popular banco
    cy.task('db:seed:reset');
  });

  beforeEach(() => {
    cy.loginAdmin();
  });

  it('deve criar primeira série', () => {
    // Limpar séries apenas da competência
    cy.clearSeries('comp-001');

    // Resto do teste...
  });
});
```

### Exemplo: Usar Seed Específico

```typescript
describe('Desativar Série com Livros Abertos', () => {
  before(() => {
    cy.task('db:seed:reset');
    cy.task('db:seed:livros-abertos');
  });

  it('deve bloquear desativação', () => {
    // Teste...
  });
});
```

---

## Fixtures para Intercepts

### Uso de Fixtures em Intercepts

```typescript
describe('Listar Séries', () => {
  it('deve exibir lista de séries', () => {
    // Interceptar com fixture
    cy.intercept('GET', '**/api/v1/competencias/*/series', {
      fixture: 'series/lista-series.json',
    }).as('getSeries');

    cy.visit('/competencias/comp-001/series');

    cy.wait('@getSeries');

    cy.get('[data-testid="serie-card"]').should('have.length', 3);
  });
});
```

### Modificar Fixture Dinamicamente

```typescript
it('deve exibir competência sem séries', () => {
  cy.fixture('series/lista-series.json').then((data) => {
    const emptyData = {
      ...data,
      data: [],
      metadata: {
        total: 0,
        ativas: 0,
        inativas: 0,
        seriePadrao: null,
      },
    };

    cy.intercept('GET', '**/api/v1/competencias/*/series', emptyData).as(
      'getSeries'
    );
  });

  cy.visit('/competencias/comp-001/series');

  cy.wait('@getSeries');

  cy.get('[data-testid="empty-state"]').should('be.visible');
});
```

---

## Scripts de Setup do Ambiente E2E

### Package.json Scripts

```json
{
  "scripts": {
    "e2e": "cypress open",
    "e2e:run": "cypress run",
    "e2e:seed": "ts-node cypress/support/database/seeds.ts",
    "e2e:reset": "ts-node cypress/support/database/reset.ts",
    "e2e:setup": "npm run e2e:reset && npm run e2e:seed",
    "test:e2e": "npm run e2e:setup && npm run e2e:run"
  }
}
```

### Standalone Seed Script (`cypress/support/database/run-seed.ts`)

```typescript
import { seedDatabase, closePool } from './seeds';

async function run() {
  try {
    console.log('Starting database seeding...');
    await seedDatabase();
    console.log('Seeding completed successfully!');
  } catch (error) {
    console.error('Seeding failed:', error);
    process.exit(1);
  } finally {
    await closePool();
  }
}

run();
```

---

## Docker Compose para E2E

### Arquivo: `docker-compose.e2e.yml`

```yaml
version: '3.8'

services:
  postgres-e2e:
    image: postgres:15
    container_name: ged-postgres-e2e
    environment:
      POSTGRES_DB: ged_e2e
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: postgres
    ports:
      - '5433:5432'
    volumes:
      - postgres-e2e-data:/var/lib/postgresql/data
    healthcheck:
      test: ['CMD-SHELL', 'pg_isready -U postgres']
      interval: 5s
      timeout: 5s
      retries: 5

  backend-e2e:
    build:
      context: ./backend
      dockerfile: Dockerfile
    container_name: ged-backend-e2e
    environment:
      NODE_ENV: test
      DATABASE_URL: postgresql://postgres:postgres@postgres-e2e:5432/ged_e2e
      JWT_SECRET: e2e-test-secret
      PORT: 3001
    ports:
      - '3001:3001'
    depends_on:
      postgres-e2e:
        condition: service_healthy
    command: npm run start:e2e

  frontend-e2e:
    build:
      context: ./frontend
      dockerfile: Dockerfile
    container_name: ged-frontend-e2e
    environment:
      REACT_APP_API_URL: http://localhost:3001
    ports:
      - '3000:3000'
    depends_on:
      - backend-e2e
    command: npm run start

volumes:
  postgres-e2e-data:
```

### Comandos Docker

```bash
# Iniciar ambiente E2E
docker-compose -f docker-compose.e2e.yml up -d

# Executar seeds
docker-compose -f docker-compose.e2e.yml exec backend-e2e npm run db:seed

# Executar testes
npm run e2e:run

# Parar ambiente
docker-compose -f docker-compose.e2e.yml down
```

---

## Variáveis de Ambiente E2E

### Arquivo: `.env.e2e`

```env
# Database
DB_HOST=localhost
DB_PORT=5433
DB_NAME_E2E=ged_e2e
DB_USER=postgres
DB_PASSWORD=postgres

# API
API_URL=http://localhost:3001
JWT_SECRET=e2e-test-secret

# Frontend
REACT_APP_API_URL=http://localhost:3001

# Cypress
CYPRESS_BASE_URL=http://localhost:3000
CYPRESS_API_URL=http://localhost:3001
CYPRESS_ADMIN_EMAIL=admin@cartorio.com.br
CYPRESS_ADMIN_PASSWORD=Admin@123
```

---

## Checklist de Setup E2E

### Antes de Executar Testes

- [ ] Banco de dados E2E criado
- [ ] Migrations executadas
- [ ] Seeds carregados
- [ ] Backend rodando na porta 3001
- [ ] Frontend rodando na porta 3000
- [ ] Variáveis de ambiente configuradas
- [ ] Fixtures atualizadas
- [ ] Docker containers saudáveis (se usando Docker)

### Comandos de Verificação

```bash
# Verificar banco
psql -h localhost -p 5433 -U postgres -d ged_e2e -c "\dt"

# Verificar backend
curl http://localhost:3001/health

# Verificar frontend
curl http://localhost:3000

# Verificar seeds
psql -h localhost -p 5433 -U postgres -d ged_e2e -c "SELECT COUNT(*) FROM series;"
```

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Testing | Versão inicial com seeds e fixtures completos |
