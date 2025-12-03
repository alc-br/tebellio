# Massa de Teste E2E - RF062

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF062 - Termo de Abertura
**TC Relacionado:** TC-RF062-E2E
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Usuarios E2E | 2 | MT-E2E-USER-ADMIN, MT-E2E-USER-RESP |
| Competencias | 3 | MT-E2E-COMPETENCIA-01, MT-E2E-COMPETENCIA-NOVA, MT-E2E-COMPETENCIA-SEM-MODELO |
| Modelos de Termo | 3 | MT-E2E-MODELO-PADRAO, MT-E2E-MODELO-CUSTOM, MT-E2E-MODELO-SP |
| Livros | 3 | MT-E2E-LIVRO-COM-TERMO, MT-E2E-LIVRO-NOVO, MT-E2E-LIVRO-200 |
| Termos | 3 | MT-E2E-TERMO-PENDENTE, MT-E2E-TERMO-ASSINADO, MT-E2E-TERMO-GERADO |
| Certificados (Mock) | 3 | MT-E2E-CERT-VALIDO, MT-E2E-CERT-EXPIRADO, MT-E2E-CERT-A3 |

---

## Principio de Massa E2E

> **E2E usa dados REAIS no banco de dados.**
> Ambiente de staging/test com dados pre-populados via seed.
> Certificados digitais mockados para testes.

---

## Usuarios

### MT-E2E-USER-ADMIN - Administrador

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-USER-ADMIN |
| **UUID** | 550e8400-e29b-41d4-a716-446655440010 |
| **Email** | admin@cartorio-a.com.br |
| **Senha** | Admin@123 |
| **Nome** | Admin do Cartorio |
| **Roles** | ["Admin", "Operador"] |
| **Permissoes** | Todas |

---

### MT-E2E-USER-RESP - Responsavel/Tabeliao

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-USER-RESP |
| **UUID** | 550e8400-e29b-41d4-a716-446655440011 |
| **Email** | responsavel@cartorio-a.com.br |
| **Senha** | Resp@123 |
| **Nome** | Joao da Silva |
| **CPF** | 123.456.789-00 |
| **Cargo** | Tabeliao |
| **Roles** | ["Responsavel", "Assinador"] |

---

## Competencias

### MT-E2E-COMPETENCIA-01 - Sao Paulo/SP

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-COMPETENCIA-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440020 |
| **Comarca** | Sao Paulo/SP |
| **CNS** | 12345-6 |
| **Status** | ATIVA |
| **Modelo Termo** | MT-E2E-MODELO-PADRAO |

---

### MT-E2E-COMPETENCIA-NOVA - Campinas/SP

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-COMPETENCIA-NOVA |
| **UUID** | 550e8400-e29b-41d4-a716-446655440021 |
| **Comarca** | Campinas/SP |
| **CNS** | 12345-7 |
| **Status** | ATIVA |
| **Modelo Termo** | (criado durante teste) |

---

### MT-E2E-COMPETENCIA-SEM-MODELO - Santos/SP

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-COMPETENCIA-SEM-MODELO |
| **UUID** | 550e8400-e29b-41d4-a716-446655440022 |
| **Comarca** | Santos/SP |
| **CNS** | 12345-8 |
| **Status** | ATIVA |
| **Modelo Termo** | NULL |

---

## Modelos de Termo

### MT-E2E-MODELO-PADRAO - Modelo Padrao CNJ

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-MODELO-PADRAO |
| **UUID** | 550e8400-e29b-41d4-a716-446655440030 |
| **Nome** | Modelo Padrao CNJ |
| **Competencia** | MT-E2E-COMPETENCIA-01 |

**Template:**
```
TERMO DE ABERTURA

Aos {{DATA_ABERTURA}}, neste {{CARTORIO_NOME}}, da Comarca de
{{COMARCA}}, {{RESPONSAVEL}}, {{CARGO}}, abro o presente {{TIPO_LIVRO}},
numero {{NUMERO_LIVRO}}, pertencente a Serie {{SERIE}}, contendo
{{TOTAL_FOLHAS}} folhas numeradas e rubricadas, destinado ao
registro de atos.

O referido e verdade e dou fe.

{{COMARCA}}, {{DATA_ABERTURA}}.

_____________________________
{{RESPONSAVEL}}
{{CARGO}}
```

---

