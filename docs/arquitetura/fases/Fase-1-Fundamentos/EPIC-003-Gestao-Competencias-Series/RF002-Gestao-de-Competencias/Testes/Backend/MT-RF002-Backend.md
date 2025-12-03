# Massa de Teste Backend - RF002

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF002 - Gestao de Competencias
**TC Relacionado:** TC-RF002-Backend
**Tipo:** Backend (API)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Tenants | 2 | MT-TENANT-01, MT-TENANT-02 |
| Usuarios | 3 | MT-USER-01 a MT-USER-03 |
| Competencias | 8 | MT-COMPETENCIA-01 a MT-COMPETENCIA-08 |
| Configuracoes | 3 | MT-CONFIG-01 a MT-CONFIG-03 |

---

## Tenants

### MT-TENANT-01 - Cartorio A (Ativo)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TENANT-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440000 |
| **Nome** | Cartorio do 1o Oficio |
| **Status** | ATIVO |

```sql
INSERT INTO tenants (id, nome, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440000',
  'Cartorio do 1o Oficio',
  'ATIVO',
  '2024-01-01 00:00:00'
);
```

---

### MT-TENANT-02 - Cartorio B (Ativo)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TENANT-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440001 |
| **Nome** | Cartorio do 2o Oficio |
| **Status** | ATIVO |

```sql
INSERT INTO tenants (id, nome, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440001',
  'Cartorio do 2o Oficio',
  'ATIVO',
  '2024-02-01 00:00:00'
);
```

---

## Usuarios

### MT-USER-01 - Admin Cartorio A

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440010 |
| **Tenant** | MT-TENANT-01 |
| **Email** | admin@cartorio-a.com.br |
| **Roles** | ["Admin"] |
| **Permissoes** | gestao_competencias=true |

```sql
INSERT INTO users (id, tenant_id, email, nome, roles, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440010',
  '550e8400-e29b-41d4-a716-446655440000',
  'admin@cartorio-a.com.br',
  'Administrador Cartorio A',
  '["Admin"]',
  '2024-01-01 00:00:00'
);
```

---

### MT-USER-02 - Operador Cartorio A (Sem Permissao)

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440011 |
| **Tenant** | MT-TENANT-01 |
| **Email** | operador@cartorio-a.com.br |
| **Roles** | ["Operador"] |
| **Permissoes** | gestao_competencias=false |

```sql
INSERT INTO users (id, tenant_id, email, nome, roles, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440011',
  '550e8400-e29b-41d4-a716-446655440000',
  'operador@cartorio-a.com.br',
  'Operador Cartorio A',
  '["Operador"]',
  '2024-01-01 00:00:00'
);
```

---

### MT-USER-03 - Admin Cartorio B

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-03 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440012 |
| **Tenant** | MT-TENANT-02 |
| **Email** | admin@cartorio-b.com.br |
| **Roles** | ["Admin"] |

```sql
INSERT INTO users (id, tenant_id, email, nome, roles, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440012',
  '550e8400-e29b-41d4-a716-446655440001',
  'admin@cartorio-b.com.br',
  'Administrador Cartorio B',
  '["Admin"]',
  '2024-02-01 00:00:00'
);
```

---

## Competencias

### MT-COMPETENCIA-01 - NOTAS Tenant A (Ativa, Configurada)

| Campo | Valor |
|-------|-------|
| **ID** | MT-COMPETENCIA-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440100 |
| **Tenant** | MT-TENANT-01 |
| **Tipo** | NOTAS |
| **Nome** | Tabelionato de Notas |
| **Status** | ATIVO |
| **Configurada** | true |

```sql
INSERT INTO competencias (id, tenant_id, tipo, nome, status, responsavel_id, campos_especificos, configurada, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440100',
  '550e8400-e29b-41d4-a716-446655440000',
  'NOTAS',
  'Tabelionato de Notas',
  'ATIVO',
  '550e8400-e29b-41d4-a716-446655440010',
  '{"numero_tabelionato": "1o", "comarca": "Sao Paulo", "circunscricao": "Capital"}',
  true,
  '2024-01-01 00:00:00'
);
```

