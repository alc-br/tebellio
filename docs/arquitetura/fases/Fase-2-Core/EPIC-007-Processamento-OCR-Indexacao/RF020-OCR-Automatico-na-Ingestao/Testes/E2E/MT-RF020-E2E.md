# Massa de Teste E2E - RF020

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF020 - OCR Automatico na Ingestao
**TC Relacionado:** TC-RF020-E2E
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Usuarios | 3 | MT-E2E-USER-01 a MT-E2E-USER-03 |
| Documentos Fisicos | 5 | MT-E2E-DOC-01 a MT-E2E-DOC-05 |
| Configuracoes de Ambiente | 2 | MT-E2E-ENV-01, MT-E2E-ENV-02 |

---

## Usuarios

### MT-E2E-USER-01 - Usuario Tenant A

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-USER-01 |
| **Email** | teste.tenantA@cartorio-a.com.br |
| **Senha** | Test@123456 |
| **Tenant** | Cartorio do 1o Oficio (Tenant A) |
| **Roles** | Admin, Operador |
| **Uso** | TC-E2E-01 a TC-E2E-07 |

```sql
INSERT INTO users (email, password_hash, tenant_id, nome, roles, status)
VALUES (
  'teste.tenantA@cartorio-a.com.br',
  '$2b$12$hashedPassword...',
  '550e8400-e29b-41d4-a716-446655440000',
  'Usuario Teste Tenant A',
  '["Admin", "Operador"]',
  'ATIVO'
);
```

---

### MT-E2E-USER-02 - Usuario Tenant B

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-USER-02 |
| **Email** | teste.tenantB@cartorio-b.com.br |
| **Senha** | Test@123456 |
| **Tenant** | Cartorio do 2o Oficio (Tenant B) |
| **Roles** | Admin |
| **Uso** | TC-E2E-08 (isolamento) |

---

### MT-E2E-USER-03 - Usuario Admin Global

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-USER-03 |
| **Email** | admin@sistema.com.br |
| **Senha** | Admin@123456 |
| **Tenant** | NULL (acesso global) |
| **Roles** | SuperAdmin |
| **Uso** | TC-E2E-12 (metricas globais) |

---

## Documentos Fisicos

### MT-E2E-DOC-01 - Certidao PNG Simples

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-DOC-01 |
| **Arquivo** | certidao_nascimento.png |
| **Path** | /tests/fixtures/certidao_nascimento.png |
| **Tipo** | PNG |
| **Tamanho** | 1.2 MB |
| **Resolucao** | 2480x3508 (A4, 300 DPI) |
| **Conteudo** | Certidao de Nascimento com nome "Joao Silva" |
| **Qualidade** | Alta |
| **Uso** | TC-E2E-01, TC-E2E-02, TC-E2E-06 |

**Texto Esperado:**
```
Certidao de Nascimento
Registro Civil de Pessoas Naturais

Nome: Joao Silva
Data de Nascimento: 01/01/2000
Naturalidade: Sao Paulo - SP
Nome da Mae: Maria Silva
Nome do Pai: Jose Silva

Cartorio do 1o Oficio de Notas
Sao Paulo - SP
```

**Confidence Esperada:** > 85%

---

### MT-E2E-DOC-02 - PDF Multipaginas

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-DOC-02 |
| **Arquivo** | escritura_10_paginas.pdf |
| **Path** | /tests/fixtures/escritura_10_paginas.pdf |
| **Tipo** | PDF |
| **Paginas** | 10 |
| **Tamanho** | 15 MB |
| **Conteudo** | Escritura de compra e venda |
| **Uso** | TC-E2E-03 |

**Texto por Pagina:**
- Pagina 1: "Escritura Publica de Compra e Venda..."
- Pagina 2-9: Clausulas contratuais
- Pagina 10: Assinaturas

---

