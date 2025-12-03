# Massa de Teste E2E - RF053

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF053 - Deteccao de Anomalias
**TC Relacionado:** TC-RF053-E2E
**Tipo:** End-to-End (Seeds e Fixtures)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Usuarios | 3 | MT-E2E-USER-ADMIN, MT-E2E-USER-TEST, MT-E2E-USER-ATACANTE |
| Tenants | 2 | MT-E2E-TENANT-A, MT-E2E-TENANT-B |
| Regras Pre-configuradas | 5 seeds | MT-E2E-REGRA-* |
| Documentos | 1 conjunto | MT-E2E-DOCUMENTOS (20 docs) |
| Anomalias Pre-criadas | 3 | MT-E2E-ANOMALIA-* |
| Tasks Cypress | 5 | dispararAnomalia, queryDB, seedDB, checkEmail, resetDB |

---

## Usuarios (Fixtures)

### MT-E2E-USER-ADMIN - Administrador Tenant A

```json
{
  "id": "550e8400-e29b-41d4-a716-446655440010",
  "tenant_id": "550e8400-e29b-41d4-a716-446655440000",
  "email": "admin@cartorio-a.com.br",
  "password": "Admin@123",
  "password_hash": "$2b$12$hashedPasswordAdmin",
  "nome": "Administrador Teste",
  "status": "ATIVO",
  "roles": ["Admin", "Seguranca"],
  "created_at": "2024-01-01T00:00:00Z"
}
```

**Arquivo:** `cypress/fixtures/users/admin-tenant-a.json`

---

### MT-E2E-USER-TEST - Usuario Comum Tenant A

```json
{
  "id": "550e8400-e29b-41d4-a716-446655440011",
  "tenant_id": "550e8400-e29b-41d4-a716-446655440000",
  "email": "user@cartorio-a.com.br",
  "password": "User@123",
  "password_hash": "$2b$12$hashedPasswordUser",
  "nome": "Usuario Teste",
  "status": "ATIVO",
  "roles": ["Operador"],
  "created_at": "2024-01-01T00:00:00Z"
}
```

---

### MT-E2E-USER-ATACANTE - Usuario Malicioso

```json
{
  "id": "550e8400-e29b-41d4-a716-446655440012",
  "tenant_id": "550e8400-e29b-41d4-a716-446655440000",
  "email": "user-atacante@example.com",
  "password": "Atacante@123",
  "password_hash": "$2b$12$hashedPasswordAtacante",
  "nome": "Usuario Atacante",
  "status": "ATIVO",
  "roles": ["Operador"],
  "created_at": "2024-01-01T00:00:00Z"
}
```

---

## Tenants

### MT-E2E-TENANT-A

```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "nome": "Cartorio Teste A",
  "cnpj": "12345678000101",
  "status": "ATIVO",
  "created_at": "2024-01-01T00:00:00Z"
}
```

---

### MT-E2E-TENANT-B

```json
{
  "id": "550e8400-e29b-41d4-a716-446655440001",
  "nome": "Cartorio Teste B",
  "cnpj": "98765432000199",
  "status": "ATIVO",
  "created_at": "2024-01-01T00:00:00Z"
}
```

---

## Seeds de Regras

### MT-E2E-REGRA-BRUTE-FORCE-3

**Arquivo:** `cypress/fixtures/seeds/regra-brute-force-3.sql`

```sql
INSERT INTO anomaly_rules (id, tenant_id, nome, tipo, threshold_config, acao_automatica, ativo)
VALUES (
  '550e8400-e29b-41d4-a716-446655440100',
  '550e8400-e29b-41d4-a716-446655440000',
  'BRUTE_FORCE',
  'BRUTE_FORCE',
  '{"tentativas": 3, "janela_minutos": 2}',
  'BLOQUEAR_USUARIO',
  true
);
```

**Task Cypress:**