---

### MT-COMPETENCIA-02 - CIVIL Tenant A (Ativa, Nao Configurada)

| Campo | Valor |
|-------|-------|
| **ID** | MT-COMPETENCIA-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440101 |
| **Tenant** | MT-TENANT-01 |
| **Tipo** | CIVIL |
| **Status** | ATIVO |
| **Configurada** | false |

```sql
INSERT INTO competencias (id, tenant_id, tipo, nome, status, responsavel_id, campos_especificos, configurada, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440101',
  '550e8400-e29b-41d4-a716-446655440000',
  'CIVIL',
  'Registro Civil',
  'ATIVO',
  '550e8400-e29b-41d4-a716-446655440010',
  '{"numero_rcpn": "01", "circunscricao": "1a"}',
  false,
  '2024-01-15 00:00:00'
);
```

---

### MT-COMPETENCIA-03 - RTD Tenant A (Inativa, Configurada)

| Campo | Valor |
|-------|-------|
| **ID** | MT-COMPETENCIA-03 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440102 |
| **Tenant** | MT-TENANT-01 |
| **Tipo** | RTD |
| **Status** | INATIVO |
| **Configurada** | true |

```sql
INSERT INTO competencias (id, tenant_id, tipo, nome, status, responsavel_id, campos_especificos, configurada, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440102',
  '550e8400-e29b-41d4-a716-446655440000',
  'RTD',
  'Registro de Titulos e Documentos',
  'INATIVO',
  '550e8400-e29b-41d4-a716-446655440010',
  '{}',
  true,
  '2024-02-01 00:00:00'
);
```

---

### MT-COMPETENCIA-04 - PROTESTO Tenant A (Inativa, Nao Configurada)

| Campo | Valor |
|-------|-------|
| **ID** | MT-COMPETENCIA-04 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440103 |
| **Tenant** | MT-TENANT-01 |
| **Tipo** | PROTESTO |
| **Status** | INATIVO |
| **Configurada** | false |

```sql
INSERT INTO competencias (id, tenant_id, tipo, nome, status, responsavel_id, campos_especificos, configurada, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440103',
  '550e8400-e29b-41d4-a716-446655440000',
  'PROTESTO',
  'Protesto de Titulos',
  'INATIVO',
  '550e8400-e29b-41d4-a716-446655440010',
  '{}',
  false,
  '2024-03-01 00:00:00'
);
```

---

### MT-COMPETENCIA-05 - IMOVEIS Tenant A (Ativa, Configurada)

| Campo | Valor |
|-------|-------|
| **ID** | MT-COMPETENCIA-05 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440104 |
| **Tenant** | MT-TENANT-01 |
| **Tipo** | IMOVEIS |
| **Status** | ATIVO |
| **Configurada** | true |

```sql
INSERT INTO competencias (id, tenant_id, tipo, nome, status, responsavel_id, campos_especificos, configurada, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440104',
  '550e8400-e29b-41d4-a716-446655440000',
  'IMOVEIS',
  'Registro de Imoveis',
  'ATIVO',
  '550e8400-e29b-41d4-a716-446655440010',
  '{"numero_ri": "01", "circunscricao": "1a", "comarca": "Sao Paulo"}',
  true,
  '2024-04-01 00:00:00'
);
```

---

### MT-COMPETENCIA-06 - NOTAS Tenant B (Ativa)

| Campo | Valor |
|-------|-------|
| **ID** | MT-COMPETENCIA-06 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440105 |
| **Tenant** | MT-TENANT-02 |
| **Tipo** | NOTAS |
| **Status** | ATIVO |

