# Massa de Teste Backend - RF063

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF063 - Fechamento de Livro
**TC Relacionado:** TC-RF063-Backend
**Tipo:** Backend (API)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Tenants | 2 | MT-TENANT-01, MT-TENANT-02 |
| Usuarios | 3 | MT-USER-01 a MT-USER-03 |
| Livros | 6 | MT-LIVRO-01 a MT-LIVRO-06 |
| Atos | 10 | MT-ATO-01 a MT-ATO-10 |
| Autorizacoes | 2 | MT-AUTORIZACAO-01, MT-AUTORIZACAO-02 |
| Termos | 2 | MT-TERMO-01, MT-TERMO-02 |

---

## Tenants

### MT-TENANT-01 - Cartorio A (Principal)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TENANT-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440000 |
| **Nome** | Cartorio do 1o Oficio de Notas |
| **CNPJ** | 12.345.678/0001-01 |
| **Status** | ATIVO |

```sql
INSERT INTO tenants (id, nome, cnpj, status, plano, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440000',
  'Cartorio do 1o Oficio de Notas',
  '12345678000101',
  'ATIVO',
  'PREMIUM',
  '2024-01-01 00:00:00'
);
```

---

### MT-TENANT-02 - Cartorio B (Secundario)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TENANT-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440001 |
| **Nome** | Cartorio do 2o Oficio de Notas |
| **CNPJ** | 98.765.432/0001-99 |
| **Status** | ATIVO |

```sql
INSERT INTO tenants (id, nome, cnpj, status, plano, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440001',
  'Cartorio do 2o Oficio de Notas',
  '98765432000199',
  'ATIVO',
  'BASICO',
  '2024-02-01 00:00:00'
);
```

---

## Usuarios

### MT-USER-01 - Admin Tenant A

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440010 |
| **Tenant** | MT-TENANT-01 |
| **Email** | admin@cartorio-a.com.br |
| **Senha** | Admin@123 |
| **Roles** | ["Admin", "Operador"] |

```sql
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440010',
  '550e8400-e29b-41d4-a716-446655440000',
  'admin@cartorio-a.com.br',
  '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.i8WPH',
  'Administrador Cartorio A',
  'ATIVO',
  '["Admin", "Operador"]',
  '2024-01-01 00:00:00'
);
```

---

### MT-USER-02 - Operador Sem Permissao

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440011 |
| **Tenant** | MT-TENANT-01 |
| **Email** | operador@cartorio-a.com.br |
| **Senha** | Oper@123 |
| **Roles** | ["Operador"] |

**Uso:** Testar bloqueio de permissao

---

### MT-USER-03 - Admin Tenant B

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-03 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440012 |
| **Tenant** | MT-TENANT-02 |
| **Email** | admin@cartorio-b.com.br |
| **Senha** | Admin@123 |
| **Roles** | ["Admin"] |

**Uso:** Testes cross-tenant

---

## Livros

### MT-LIVRO-01 - Livro Aberto (Tenant A)

| Campo | Valor |
|-------|-------|
| **ID** | MT-LIVRO-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440100 |
| **Tenant** | MT-TENANT-01 |
| **Numero** | 1 |
| **Tipo** | ESCRITURAS |
| **Status** | ABERTO |
| **Total Folhas** | 500 |
| **Folhas Utilizadas** | 450 |

```sql
INSERT INTO livros (id, tenant_id, numero, tipo, competencia, status, total_folhas, folhas_utilizadas, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440100',
  '550e8400-e29b-41d4-a716-446655440000',
  1,
  'ESCRITURAS',
  'NOTAS',
  'ABERTO',
  500,
  450,
  '2024-01-01'
);
```

**Uso:** TC-BE-01 (fechar livro), TC-BE-04 (resumo fechamento)

---

### MT-LIVRO-02 - Livro Fechado (Tenant A)

| Campo | Valor |
|-------|-------|
| **ID** | MT-LIVRO-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440101 |
| **Tenant** | MT-TENANT-01 |
| **Numero** | 2 |
| **Status** | FECHADO |
| **Data Encerramento** | 2024-11-30 |
| **Motivo** | ENCERRAMENTO_ANUAL |

```sql
INSERT INTO livros (id, tenant_id, numero, tipo, competencia, status, data_encerramento, motivo_fechamento, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440101',
  '550e8400-e29b-41d4-a716-446655440000',
  2,
  'ESCRITURAS',
  'NOTAS',
  'FECHADO',
  '2024-11-30',
  'ENCERRAMENTO_ANUAL',
  '2024-01-01'
);
```

**Uso:** TC-BE-02 (bloquear insercao), TC-BE-13 (reabertura)

---

### MT-LIVRO-03 - Livro com Pendencias

| Campo | Valor |
|-------|-------|
| **ID** | MT-LIVRO-03 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440102 |
| **Tenant** | MT-TENANT-01 |
| **Status** | ABERTO |
| **Atos Rascunho** | 2 |