### MT-E2E-MODELO-CUSTOM - Modelo Personalizado

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-MODELO-CUSTOM |
| **UUID** | 550e8400-e29b-41d4-a716-446655440031 |
| **Nome** | Modelo Personalizado E2E |
| **Competencia** | (criado durante teste) |

**Template:**
```
MODELO PERSONALIZADO E2E
Livro: {{TIPO_LIVRO}} - Numero: {{NUMERO_LIVRO}}
Responsavel: {{RESPONSAVEL}}
Data: {{DATA_ABERTURA}}
```

---

### MT-E2E-MODELO-SP - Modelo Sao Paulo

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-MODELO-SP |
| **UUID** | 550e8400-e29b-41d4-a716-446655440032 |
| **Nome** | Modelo Sao Paulo |
| **Competencia** | MT-E2E-COMPETENCIA-01 |

**Template:**
```
TERMO DE ABERTURA - SAO PAULO

Livro {{TIPO_LIVRO}} numero {{NUMERO_LIVRO}}
Comarca: {{COMARCA}}
Cartorio: {{CARTORIO_NOME}}

{{RESPONSAVEL}} - {{CARGO}}
{{DATA_ABERTURA}}
```

---

## Livros

### MT-E2E-LIVRO-COM-TERMO - Livro 26 com Termo Gerado

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-LIVRO-COM-TERMO |
| **UUID** | 550e8400-e29b-41d4-a716-446655440200 |
| **Numero** | 26 |
| **Tipo** | Livro A - Nascimentos |
| **Serie** | SEDE |
| **Status** | ABERTO |
| **Termo Abertura** | MT-E2E-TERMO-PENDENTE |
| **Data Abertura** | 2025-12-01 |

---

### MT-E2E-LIVRO-NOVO - Livro sem Termo

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-LIVRO-NOVO |
| **UUID** | 550e8400-e29b-41d4-a716-446655440201 |
| **Numero** | 27 |
| **Tipo** | Livro A - Nascimentos |
| **Serie** | SEDE |
| **Status** | ABERTO |
| **Termo Abertura** | NULL |
| **Competencia** | MT-E2E-COMPETENCIA-SEM-MODELO |

---

### MT-E2E-LIVRO-200 - Livro com Termo Assinado

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-LIVRO-200 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440202 |
| **Numero** | 200 |
| **Tipo** | Livro A - Nascimentos |
| **Serie** | SEDE |
| **Status** | ABERTO |
| **Termo Abertura** | MT-E2E-TERMO-ASSINADO |
| **Data Abertura** | 2025-11-01 |

---

## Termos de Abertura

### MT-E2E-TERMO-PENDENTE - Termo Pendente de Assinatura

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-TERMO-PENDENTE |
| **UUID** | 550e8400-e29b-41d4-a716-446655440300 |
| **Livro** | MT-E2E-LIVRO-COM-TERMO |
| **Status** | PENDENTE_ASSINATURA |
| **Pagina** | 0 |
| **PDF URL** | /storage/termos/termo-livro-26.pdf |
| **Modelo Usado** | MT-E2E-MODELO-PADRAO |
| **Data Geracao** | 2025-12-01 10:00:00 |

---

### MT-E2E-TERMO-ASSINADO - Termo Assinado

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-TERMO-ASSINADO |
| **UUID** | 550e8400-e29b-41d4-a716-446655440301 |
| **Livro** | MT-E2E-LIVRO-200 |
| **Status** | ASSINADO |
| **Pagina** | 0 |
| **PDF URL** | /storage/termos/termo-livro-200-signed.pdf |
| **Modelo Usado** | MT-E2E-MODELO-PADRAO |
| **Data Geracao** | 2025-11-01 09:00:00 |
| **Data Assinatura** | 2025-11-01 10:00:00 |
| **Assinante** | Joao da Silva |
| **Certificado** | MT-E2E-CERT-VALIDO |

---

### MT-E2E-TERMO-GERADO - Termo Recem Gerado

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-TERMO-GERADO |
| **UUID** | 550e8400-e29b-41d4-a716-446655440302 |
| **Livro** | (criado durante teste) |
| **Status** | PENDENTE_ASSINATURA |
| **Pagina** | 0 |
| **PDF URL** | (gerado dinamicamente) |
| **Modelo Usado** | MT-E2E-MODELO-PADRAO |

---

## Certificados Digitais (Mock)