```sql
INSERT INTO competencias (id, tenant_id, tipo, nome, status, responsavel_id, campos_especificos, configurada, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440105',
  '550e8400-e29b-41d4-a716-446655440001',
  'NOTAS',
  'Tabelionato de Notas B',
  'ATIVO',
  '550e8400-e29b-41d4-a716-446655440012',
  '{"numero_tabelionato": "2o", "comarca": "Rio de Janeiro"}',
  true,
  '2024-02-01 00:00:00'
);
```

---

### MT-COMPETENCIA-07 - CIVIL Tenant B (Ativa)

| Campo | Valor |
|-------|-------|
| **ID** | MT-COMPETENCIA-07 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440106 |
| **Tenant** | MT-TENANT-02 |
| **Tipo** | CIVIL |
| **Status** | ATIVO |

```sql
INSERT INTO competencias (id, tenant_id, tipo, nome, status, responsavel_id, campos_especificos, configurada, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440106',
  '550e8400-e29b-41d4-a716-446655440001',
  'CIVIL',
  'Registro Civil B',
  'ATIVO',
  '550e8400-e29b-41d4-a716-446655440012',
  '{"numero_rcpn": "02", "circunscricao": "2a"}',
  true,
  '2024-03-01 00:00:00'
);
```

---

### MT-COMPETENCIA-08 - NOTAS Tenant A com Atos (Para teste de numeracao)

| Campo | Valor |
|-------|-------|
| **ID** | MT-COMPETENCIA-08 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440107 |
| **Tenant** | MT-TENANT-01 |
| **Tipo** | NOTAS |
| **Status** | ATIVO |
| **Ultimo Ato** | Numero 100 |

```sql
-- Competencia
INSERT INTO competencias (id, tenant_id, tipo, nome, status, responsavel_id, campos_especificos, configurada, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440107',
  '550e8400-e29b-41d4-a716-446655440000',
  'NOTAS',
  'Tabelionato para Testes de Numeracao',
  'ATIVO',
  '550e8400-e29b-41d4-a716-446655440010',
  '{"numero_tabelionato": "Teste"}',
  true,
  '2024-05-01 00:00:00'
);

-- Ato com numero 100 (para validar configuracao de numeracao)
INSERT INTO atos (id, tenant_id, competencia_id, numero, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440200',
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440107',
  100,
  '2024-11-30 10:00:00'
);
```

---

## Configuracoes

### MT-CONFIG-01 - Configuracao Completa NOTAS

| Campo | Valor |
|-------|-------|
| **ID** | MT-CONFIG-01 |
| **Competencia** | MT-COMPETENCIA-01 |

```sql
INSERT INTO competencias_configuracao (competencia_id, configuracao, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440100',
  '{
    "geral": {
      "nome_exibicao": "Tabelionato de Notas",
      "cor_tema": "#1E40AF",
      "email_notificacoes": "notas@cartorio-a.com.br"
    },
    "numeracao": {
      "formato": "SEQUENCIAL",
      "proximo_numero": 1,
      "prefixo": "NOT",
      "sufixo": "",
      "zerar_anualmente": true
    },
    "series": {
      "series_padrao": ["Escrituras", "Procuracoes", "Atas"],
      "permitir_novas": true,
      "formato_nome": "Livro {numero} - {tipo}"
    },
    "integracao": {
      "api_habilitada": true,
      "webhook_url": "https://webhook.site/abc123",
      "api_key": "comp_test_abc123xyz456"
    }
  }',
  '2024-01-01 00:00:00'
);
```

---

### MT-CONFIG-02 - Configuracao Parcial CIVIL

| Campo | Valor |
|-------|-------|
| **ID** | MT-CONFIG-02 |
| **Competencia** | MT-COMPETENCIA-02 |

```sql
INSERT INTO competencias_configuracao (competencia_id, configuracao, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440101',
  '{
    "geral": {
      "nome_exibicao": "Registro Civil",
      "cor_tema": "#059669"
    },
    "numeracao": {
      "formato": "MANUAL"
    }
  }',
  '2024-01-15 00:00:00'
);
```

---

### MT-CONFIG-03 - Configuracao Padrao RTD