### MT-E2E-DOC-03 - Imagem Baixa Qualidade

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-DOC-03 |
| **Arquivo** | documento_baixa_qualidade.jpg |
| **Path** | /tests/fixtures/documento_baixa_qualidade.jpg |
| **Tipo** | JPG |
| **DPI** | 100 |
| **Qualidade** | Muito baixa |
| **Conteudo** | Protocolo scaneado com baixa resolucao |
| **Confidence Esperada** | < 50% |
| **Flag** | requires_review: true |
| **Uso** | TC-E2E-09 |

---

### MT-E2E-DOC-04 - Documento Tenant B

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-DOC-04 |
| **Arquivo** | escritura_tenant_b.png |
| **Path** | /tests/fixtures/escritura_tenant_b.png |
| **Tenant** | Tenant B |
| **Conteudo** | "Escritura Tenant B - Confidencial" |
| **Uso** | TC-E2E-08 (isolamento) |

---

### MT-E2E-DOC-05 - PDF Pesquisavel

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-DOC-05 |
| **Arquivo** | procuracao_pesquisavel.pdf |
| **Path** | /tests/fixtures/procuracao_pesquisavel.pdf |
| **Tipo** | PDF com camada de texto |
| **Paginas** | 2 |
| **OCR Esperado** | Extracao direta (sem processamento OCR) |
| **Uso** | TC-E2E-05 |

---

### MT-E2E-DOC-CORRUPTED - Arquivo Corrompido

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-DOC-CORRUPTED |
| **Arquivo** | arquivo_corrompido.png |
| **Path** | /tests/fixtures/arquivo_corrompido.png |
| **Status** | Corrompido (header invalido) |
| **Erro Esperado** | "Arquivo corrompido ou ilegivel" |
| **Uso** | TC-E2E-11 |

**Geracao:**
```bash
# Criar arquivo corrompido
dd if=/dev/urandom of=arquivo_corrompido.png bs=1024 count=100
```

---

## Configuracoes de Ambiente

### MT-E2E-ENV-01 - Ambiente Staging

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-ENV-01 |
| **URL** | https://staging.ged-cartorios.com.br |
| **Banco** | ged_test |
| **Motor OCR Padrao** | Tesseract |
| **AWS Textract** | Habilitado (conta sandbox) |
| **Workers** | 4 |

```env
# .env.staging
DATABASE_URL=postgresql://test:test@localhost:5432/ged_test
OCR_DEFAULT_ENGINE=tesseract
OCR_TESSERACT_PATH=/usr/bin/tesseract
AWS_TEXTRACT_ENABLED=true
AWS_REGION=us-east-1
AWS_ACCESS_KEY_ID=AKIA_TEST_KEY
AWS_SECRET_ACCESS_KEY=test_secret_key
OCR_WORKERS=4
OCR_TIMEOUT=30
```

---

### MT-E2E-ENV-02 - Ambiente Local (Docker)

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-ENV-02 |
| **URL** | http://localhost:3000 |
| **Banco** | ged_local |
| **Motor OCR** | Tesseract apenas |
| **Workers** | 2 |

```yaml
# docker-compose.test.yml
version: '3.8'
services:
  app:
    build: .
    ports:
      - "3000:3000"
    environment:
      - OCR_DEFAULT_ENGINE=tesseract
      - OCR_WORKERS=2
    depends_on:
      - db
      - tesseract

  db:
    image: postgres:15
    environment:
      POSTGRES_DB: ged_local
      POSTGRES_USER: test
      POSTGRES_PASSWORD: test

  tesseract:
    image: tesseract-ocr:latest
    volumes:
      - ./tests/fixtures:/fixtures
```

---

## Scripts de Setup

### Script de Preparacao de Ambiente