```javascript
// cypress/support/tasks.js
cy.task('seedDB', 'regra-brute-force-3');
```

---

### MT-E2E-REGRA-MASS-DOWNLOAD

```sql
INSERT INTO anomaly_rules (id, tenant_id, nome, tipo, threshold_config, acao_automatica, ativo)
VALUES (
  '550e8400-e29b-41d4-a716-446655440101',
  '550e8400-e29b-41d4-a716-446655440000',
  'MASS_DOWNLOAD',
  'MASS_DOWNLOAD',
  '{"downloads_max": 10, "janela_minutos": 5}',
  'ALERTA',
  true
);
```

---

### MT-E2E-REGRA-OFF-HOURS

```sql
INSERT INTO anomaly_rules (id, tenant_id, nome, tipo, threshold_config, acao_automatica, ativo)
VALUES (
  '550e8400-e29b-41d4-a716-446655440102',
  '550e8400-e29b-41d4-a716-446655440000',
  'OFF_HOURS_ACCESS',
  'OFF_HOURS_ACCESS',
  '{"horario_inicio": "08:00", "horario_fim": "18:00"}',
  'ALERTA',
  true
);
```

---

## Documentos (Seed)

### MT-E2E-DOCUMENTOS - 20 Documentos

```javascript
// cypress/support/seeds.js
export const seedDocumentos = () => {
  const documentos = [];
  for (let i = 1; i <= 20; i++) {
    documentos.push({
      id: `550e8400-e29b-41d4-a716-44665544${String(i).padStart(4, '0')}`,
      tenant_id: '550e8400-e29b-41d4-a716-446655440000',
      titulo: `Documento Teste ${i}`,
      tipo: 'PDF',
      tamanho_bytes: 1024 * 100, // 100KB
      url: `/storage/doc-${i}.pdf`,
      created_at: '2024-11-01T00:00:00Z'
    });
  }
  return documentos;
};
```

**SQL:**

```sql
INSERT INTO documentos (id, tenant_id, titulo, tipo, tamanho_bytes, url, created_at)
VALUES
('550e8400-e29b-41d4-a716-446655440001', '550e8400-e29b-41d4-a716-446655440000', 'Documento Teste 1', 'PDF', 102400, '/storage/doc-1.pdf', '2024-11-01'),
('550e8400-e29b-41d4-a716-446655440002', '550e8400-e29b-41d4-a716-446655440000', 'Documento Teste 2', 'PDF', 102400, '/storage/doc-2.pdf', '2024-11-01'),
-- ... até 20
('550e8400-e29b-41d4-a716-446655440020', '550e8400-e29b-41d4-a716-446655440000', 'Documento Teste 20', 'PDF', 102400, '/storage/doc-20.pdf', '2024-11-01');
```

---

## Anomalias Pre-criadas

### MT-E2E-ANOMALIA-BRUTE-FORCE

```sql
INSERT INTO anomalias (id, tenant_id, regra_id, usuario_id, severidade, status, detalhes, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440200',
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440100',
  '550e8400-e29b-41d4-a716-446655440011',
  'CRITICA',
  'ABERTA',
  '{"tentativas": 5, "ip_origem": "192.168.1.100", "timestamps": ["2025-12-01T10:00:00Z", "2025-12-01T10:00:30Z", "2025-12-01T10:01:00Z", "2025-12-01T10:01:30Z", "2025-12-01T10:02:00Z"]}',
  '2025-12-01T10:02:00Z'
);
```

---

### MT-E2E-ANOMALIA-CONFIRMADA

```sql
INSERT INTO anomalias (id, tenant_id, regra_id, usuario_id, severidade, status, detalhes, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440201',
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440100',
  '550e8400-e29b-41d4-a716-446655440012',
  'CRITICA',
  'EM_ANALISE',
  '{"tentativas": 10, "ip_origem": "185.220.101.1", "pais": "Russia"}',
  '2025-12-01T09:00:00Z'
);
```

