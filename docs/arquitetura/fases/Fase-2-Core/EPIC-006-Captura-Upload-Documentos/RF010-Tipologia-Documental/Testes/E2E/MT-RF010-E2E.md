# Massa de Teste E2E - RF010

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF010 - Tipologia Documental
**TC Relacionado:** TC-RF010-E2E
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Usuarios E2E | 2 | MT-E2E-ADMIN, MT-E2E-OPERADOR |
| Tipologias E2E | 6 | Distribuidas entre tenants |
| Documentos E2E | 3 | Para testes de conversao |
| Livros E2E | 2 | Para atos de livro |

---

## Principio de Massa E2E

> **E2E usa dados REAIS no banco de dados.**
> Scripts de seed/reset garantem estado consistente.

---

## Usuarios E2E

### MT-E2E-ADMIN - Admin Tenant A

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-ADMIN |
| **UUID** | 550e8400-e29b-41d4-a716-446655440010 |
| **Tenant** | 550e8400-e29b-41d4-a716-446655440000 |
| **Email** | admin@cartorio-a.com.br |
| **Senha** | Admin@123 |
| **Nome** | Administrador Cartorio A |
| **Roles** | ["Admin", "Operador"] |

**Uso:** Testes de criacao, edicao, CRUD completo de tipologias

---

### MT-E2E-OPERADOR - Operador Tenant A

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-OPERADOR |
| **UUID** | 550e8400-e29b-41d4-a716-446655440020 |
| **Tenant** | 550e8400-e29b-41d4-a716-446655440000 |
| **Email** | operador@cartorio-a.com.br |
| **Senha** | Oper@123 |
| **Nome** | Operador Cartorio A |
| **Roles** | ["Operador"] |

**Uso:** Teste de RBAC (nao pode criar tipologias)

---

## Tipologias E2E

### MT-E2E-TIPO-SEM-USO - Tipologia sem documentos

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-TIPO-SEM-USO |
| **UUID** | 650e8400-e29b-41d4-a716-446655440020 |
| **Tenant** | 550e8400-e29b-41d4-a716-446655440000 |
| **Codigo** | ATO_TESTE_SEM_USO |
| **Nome** | Ato Teste Sem Uso |
| **Categoria** | ATO_LIVRO |
| **Documentos** | 0 |

**Uso:** Teste de desativacao de tipologia

```sql
INSERT INTO tipologias (id, tenant_id, codigo, nome, categoria, ativo, created_at)
VALUES (
  '650e8400-e29b-41d4-a716-446655440020',
  '550e8400-e29b-41d4-a716-446655440000',
  'ATO_TESTE_SEM_USO',
  'Ato Teste Sem Uso',
  'ATO_LIVRO',
  true,
  NOW()
);
```

---

### MT-E2E-TIPO-EM-USO - Tipologia com documentos

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-TIPO-EM-USO |
| **UUID** | 650e8400-e29b-41d4-a716-446655440001 |
| **Codigo** | ATO_NASCIMENTO |
| **Nome** | Ato de Nascimento |
| **Documentos** | 5 |

**Uso:** Teste de bloqueio de exclusao

```sql
-- Tipologia ja criada em MT-RF010-Backend
-- Adicionar documentos vinculados
INSERT INTO documentos (id, tenant_id, tipologia_id, nome, status, created_at)
SELECT
  gen_random_uuid(),
  '550e8400-e29b-41d4-a716-446655440000',
  '650e8400-e29b-41d4-a716-446655440001',
  'Documento ' || i,
  'ATIVO',
  NOW()
FROM generate_series(1, 5) AS i;
```

---

### MT-E2E-TIPO-METADADOS - Tipologia com metadados obrigatorios

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-TIPO-METADADOS |
| **UUID** | 650e8400-e29b-41d4-a716-446655440001 |
| **Codigo** | ATO_NASCIMENTO |
| **Metadados** | 3 obrigatorios |

```sql
UPDATE tipologias
SET metadados_config = '[
  {
    "campo": "nome_nascido",
    "tipo": "texto",
    "obrigatorio": true,
    "descricao": "Nome completo do nascido"
  },
  {
    "campo": "data_nascimento",
    "tipo": "data",
    "obrigatorio": true,
    "descricao": "Data de nascimento"
  },
  {
    "campo": "nome_mae",
    "tipo": "texto",
    "obrigatorio": true,
    "descricao": "Nome completo da mae"
  }
]'::jsonb
WHERE id = '650e8400-e29b-41d4-a716-446655440001';
```

---

### MT-E2E-TIPO-TENANT-B - Tipologia de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-TIPO-TENANT-B |
| **UUID** | 650e8400-e29b-41d4-a716-446655449999 |
| **Tenant** | 550e8400-e29b-41d4-a716-446655440001 (Tenant B) |
| **Codigo** | ATO_TENANT_B |
| **Nome** | Ato do Tenant B |

**Uso:** Teste de bloqueio cross-tenant