### MT-E2E-CERT-VALIDO - Certificado A3 Valido

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-CERT-VALIDO |
| **Tipo** | A3 (Token USB) |
| **Nome Titular** | Joao da Silva |
| **CPF** | 123.456.789-00 |
| **Emissor** | AC Certisign RFB |
| **Serie** | 123456789ABCDEF |
| **Validade** | 31/12/2026 |
| **Status** | VALIDO |
| **PIN** | 1234 |
| **ICP-Brasil** | Sim |

---

### MT-E2E-CERT-EXPIRADO - Certificado Expirado

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-CERT-EXPIRADO |
| **Tipo** | A3 (Token USB) |
| **Nome Titular** | Joao da Silva |
| **CPF** | 123.456.789-00 |
| **Emissor** | AC Certisign RFB |
| **Serie** | EXPIRED123456 |
| **Validade** | 01/01/2020 |
| **Status** | EXPIRADO |
| **ICP-Brasil** | Sim |

---

### MT-E2E-CERT-A3 - Certificado A3 Padrao

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-CERT-A3 |
| **Tipo** | A3 (Smart Card) |
| **Nome Titular** | Maria Santos |
| **CPF** | 987.654.321-00 |
| **Emissor** | AC Serasa |
| **Serie** | A3CERT987654 |
| **Validade** | 15/06/2027 |
| **Status** | VALIDO |
| **PIN** | 5678 |
| **ICP-Brasil** | Sim |

---

## Scripts de Seed

### seed-e2e-rf062.sql

```sql
-- ================================================
-- SEED E2E - RF062 - Termo de Abertura
-- ================================================

-- Limpar dados E2E anteriores
DELETE FROM assinaturas_termo WHERE termo_id IN (SELECT id FROM termos_abertura WHERE tenant_id = '550e8400-e29b-41d4-a716-446655440000');
DELETE FROM termos_abertura WHERE tenant_id = '550e8400-e29b-41d4-a716-446655440000';
DELETE FROM modelos_termo WHERE tenant_id = '550e8400-e29b-41d4-a716-446655440000';
DELETE FROM livros WHERE tenant_id = '550e8400-e29b-41d4-a716-446655440000';
DELETE FROM competencias WHERE tenant_id = '550e8400-e29b-41d4-a716-446655440000';

-- Usuarios
INSERT INTO usuarios (id, tenant_id, email, senha_hash, nome, cpf, cargo, roles, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440010', '550e8400-e29b-41d4-a716-446655440000', 'admin@cartorio-a.com.br', '$2b$10$hashedpassword', 'Admin do Cartorio', NULL, 'Administrador', '["Admin", "Operador"]', 'ATIVO', NOW()),
('550e8400-e29b-41d4-a716-446655440011', '550e8400-e29b-41d4-a716-446655440000', 'responsavel@cartorio-a.com.br', '$2b$10$hashedpassword', 'Joao da Silva', '12345678900', 'Tabeliao', '["Responsavel", "Assinador"]', 'ATIVO', NOW());

-- Competencias
INSERT INTO competencias (id, tenant_id, comarca, cns, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440020', '550e8400-e29b-41d4-a716-446655440000', 'Sao Paulo/SP', '12345-6', 'ATIVA', NOW()),
('550e8400-e29b-41d4-a716-446655440021', '550e8400-e29b-41d4-a716-446655440000', 'Campinas/SP', '12345-7', 'ATIVA', NOW()),
('550e8400-e29b-41d4-a716-446655440022', '550e8400-e29b-41d4-a716-446655440000', 'Santos/SP', '12345-8', 'ATIVA', NOW());

-- Modelos de Termo
INSERT INTO modelos_termo (id, tenant_id, competencia_id, nome, template, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440030', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440020', 'Modelo Padrao CNJ',
'TERMO DE ABERTURA

Aos {{DATA_ABERTURA}}, neste {{CARTORIO_NOME}}, da Comarca de
{{COMARCA}}, {{RESPONSAVEL}}, {{CARGO}}, abro o presente {{TIPO_LIVRO}},
numero {{NUMERO_LIVRO}}, pertencente a Serie {{SERIE}}, contendo
{{TOTAL_FOLHAS}} folhas numeradas e rubricadas, destinado ao
registro de atos.

O referido e verdade e dou fe.

{{COMARCA}}, {{DATA_ABERTURA}}.

_____________________________
{{RESPONSAVEL}}
{{CARGO}}', 'ATIVO', NOW()),

('550e8400-e29b-41d4-a716-446655440032', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440020', 'Modelo Sao Paulo',
'TERMO DE ABERTURA - SAO PAULO

Livro {{TIPO_LIVRO}} numero {{NUMERO_LIVRO}}
Comarca: {{COMARCA}}
Cartorio: {{CARTORIO_NOME}}

{{RESPONSAVEL}} - {{CARGO}}
{{DATA_ABERTURA}}', 'ATIVO', NOW());

-- Tipos de Livro
INSERT INTO tipos_livro (id, tenant_id, nome, codigo, limite_folhas_padrao, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440040', '550e8400-e29b-41d4-a716-446655440000', 'Livro A - Nascimentos', 'A', 500, 'ATIVO', NOW());

-- Series
INSERT INTO series (id, tenant_id, competencia_id, nome, codigo, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440050', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440020', 'SEDE', '001', 'ATIVA', NOW());

-- Livros
INSERT INTO livros (id, tenant_id, tipo_id, serie_id, numero, status, paginacao, limite_folhas, folhas_utilizadas, data_abertura, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440200', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440040', '550e8400-e29b-41d4-a716-446655440050', 26, 'ABERTO', 'SIMPLES', 500, 0, '2025-12-01', NOW()),
('550e8400-e29b-41d4-a716-446655440201', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440040', '550e8400-e29b-41d4-a716-446655440050', 27, 'ABERTO', 'SIMPLES', 500, 0, '2025-12-01', NOW()),
('550e8400-e29b-41d4-a716-446655440202', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440040', '550e8400-e29b-41d4-a716-446655440050', 200, 'ABERTO', 'SIMPLES', 500, 10, '2025-11-01', NOW());

-- Termos de Abertura
INSERT INTO termos_abertura (id, tenant_id, livro_id, modelo_id, status, pagina_numero, pdf_url, data_geracao, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440300', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440200', '550e8400-e29b-41d4-a716-446655440030', 'PENDENTE_ASSINATURA', 0, '/storage/termos/termo-livro-26.pdf', '2025-12-01 10:00:00', NOW()),
('550e8400-e29b-41d4-a716-446655440301', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440202', '550e8400-e29b-41d4-a716-446655440030', 'ASSINADO', 0, '/storage/termos/termo-livro-200-signed.pdf', '2025-11-01 09:00:00', NOW());

-- Assinaturas
INSERT INTO assinaturas_termo (id, termo_id, assinante_id, assinante_nome, assinante_cpf, certificado_serie, data_assinatura, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440400', '550e8400-e29b-41d4-a716-446655440301', '550e8400-e29b-41d4-a716-446655440011', 'Joao da Silva', '12345678900', '123456789ABCDEF', '2025-11-01 10:00:00', 'VALIDO', NOW());
```