**Uso:** TC-BE-03 (validar pendencias)

---

### MT-LIVRO-04 - Livro Arquivado

| Campo | Valor |
|-------|-------|
| **ID** | MT-LIVRO-04 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440103 |
| **Status** | ARQUIVADO |
| **Data Arquivamento** | 2023-12-01 |

**Uso:** Testar bloqueio de reabertura

---

### MT-LIVRO-05 - Livro Tenant B

| Campo | Valor |
|-------|-------|
| **ID** | MT-LIVRO-05 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440104 |
| **Tenant** | MT-TENANT-02 |
| **Status** | ABERTO |

**Uso:** TC-BE-23 (testes cross-tenant)

---

### MT-LIVRO-06 - Livro Vazio

| Campo | Valor |
|-------|-------|
| **ID** | MT-LIVRO-06 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440105 |
| **Status** | ABERTO |
| **Total Atos** | 0 |

**Uso:** Teste de borda (fechar livro vazio)

---

## Atos

### MT-ATO-01 - Ato em Livro Fechado

| Campo | Valor |
|-------|-------|
| **ID** | MT-ATO-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440150 |
| **Livro** | MT-LIVRO-02 (FECHADO) |
| **Numero** | 100 |
| **Status** | FINALIZADO |

```sql
INSERT INTO atos (id, livro_id, numero, tipo, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440150',
  '550e8400-e29b-41d4-a716-446655440101',
  100,
  'ESCRITURA_COMPRA_VENDA',
  'FINALIZADO',
  '2024-06-01'
);
```

**Uso:** TC-BE-17 (retificacao)

---

### MT-ATO-02 e MT-ATO-03 - Atos em Rascunho

| Campo | Valor |
|-------|-------|
| **IDs** | MT-ATO-02, MT-ATO-03 |
| **Livro** | MT-LIVRO-03 |
| **Status** | RASCUNHO |

**Uso:** TC-BE-03 (validar pendencias)

---

## Autorizacoes de Reabertura

### MT-AUTORIZACAO-01 - Autorizacao Aprovada

| Campo | Valor |
|-------|-------|
| **ID** | MT-AUTORIZACAO-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440300 |
| **Livro** | MT-LIVRO-02 |
| **Solicitante** | MT-USER-01 |
| **Aprovador** | Super Admin |
| **Status** | APROVADA |
| **Motivo** | ERRO_FECHAMENTO |

```sql
INSERT INTO autorizacoes_reabertura (id, livro_id, solicitante_id, aprovador_id, status, motivo, justificativa, created_at, aprovado_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440300',
  '550e8400-e29b-41d4-a716-446655440101',
  '550e8400-e29b-41d4-a716-446655440010',
  '550e8400-e29b-41d4-a716-446655440099',
  'APROVADA',
  'ERRO_FECHAMENTO',
  'Livro fechado por engano antes da finalizacao de todos os atos',
  '2024-12-01',
  '2024-12-01'
);
```

**Uso:** TC-BE-13 (reabrir com autorizacao)

---

### MT-AUTORIZACAO-02 - Autorizacao Pendente

| Campo | Valor |
|-------|-------|
| **ID** | MT-AUTORIZACAO-02 |
| **Status** | PENDENTE |

**Uso:** Testar bloqueio (autorizacao nao aprovada)

---

## Termos de Encerramento

### MT-TERMO-01 - Termo Gerado

| Campo | Valor |
|-------|-------|
| **ID** | MT-TERMO-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440200 |
| **Livro** | MT-LIVRO-02 |
| **Status** | PENDENTE_ASSINATURA |
| **PDF Path** | /termos/2024/termo-livro-2.pdf |

```sql
INSERT INTO termos_encerramento (id, livro_id, tenant_id, status, pdf_path, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440200',
  '550e8400-e29b-41d4-a716-446655440101',
  '550e8400-e29b-41d4-a716-446655440000',
  'PENDENTE_ASSINATURA',
  '/termos/2024/termo-livro-2.pdf',
  '2024-11-30'
);
```

**Uso:** TC-BE-09 (verificar termo gerado)

---

## Scripts de Setup

### Script Completo de Setup