```sql
INSERT INTO tipologias (id, tenant_id, codigo, nome, categoria, ativo, created_at)
VALUES (
  '650e8400-e29b-41d4-a716-446655449999',
  '550e8400-e29b-41d4-a716-446655440001',
  'ATO_TENANT_B',
  'Ato do Tenant B',
  'ATO_LIVRO',
  true,
  NOW()
);
```

---

## Documentos E2E

### MT-E2E-DOC-PASTA - Documento de Pasta para conversao

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-DOC-PASTA |
| **UUID** | 850e8400-e29b-41d4-a716-446655440010 |
| **Tipologia** | DOC_COMPROVANTE |
| **Categoria** | DOCUMENTO_PASTA |
| **Status** | ATIVO |
| **Assinado** | false |

**Uso:** Teste de conversao para ato de livro

```sql
INSERT INTO documentos (id, tenant_id, tipologia_id, nome, arquivo_path, status, assinado, created_at)
VALUES (
  '850e8400-e29b-41d4-a716-446655440010',
  '550e8400-e29b-41d4-a716-446655440000',
  '650e8400-e29b-41d4-a716-446655440012',
  'Comprovante de Residencia - Conversao',
  '/storage/comprovante-conversao.pdf',
  'ATIVO',
  false,
  NOW()
);
```

---

### MT-E2E-DOC-ATO-ASSINADO - Ato assinado (nao conversivel)

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-DOC-ATO-ASSINADO |
| **UUID** | 850e8400-e29b-41d4-a716-446655440011 |
| **Tipologia** | ATO_NASCIMENTO |
| **Categoria** | ATO_LIVRO |
| **Assinado** | true |

**Uso:** Teste de bloqueio de conversao

```sql
INSERT INTO documentos (id, tenant_id, tipologia_id, nome, arquivo_path, status, assinado, created_at)
VALUES (
  '850e8400-e29b-41d4-a716-446655440011',
  '550e8400-e29b-41d4-a716-446655440000',
  '650e8400-e29b-41d4-a716-446655440001',
  'Ato de Nascimento - Assinado',
  '/storage/ato-assinado.pdf',
  'ATIVO',
  true,
  NOW()
);
```

---

## Livros E2E

### MT-E2E-LIVRO - Livro aberto para atos

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-LIVRO |
| **UUID** | 550e8400-e29b-41d4-a716-446655440100 |
| **Numero** | 1 |
| **Tipo** | ESCRITURAS |
| **Status** | ABERTO |

```sql
INSERT INTO livros (id, tenant_id, numero, competencia, tipo, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440100',
  '550e8400-e29b-41d4-a716-446655440000',
  1,
  'NOTAS',
  'ESCRITURAS',
  'ABERTO',
  NOW()
);
```

---

## Cypress Commands

### Login Command

```typescript
Cypress.Commands.add('login', (email: string, password: string) => {
  cy.session([email], () => {
    cy.visit('/login');
    cy.get('[data-testid="email-input"]').type(email);
    cy.get('[data-testid="password-input"]').type(password);
    cy.get('[data-testid="login-button"]').click();
    cy.url().should('include', '/dashboard');
  });
});
```

---

### DB Query Command

```typescript
Cypress.Commands.add('dbQuery', (query: string, values?: any[]) => {
  return cy.task('db:query', { query, values });
});

// cypress/plugins/index.ts
const { Pool } = require('pg');

const pool = new Pool({
  host: process.env.DB_HOST || 'localhost',
  port: process.env.DB_PORT || 5432,
  database: process.env.DB_NAME || 'ged_test',
  user: process.env.DB_USER || 'postgres',
  password: process.env.DB_PASSWORD || 'postgres'
});

module.exports = (on, config) => {
  on('task', {
    'db:query': async ({ query, values }) => {
      const client = await pool.connect();
      try {
        const result = await client.query(query, values);
        return result;
      } finally {
        client.release();
      }
    }
  });
};
```

---

## Scripts de Seed

### seed-e2e.sql