---

## Cypress Commands

### Custom Commands para RF062

```typescript
// cypress/support/commands-rf062.ts

/**
 * Aguarda geracao do termo de abertura
 */
Cypress.Commands.add('waitForTermoGerado', (livroId: string, timeout: number = 30000) => {
  const startTime = Date.now();

  const checkTermo = () => {
    cy.task('db:query', {
      query: 'SELECT * FROM termos_abertura WHERE livro_id = $1',
      values: [livroId]
    }).then((result: any) => {
      if (result.rows.length > 0 && result.rows[0].pdf_url) {
        return; // Termo gerado
      }

      if (Date.now() - startTime > timeout) {
        throw new Error(`Termo nao gerado em ${timeout}ms`);
      }

      cy.wait(2000);
      checkTermo();
    });
  };

  checkTermo();
});

/**
 * Mock de certificado digital
 */
Cypress.Commands.add('mockCertificadoDigital', (certificado: {
  tipo: 'A1' | 'A3' | 'Cloud';
  nome: string;
  cpf?: string;
  validade: string;
  valido: boolean;
}) => {
  cy.intercept('POST', '/api/certificados/validar', (req) => {
    req.reply({
      statusCode: 200,
      body: {
        valido: certificado.valido,
        titular: certificado.nome,
        cpf: certificado.cpf,
        validade: certificado.validade,
        tipo: certificado.tipo
      }
    });
  });

  cy.intercept('POST', '/api/termos/assinar', (req) => {
    if (certificado.valido) {
      req.reply({
        statusCode: 200,
        body: {
          success: true,
          termo: {
            status: 'ASSINADO',
            assinatura: {
              nome: certificado.nome,
              data: new Date().toISOString()
            }
          }
        }
      });
    } else {
      req.reply({
        statusCode: 400,
        body: {
          error: 'Certificado invalido ou expirado'
        }
      });
    }
  });
});

/**
 * Extrair texto de PDF
 */
Cypress.Commands.add('extractPdfText', (url: string) => {
  return cy.task('pdf:extract', { url });
});

/**
 * Verificar download de arquivo
 */
Cypress.Commands.add('verifyDownload', (filename: string) => {
  const downloadsFolder = Cypress.config('downloadsFolder');
  cy.readFile(`${downloadsFolder}/${filename}`).should('exist');
});
```