```bash
#!/bin/bash
# setup-e2e-tests.sh

echo "=== Setup E2E Tests ==="

# 1. Limpar banco
psql -U test -d ged_test -c "TRUNCATE ocr_jobs, ocr_results, documentos RESTART IDENTITY CASCADE;"

# 2. Criar usuarios de teste
psql -U test -d ged_test -f ./tests/fixtures/setup-users.sql

# 3. Copiar arquivos de teste
mkdir -p /tmp/ged-uploads
cp -r ./tests/fixtures/*.png /tmp/ged-uploads/
cp -r ./tests/fixtures/*.pdf /tmp/ged-uploads/

# 4. Verificar Tesseract
tesseract --version || echo "ERRO: Tesseract nao instalado"

# 5. Verificar AWS credentials (se AWS Textract habilitado)
if [ "$AWS_TEXTRACT_ENABLED" = "true" ]; then
  aws sts get-caller-identity || echo "AVISO: AWS credentials invalidas"
fi

# 6. Iniciar workers
npm run workers:start

echo "=== Setup Concluido ==="
```

---

### Script de Limpeza

```bash
#!/bin/bash
# teardown-e2e-tests.sh

echo "=== Teardown E2E Tests ==="

# 1. Parar workers
npm run workers:stop

# 2. Limpar uploads
rm -rf /tmp/ged-uploads/*

# 3. Limpar banco
psql -U test -d ged_test -c "TRUNCATE ocr_jobs, ocr_results, documentos RESTART IDENTITY CASCADE;"

echo "=== Teardown Concluido ==="
```

---

### Fixtures SQL

```sql
-- setup-users.sql

-- Limpar usuarios de teste
DELETE FROM users WHERE email LIKE '%@cartorio-a.com.br' OR email LIKE '%@cartorio-b.com.br';

-- Criar usuarios
INSERT INTO users (id, email, password_hash, tenant_id, nome, roles, status) VALUES
('550e8400-e29b-41d4-a716-446655440010', 'teste.tenantA@cartorio-a.com.br', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.i8WPH', '550e8400-e29b-41d4-a716-446655440000', 'Usuario Teste Tenant A', '["Admin", "Operador"]', 'ATIVO'),
('550e8400-e29b-41d4-a716-446655440011', 'teste.tenantB@cartorio-b.com.br', '$2b$12$hashedPasswordB', '550e8400-e29b-41d4-a716-446655440001', 'Usuario Teste Tenant B', '["Admin"]', 'ATIVO');
```

---

## Cypress Custom Commands

```javascript
// cypress/support/commands.js

Cypress.Commands.add('login', (email, password) => {
  cy.visit('/login');
  cy.get('[data-testid="email"]').type(email);
  cy.get('[data-testid="password"]').type(password);
  cy.get('[data-testid="btn-login"]').click();
  cy.url().should('include', '/dashboard');
});

Cypress.Commands.add('logout', () => {
  cy.get('[data-testid="user-menu"]').click();
  cy.get('[data-testid="btn-logout"]').click();
  cy.url().should('include', '/login');
});

Cypress.Commands.add('uploadDocumento', (filename) => {
  cy.visit('/documentos/novo');
  cy.get('input[type="file"]').attachFile(filename);
  cy.get('[data-testid="btn-upload"]').click();
  cy.contains('Upload concluido', { timeout: 10000 }).should('be.visible');
});

Cypress.Commands.add('aguardarOCR', (timeout = 30000) => {
  cy.contains('Processando OCR', { timeout: 5000 }).should('be.visible');
  cy.contains('Concluido', { timeout }).should('be.visible');
});
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Tipo | Proposito |
|-------|-------------|------|-----------|
| MT-E2E-USER-01 | TC-E2E-01 a TC-E2E-07 | Usuario | Usuario principal |
| MT-E2E-USER-02 | TC-E2E-08 | Usuario | Isolamento tenant |
| MT-E2E-DOC-01 | TC-E2E-01, TC-E2E-02, TC-E2E-06 | Arquivo | Fluxo feliz |
| MT-E2E-DOC-02 | TC-E2E-03 | Arquivo | Multipaginas |
| MT-E2E-DOC-03 | TC-E2E-09 | Arquivo | Baixa qualidade |
| MT-E2E-DOC-04 | TC-E2E-08 | Arquivo | Cross-tenant |
| MT-E2E-DOC-CORRUPTED | TC-E2E-11 | Arquivo | Arquivo invalido |
| MT-E2E-ENV-01 | Todos | Config | Ambiente staging |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