```sql
-- ================================================
-- MASSA DE TESTE - RF063 Backend
-- ================================================

-- Limpar dados existentes
DELETE FROM retificacoes WHERE ato_id IN (
  SELECT id FROM atos WHERE livro_id IN (
    SELECT id FROM livros WHERE tenant_id IN (
      '550e8400-e29b-41d4-a716-446655440000',
      '550e8400-e29b-41d4-a716-446655440001'
    )
  )
);
DELETE FROM atos WHERE livro_id IN (
  SELECT id FROM livros WHERE tenant_id IN (
    '550e8400-e29b-41d4-a716-446655440000',
    '550e8400-e29b-41d4-a716-446655440001'
  )
);
DELETE FROM termos_encerramento WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001'
);
DELETE FROM autorizacoes_reabertura WHERE livro_id IN (
  SELECT id FROM livros WHERE tenant_id IN (
    '550e8400-e29b-41d4-a716-446655440000',
    '550e8400-e29b-41d4-a716-446655440001'
  )
);
DELETE FROM livros WHERE tenant_id IN (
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

-- TENANTS
INSERT INTO tenants (id, nome, cnpj, status, plano, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440000', 'Cartorio do 1o Oficio de Notas', '12345678000101', 'ATIVO', 'PREMIUM', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440001', 'Cartorio do 2o Oficio de Notas', '98765432000199', 'ATIVO', 'BASICO', '2024-02-01');

-- USUARIOS
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440010', '550e8400-e29b-41d4-a716-446655440000', 'admin@cartorio-a.com.br', '$2b$12$hash', 'Admin A', 'ATIVO', '["Admin"]', NOW()),
('550e8400-e29b-41d4-a716-446655440011', '550e8400-e29b-41d4-a716-446655440000', 'operador@cartorio-a.com.br', '$2b$12$hash', 'Operador A', 'ATIVO', '["Operador"]', NOW()),
('550e8400-e29b-41d4-a716-446655440012', '550e8400-e29b-41d4-a716-446655440001', 'admin@cartorio-b.com.br', '$2b$12$hash', 'Admin B', 'ATIVO', '["Admin"]', NOW());

-- LIVROS
INSERT INTO livros (id, tenant_id, numero, tipo, competencia, status, total_folhas, folhas_utilizadas, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440100', '550e8400-e29b-41d4-a716-446655440000', 1, 'ESCRITURAS', 'NOTAS', 'ABERTO', 500, 450, '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440101', '550e8400-e29b-41d4-a716-446655440000', 2, 'ESCRITURAS', 'NOTAS', 'FECHADO', 500, 500, '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440102', '550e8400-e29b-41d4-a716-446655440000', 3, 'PROCURACOES', 'NOTAS', 'ABERTO', 500, 100, '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440103', '550e8400-e29b-41d4-a716-446655440000', 4, 'ESCRITURAS', 'NOTAS', 'ARQUIVADO', 500, 500, '2023-01-01'),
('550e8400-e29b-41d4-a716-446655440104', '550e8400-e29b-41d4-a716-446655440001', 1, 'ESCRITURAS', 'NOTAS', 'ABERTO', 500, 200, '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440105', '550e8400-e29b-41d4-a716-446655440000', 5, 'ESCRITURAS', 'NOTAS', 'ABERTO', 500, 0, '2024-01-01');

-- ATOS
INSERT INTO atos (id, livro_id, numero, tipo, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440150', '550e8400-e29b-41d4-a716-446655440101', 100, 'ESCRITURA_COMPRA_VENDA', 'FINALIZADO', '2024-06-01'),
('550e8400-e29b-41d4-a716-446655440151', '550e8400-e29b-41d4-a716-446655440102', 1, 'PROCURACAO', 'RASCUNHO', NOW()),
('550e8400-e29b-41d4-a716-446655440152', '550e8400-e29b-41d4-a716-446655440102', 2, 'PROCURACAO', 'RASCUNHO', NOW());

-- TERMOS DE ENCERRAMENTO
INSERT INTO termos_encerramento (id, livro_id, tenant_id, status, pdf_path, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440200', '550e8400-e29b-41d4-a716-446655440101', '550e8400-e29b-41d4-a716-446655440000', 'PENDENTE_ASSINATURA', '/termos/termo-livro-2.pdf', '2024-11-30');

-- AUTORIZACOES
INSERT INTO autorizacoes_reabertura (id, livro_id, solicitante_id, status, motivo, justificativa, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440300', '550e8400-e29b-41d4-a716-446655440101', '550e8400-e29b-41d4-a716-446655440010', 'APROVADA', 'ERRO_FECHAMENTO', 'Fechado por engano', NOW());
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-TENANT-01 | Todos | Tenant principal |
| MT-TENANT-02 | TC-BE-23 | Testes cross-tenant |
| MT-USER-01 | TC-BE-01 a TC-BE-22 | Usuario principal |
| MT-USER-02 | TC-BE-16 | Sem permissao |
| MT-USER-03 | TC-BE-23 | Cross-tenant |
| MT-LIVRO-01 | TC-BE-01, TC-BE-04 | Livro aberto |
| MT-LIVRO-02 | TC-BE-02, TC-BE-13 | Livro fechado |
| MT-LIVRO-03 | TC-BE-03 | Com pendencias |
| MT-LIVRO-05 | TC-BE-23 | Outro tenant |
| MT-ATO-01 | TC-BE-17 | Retificacao |
| MT-AUTORIZACAO-01 | TC-BE-13 | Reabertura |
| MT-TERMO-01 | TC-BE-09 | Termo gerado |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