```sql
-- ================================================
-- SEED E2E - RF010
-- ================================================

-- Limpar dados E2E anteriores
DELETE FROM documentos WHERE tenant_id = '550e8400-e29b-41d4-a716-446655440000';
DELETE FROM tipologias WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001'
);
DELETE FROM livros WHERE tenant_id = '550e8400-e29b-41d4-a716-446655440000';

-- Inserir Livros
INSERT INTO livros (id, tenant_id, numero, competencia, tipo, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440100', '550e8400-e29b-41d4-a716-446655440000', 1, 'NOTAS', 'ESCRITURAS', 'ABERTO', NOW());

-- Inserir Tipologias
INSERT INTO tipologias (id, tenant_id, codigo, nome, categoria, ativo, metadados_config, created_at) VALUES
-- Tenant A
('650e8400-e29b-41d4-a716-446655440001', '550e8400-e29b-41d4-a716-446655440000', 'ATO_NASCIMENTO', 'Ato de Nascimento', 'ATO_LIVRO', true,
 '[{"campo":"nome_nascido","tipo":"texto","obrigatorio":true},{"campo":"data_nascimento","tipo":"data","obrigatorio":true},{"campo":"nome_mae","tipo":"texto","obrigatorio":true}]'::jsonb, NOW()),
('650e8400-e29b-41d4-a716-446655440012', '550e8400-e29b-41d4-a716-446655440000', 'DOC_COMPROVANTE', 'Comprovante de Residencia', 'DOCUMENTO_PASTA', true, '[]'::jsonb, NOW()),
('650e8400-e29b-41d4-a716-446655440020', '550e8400-e29b-41d4-a716-446655440000', 'ATO_TESTE_SEM_USO', 'Ato Teste Sem Uso', 'ATO_LIVRO', true, '[]'::jsonb, NOW()),
-- Tenant B
('650e8400-e29b-41d4-a716-446655449999', '550e8400-e29b-41d4-a716-446655440001', 'ATO_TENANT_B', 'Ato do Tenant B', 'ATO_LIVRO', true, '[]'::jsonb, NOW());

-- Inserir Documentos
INSERT INTO documentos (id, tenant_id, tipologia_id, nome, arquivo_path, status, assinado, created_at) VALUES
-- Documento de pasta para conversao
('850e8400-e29b-41d4-a716-446655440010', '550e8400-e29b-41d4-a716-446655440000', '650e8400-e29b-41d4-a716-446655440012', 'Comprovante de Residencia - Conversao', '/storage/comprovante-conversao.pdf', 'ATIVO', false, NOW()),
-- Ato assinado (nao conversivel)
('850e8400-e29b-41d4-a716-446655440011', '550e8400-e29b-41d4-a716-446655440000', '650e8400-e29b-41d4-a716-446655440001', 'Ato de Nascimento - Assinado', '/storage/ato-assinado.pdf', 'ATIVO', true, NOW());

-- Criar 5 documentos vinculados ao ATO_NASCIMENTO (para teste de exclusao)
INSERT INTO documentos (id, tenant_id, tipologia_id, nome, arquivo_path, status, assinado, created_at)
SELECT
  gen_random_uuid(),
  '550e8400-e29b-41d4-a716-446655440000',
  '650e8400-e29b-41d4-a716-446655440001',
  'Documento ' || i,
  '/storage/documento-' || i || '.pdf',
  'ATIVO',
  false,
  NOW()
FROM generate_series(1, 5) AS i;
```

---

## Configuracao do Ambiente

### cypress.config.ts

```typescript
import { defineConfig } from 'cypress';

export default defineConfig({
  e2e: {
    baseUrl: 'http://localhost:3000',
    supportFile: 'cypress/support/e2e.ts',
    specPattern: 'cypress/e2e/rf010/**/*.cy.{js,jsx,ts,tsx}',
    viewportWidth: 1280,
    viewportHeight: 720,
    video: true,
    screenshotOnRunFailure: true,
    defaultCommandTimeout: 10000,
    env: {
      DB_HOST: 'localhost',
      DB_PORT: 5432,
      DB_NAME: 'ged_test',
      DB_USER: 'postgres',
      DB_PASSWORD: 'postgres'
    },
    setupNodeEvents(on, config) {
      require('./cypress/plugins')(on, config);
      return config;
    }
  }
});
```

---

## Fixtures

### tipologias.json

```json
{
  "atoNascimento": {
    "codigo": "ATO_NASCIMENTO",
    "nome": "Ato de Nascimento",
    "categoria": "ATO_LIVRO",
    "metadados": [
      { "campo": "nome_nascido", "tipo": "texto", "obrigatorio": true },
      { "campo": "data_nascimento", "tipo": "data", "obrigatorio": true },
      { "campo": "nome_mae", "tipo": "texto", "obrigatorio": true }
    ]
  },
  "documentoPasta": {
    "codigo": "DOC_COMPROVANTE",
    "nome": "Comprovante de Residencia",
    "categoria": "DOCUMENTO_PASTA",
    "tempo_retencao_anos": 2
  }
}
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-E2E-ADMIN | TC-E2E-01 a TC-E2E-08 | Usuario admin principal |
| MT-E2E-OPERADOR | TC-E2E-10 | Teste de RBAC |
| MT-E2E-TIPO-SEM-USO | TC-E2E-03 | Desativacao de tipologia |
| MT-E2E-TIPO-EM-USO | TC-E2E-06 | Bloqueio de exclusao |
| MT-E2E-TIPO-METADADOS | TC-E2E-07 | Validacao de metadados |
| MT-E2E-DOC-PASTA | TC-E2E-08 | Conversao de tipo |
| MT-E2E-TIPO-TENANT-B | TC-E2E-09 | Bloqueio cross-tenant |
| MT-E2E-LIVRO | TC-E2E-01, TC-E2E-08 | Vinculacao de atos |

---

## Checklist Pre-Execucao

- [ ] Ambiente de teste/staging disponivel
- [ ] Banco de dados resetado
- [ ] Seed executado com sucesso
- [ ] Usuarios criados com senhas corretas
- [ ] Tipologias distribuidas corretamente entre tenants
- [ ] Livros abertos disponiveis
- [ ] Conexao com banco de dados funcionando
- [ ] API rodando e respondendo

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