| Campo | Valor |
|-------|-------|
| **ID** | MT-CONFIG-03 |
| **Competencia** | MT-COMPETENCIA-03 |

```sql
INSERT INTO competencias_configuracao (competencia_id, configuracao, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440102',
  '{
    "geral": {
      "nome_exibicao": "Registro de Titulos e Documentos"
    }
  }',
  '2024-02-01 00:00:00'
);
```

---

## Scripts de Setup

### Script Completo de Setup

```sql
-- ================================================
-- MASSA DE TESTE - RF002 Backend
-- ================================================

-- Limpar dados existentes
DELETE FROM competencias_configuracao WHERE competencia_id IN (
  SELECT id FROM competencias WHERE tenant_id IN (
    '550e8400-e29b-41d4-a716-446655440000',
    '550e8400-e29b-41d4-a716-446655440001'
  )
);

DELETE FROM atos WHERE competencia_id IN (
  SELECT id FROM competencias WHERE tenant_id IN (
    '550e8400-e29b-41d4-a716-446655440000',
    '550e8400-e29b-41d4-a716-446655440001'
  )
);

DELETE FROM competencias WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001'
);

DELETE FROM users WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001'
);

DELETE FROM tenants WHERE id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001'
);

-- ================================================
-- TENANTS
-- ================================================

INSERT INTO tenants (id, nome, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440000', 'Cartorio do 1o Oficio', 'ATIVO', '2024-01-01 00:00:00'),
('550e8400-e29b-41d4-a716-446655440001', 'Cartorio do 2o Oficio', 'ATIVO', '2024-02-01 00:00:00');

-- ================================================
-- USUARIOS
-- ================================================

INSERT INTO users (id, tenant_id, email, nome, roles, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440010', '550e8400-e29b-41d4-a716-446655440000', 'admin@cartorio-a.com.br', 'Administrador Cartorio A', '["Admin"]', '2024-01-01 00:00:00'),
('550e8400-e29b-41d4-a716-446655440011', '550e8400-e29b-41d4-a716-446655440000', 'operador@cartorio-a.com.br', 'Operador Cartorio A', '["Operador"]', '2024-01-01 00:00:00'),
('550e8400-e29b-41d4-a716-446655440012', '550e8400-e29b-41d4-a716-446655440001', 'admin@cartorio-b.com.br', 'Administrador Cartorio B', '["Admin"]', '2024-02-01 00:00:00');

-- ================================================
-- COMPETENCIAS
-- ================================================

-- Tenant A
INSERT INTO competencias (id, tenant_id, tipo, nome, status, responsavel_id, campos_especificos, configurada, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440100', '550e8400-e29b-41d4-a716-446655440000', 'NOTAS', 'Tabelionato de Notas', 'ATIVO', '550e8400-e29b-41d4-a716-446655440010', '{"numero_tabelionato": "1o", "comarca": "Sao Paulo", "circunscricao": "Capital"}', true, '2024-01-01 00:00:00'),
('550e8400-e29b-41d4-a716-446655440101', '550e8400-e29b-41d4-a716-446655440000', 'CIVIL', 'Registro Civil', 'ATIVO', '550e8400-e29b-41d4-a716-446655440010', '{"numero_rcpn": "01", "circunscricao": "1a"}', false, '2024-01-15 00:00:00'),
('550e8400-e29b-41d4-a716-446655440102', '550e8400-e29b-41d4-a716-446655440000', 'RTD', 'Registro de Titulos e Documentos', 'INATIVO', '550e8400-e29b-41d4-a716-446655440010', '{}', true, '2024-02-01 00:00:00'),
('550e8400-e29b-41d4-a716-446655440103', '550e8400-e29b-41d4-a716-446655440000', 'PROTESTO', 'Protesto de Titulos', 'INATIVO', '550e8400-e29b-41d4-a716-446655440010', '{}', false, '2024-03-01 00:00:00'),
('550e8400-e29b-41d4-a716-446655440104', '550e8400-e29b-41d4-a716-446655440000', 'IMOVEIS', 'Registro de Imoveis', 'ATIVO', '550e8400-e29b-41d4-a716-446655440010', '{"numero_ri": "01", "circunscricao": "1a", "comarca": "Sao Paulo"}', true, '2024-04-01 00:00:00');

-- Tenant B
INSERT INTO competencias (id, tenant_id, tipo, nome, status, responsavel_id, campos_especificos, configurada, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440105', '550e8400-e29b-41d4-a716-446655440001', 'NOTAS', 'Tabelionato de Notas B', 'ATIVO', '550e8400-e29b-41d4-a716-446655440012', '{"numero_tabelionato": "2o", "comarca": "Rio de Janeiro"}', true, '2024-02-01 00:00:00'),
('550e8400-e29b-41d4-a716-446655440106', '550e8400-e29b-41d4-a716-446655440001', 'CIVIL', 'Registro Civil B', 'ATIVO', '550e8400-e29b-41d4-a716-446655440012', '{"numero_rcpn": "02", "circunscricao": "2a"}', true, '2024-03-01 00:00:00');

-- ================================================
-- CONFIGURACOES
-- ================================================

INSERT INTO competencias_configuracao (competencia_id, configuracao, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440100',
'{"geral": {"nome_exibicao": "Tabelionato de Notas", "cor_tema": "#1E40AF", "email_notificacoes": "notas@cartorio-a.com.br"}, "numeracao": {"formato": "SEQUENCIAL", "proximo_numero": 1, "prefixo": "NOT", "sufixo": "", "zerar_anualmente": true}, "series": {"series_padrao": ["Escrituras", "Procuracoes", "Atas"], "permitir_novas": true, "formato_nome": "Livro {numero} - {tipo}"}, "integracao": {"api_habilitada": true, "webhook_url": "https://webhook.site/abc123", "api_key": "comp_test_abc123xyz456"}}',
'2024-01-01 00:00:00');

-- ================================================
-- FIM DO SETUP
-- ================================================
```