### Declaracao de Types

```typescript
// cypress/support/index.d.ts

declare namespace Cypress {
  interface Chainable {
    waitForTermoGerado(livroId: string, timeout?: number): Chainable<void>;
    mockCertificadoDigital(certificado: {
      tipo: 'A1' | 'A3' | 'Cloud';
      nome: string;
      cpf?: string;
      validade: string;
      valido: boolean;
    }): Chainable<void>;
    extractPdfText(url: string): Chainable<string>;
    verifyDownload(filename: string): Chainable<void>;
  }
}
```

---

## Cypress Tasks

### cypress.config.ts

```typescript
import { defineConfig } from 'cypress';
import pdf from 'pdf-parse';
import fs from 'fs';
import fetch from 'node-fetch';
import pg from 'pg';

export default defineConfig({
  e2e: {
    setupNodeEvents(on, config) {
      // Task para extrair texto de PDF
      on('task', {
        'pdf:extract': async ({ url }) => {
          const response = await fetch(url);
          const buffer = await response.buffer();
          const data = await pdf(buffer);
          return data.text;
        }
      });

      // Task para queries no banco
      const pool = new pg.Pool({
        host: 'localhost',
        port: 5432,
        database: 'ged_test',
        user: 'ged_user',
        password: 'ged_password'
      });

      on('task', {
        'db:query': async ({ query, values }) => {
          const client = await pool.connect();
          try {
            const result = await client.query(query, values);
            return result;
          } finally {
            client.release();
          }
        },
        'db:exec': async ({ query, values }) => {
          const client = await pool.connect();
          try {
            await client.query(query, values);
            return null;
          } finally {
            client.release();
          }
        }
      });

      return config;
    }
  }
});
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-E2E-USER-ADMIN | Todos | Usuario principal |
| MT-E2E-USER-RESP | TC-E2E-04, TC-E2E-07, TC-E2E-08 | Responsavel assinador |
| MT-E2E-COMPETENCIA-01 | TC-E2E-01, TC-E2E-02 | Competencia padrao |
| MT-E2E-MODELO-PADRAO | TC-E2E-01, TC-E2E-03 | Modelo default |
| MT-E2E-LIVRO-COM-TERMO | TC-E2E-03, TC-E2E-04 | Livro com termo pendente |
| MT-E2E-TERMO-ASSINADO | TC-E2E-05, TC-E2E-12 | Termo para testes de visualizacao |
| MT-E2E-CERT-VALIDO | TC-E2E-04, TC-E2E-12 | Certificado para assinatura |
| MT-E2E-CERT-EXPIRADO | TC-E2E-07 | Teste de validacao |

---

## Checklist Pre-Execucao

- [ ] Ambiente de teste/staging disponivel
- [ ] Banco de dados resetado
- [ ] Seed executado com sucesso
- [ ] Usuarios criados e autenticaveis
- [ ] Competencias cadastradas
- [ ] Modelos de termo configurados
- [ ] Livros de teste existem
- [ ] Termos de teste gerados
- [ ] Mock de certificados configurado
- [ ] Servico de geracao PDF rodando
- [ ] API rodando
- [ ] Storage com PDFs de teste

---

## Limpeza Pos-Teste

```sql
-- Limpar dados criados durante os testes
DELETE FROM assinaturas_termo WHERE termo_id IN (SELECT id FROM termos_abertura WHERE tenant_id = '550e8400-e29b-41d4-a716-446655440000');
DELETE FROM termos_abertura WHERE tenant_id = '550e8400-e29b-41d4-a716-446655440000';
DELETE FROM livros WHERE created_at > NOW() - INTERVAL '1 hour' AND tenant_id = '550e8400-e29b-41d4-a716-446655440000';

-- Resetar status dos termos de teste
UPDATE termos_abertura SET status = 'PENDENTE_ASSINATURA' WHERE id = '550e8400-e29b-41d4-a716-446655440300';
```

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