---

## Cypress Tasks

### Task: dispararAnomalia

```javascript
// cypress.config.js
const { queryDB } = require('./cypress/support/db');

module.exports = defineConfig({
  e2e: {
    setupNodeEvents(on, config) {
      on('task', {
        // Disparar anomalia programaticamente
        dispararAnomalia({ tenant = 'A', regra = 'BRUTE_FORCE' }) {
          // Simula acao que dispara anomalia
          const tenantId = tenant === 'A'
            ? '550e8400-e29b-41d4-a716-446655440000'
            : '550e8400-e29b-41d4-a716-446655440001';

          if (regra === 'BRUTE_FORCE') {
            // Fazer 5 tentativas de login falhadas via API
            return fetch('http://localhost:3000/api/auth/login', {
              method: 'POST',
              headers: { 'Content-Type': 'application/json' },
              body: JSON.stringify({
                email: 'user@example.com',
                password: 'SenhaErrada'
              })
            }).then(() => {
              // Repetir 4 vezes mais
              return Promise.all([...Array(4)].map(() =>
                fetch('http://localhost:3000/api/auth/login', {
                  method: 'POST',
                  headers: { 'Content-Type': 'application/json' },
                  body: JSON.stringify({
                    email: 'user@example.com',
                    password: 'SenhaErrada'
                  })
                })
              ));
            }).then(() => true);
          }

          return true;
        },

        // Query direto no banco
        queryDB({ query, params = [] }) {
          return queryDB(query, params);
        },

        // Seed de dados
        seedDB(seedName) {
          const seeds = require('./cypress/fixtures/seeds');
          return seeds[seedName]();
        },

        // Verificar email (mock ou servico real)
        checkEmail({ to, subject, contains }) {
          // Integrar com servico de email de teste
          // Ex: Mailhog, Mailtrap, etc
          return fetch('http://localhost:8025/api/v2/messages')
            .then(res => res.json())
            .then(messages => {
              return messages.items.some(msg =>
                msg.To[0].Address === to &&
                msg.Subject.includes(subject) &&
                (contains ? msg.Body.includes(contains) : true)
              );
            });
        },

        // Reset completo do banco
        resetDB() {
          const queries = [
            'DELETE FROM anomalias',
            'DELETE FROM anomaly_rules',
            'DELETE FROM documentos',
            'DELETE FROM users WHERE email LIKE "%@example.com"',
          ];
          return Promise.all(queries.map(q => queryDB(q)));
        }
      });

      return config;
    }
  }
});
```

---

## Configuracao de Banco de Dados

```javascript
// cypress/support/db.js
const mysql = require('mysql2/promise');

const pool = mysql.createPool({
  host: process.env.DB_HOST || 'localhost',
  user: process.env.DB_USER || 'test',
  password: process.env.DB_PASSWORD || 'test',
  database: process.env.DB_NAME || 'ged_test',
  waitForConnections: true,
  connectionLimit: 10
});

async function queryDB(query, params = []) {
  const connection = await pool.getConnection();
  try {
    const [rows] = await connection.execute(query, params);
    return rows;
  } finally {
    connection.release();
  }
}

module.exports = { queryDB };
```

---

## Custom Commands Cypress

```javascript
// cypress/support/commands.js

// Login
Cypress.Commands.add('login', (email, password) => {
  cy.request({
    method: 'POST',
    url: '/api/auth/login',
    body: { email, password }
  }).then((response) => {
    window.localStorage.setItem('token', response.body.access_token);
    Cypress.env('token', response.body.access_token);
  });
});

// Logout
Cypress.Commands.add('logout', () => {
  window.localStorage.removeItem('token');
  Cypress.env('token', null);
});

// Seed de dados
Cypress.Commands.add('seed', (seedName) => {
  cy.task('seedDB', seedName);
});

// Reset de banco
Cypress.Commands.add('resetDatabase', () => {
  cy.task('resetDB');
});
```