---

### Script de Teardown

```sql
-- ================================================
-- TEARDOWN - RF002 Backend
-- ================================================

DELETE FROM competencias_configuracao WHERE competencia_id IN (
  SELECT id FROM competencias WHERE tenant_id IN (
    '550e8400-e29b-41d4-a716-446655440000',
    '550e8400-e29b-41d4-a716-446655440001'
  )
);

DELETE FROM atos WHERE competencia_id IN (
  SELECT id FROM competencias WHERE tenant_id IN (
    '550e8400-e29b-41d4-a716-446655440000',
    '550e8400-e29b-41d4-a716-446655440001'
  )
);

DELETE FROM competencias WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001'
);

DELETE FROM users WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001'
);

DELETE FROM tenants WHERE id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001'
);
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-TENANT-01 | TC-BE-01 a TC-BE-38 | Tenant principal de testes |
| MT-TENANT-02 | TC-BE-19, TC-BE-31 | Tenant para testes cross-tenant |
| MT-USER-01 | TC-BE-01 a TC-BE-38 | Usuario admin de testes |
| MT-USER-02 | TC-BE-14 | Usuario sem permissao |
| MT-USER-03 | TC-BE-19 | Usuario de outro tenant |
| MT-COMPETENCIA-01 | TC-BE-01, TC-BE-16, TC-BE-22 | Competencia NOTAS ativa |
| MT-COMPETENCIA-02 | TC-BE-02 | Competencia CIVIL ativa |
| MT-COMPETENCIA-03 | TC-BE-23 | Competencia RTD inativa |
| MT-COMPETENCIA-04 | TC-BE-25 | Competencia nao configurada |
| MT-COMPETENCIA-06 | TC-BE-19, TC-BE-31 | Competencia de outro tenant |
| MT-CONFIG-01 | TC-BE-26, TC-BE-27 | Configuracao completa |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