---

## Fixtures Completas

### Fixture: Cenario Completo

**Arquivo:** `cypress/fixtures/cenario-completo.json`

```json
{
  "tenants": [
    {
      "id": "550e8400-e29b-41d4-a716-446655440000",
      "nome": "Cartorio Teste A",
      "cnpj": "12345678000101",
      "status": "ATIVO"
    }
  ],
  "users": [
    {
      "id": "550e8400-e29b-41d4-a716-446655440010",
      "tenant_id": "550e8400-e29b-41d4-a716-446655440000",
      "email": "admin@cartorio-a.com.br",
      "password": "Admin@123",
      "roles": ["Admin", "Seguranca"]
    },
    {
      "id": "550e8400-e29b-41d4-a716-446655440011",
      "tenant_id": "550e8400-e29b-41d4-a716-446655440000",
      "email": "user@cartorio-a.com.br",
      "password": "User@123",
      "roles": ["Operador"]
    }
  ],
  "regras": [
    {
      "id": "550e8400-e29b-41d4-a716-446655440100",
      "tipo": "BRUTE_FORCE",
      "threshold": {
        "tentativas": 3,
        "janela_minutos": 2
      },
      "acao_automatica": "BLOQUEAR_USUARIO"
    }
  ],
  "alert_configs": [
    {
      "canal": "EMAIL",
      "destinatario": "admin@cartorio-a.com.br",
      "severidades": ["CRITICA", "ALTA"]
    }
  ]
}
```

---

## Scripts de Setup

### Before Each Test

```javascript
// cypress/support/e2e.js

beforeEach(() => {
  // Reset banco de dados
  cy.task('resetDB');

  // Seed dados basicos
  cy.fixture('cenario-completo').then((data) => {
    // Inserir tenants, users, regras
    cy.task('seedDB', 'cenario-completo');
  });
});
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-E2E-USER-ADMIN | TC-E2E-01, TC-E2E-04, TC-E2E-06 | Admin para configuracoes |
| MT-E2E-USER-TEST | TC-E2E-01, TC-E2E-09 | Usuario para disparar anomalias |
| MT-E2E-TENANT-A | Todos | Tenant principal de testes |
| MT-E2E-TENANT-B | TC-E2E-03 | Testes de isolamento |
| MT-E2E-REGRA-BRUTE-FORCE-3 | TC-E2E-01, TC-E2E-09 | Regra de deteccao |
| MT-E2E-DOCUMENTOS | TC-E2E-02 | Mass download |
| MT-E2E-ANOMALIA-BRUTE-FORCE | TC-E2E-06 | Investigacao |
| dispararAnomalia (task) | TC-E2E-04, TC-E2E-11 | Disparar anomalia via API |
| queryDB (task) | Todos | Verificar banco |

---

## Ambiente de Teste

### Docker Compose para Testes E2E

```yaml
# docker-compose.test.yml
version: '3.8'

services:
  db-test:
    image: mysql:8.0
    environment:
      MYSQL_ROOT_PASSWORD: root
      MYSQL_DATABASE: ged_test
      MYSQL_USER: test
      MYSQL_PASSWORD: test
    ports:
      - "3307:3306"
    volumes:
      - ./cypress/fixtures/seeds:/docker-entrypoint-initdb.d

  backend-test:
    build: ./backend
    environment:
      NODE_ENV: test
      DB_HOST: db-test
      DB_NAME: ged_test
    depends_on:
      - db-test
    ports:
      - "3001:3000"

  frontend-test:
    build: ./frontend
    environment:
      NEXT_PUBLIC_API_URL: http://backend-test:3000
    depends_on:
      - backend-test
    ports:
      - "3002:3000"

  mailhog:
    image: mailhog/mailhog
    ports:
      - "8025:8025" # UI
      - "1025:1025" # SMTP
```

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
