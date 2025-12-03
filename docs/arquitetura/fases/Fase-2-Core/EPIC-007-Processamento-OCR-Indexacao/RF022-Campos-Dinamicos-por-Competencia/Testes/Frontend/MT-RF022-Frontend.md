# Massa de Teste Frontend - RF022

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF022 - Campos Dinamicos por Competencia
**TC Relacionado:** TC-RF022-Frontend
**Tipo:** Frontend

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Usuarios | 3 | MT-USER-01 a MT-USER-03 |
| Documentos | 5 | MT-DOC-01 a MT-DOC-05 |
| Metadados | 5 | MT-META-01 a MT-META-05 |
| Dados Invalidos | 3 | MT-INVALID-01 a MT-INVALID-03 |

---

## Usuarios de Teste

### MT-USER-01 - Usuario Principal

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-01 |
| **Email** | operador@cartorio-teste.com.br |
| **Roles** | ["Operador", "Indexador"] |
| **Tenant** | Tenant de Teste A |

---

## Documentos de Teste

### MT-DOC-01 - Documento Principal

| Campo | Valor |
|-------|-------|
| **ID** | MT-DOC-01 |
| **Tipo** | NOTAS - ESCRITURA |
| **Status** | Ativo |
| **Tenant** | Tenant de Teste A |

---

## Scripts de Setup

```sql
-- Setup de massa de teste para RF022
-- Campos Dinamicos por Competencia

INSERT INTO users (id, email, roles, tenant_id, created_at) VALUES
('mt-user-01', 'operador@cartorio-teste.com.br', '["Operador", "Indexador"]', 'tenant-test-a', NOW());

INSERT INTO documentos (id, tipo, status, tenant_id, created_at) VALUES
('mt-doc-01', 'NOTAS', 'ATIVO', 'tenant-test-a', NOW());
```

---

## Scripts de Teardown

```sql
-- Limpeza de massa de teste para RF022

DELETE FROM documentos WHERE id LIKE 'mt-doc-%';
DELETE FROM users WHERE id LIKE 'mt-user-%';
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-USER-01 | TC-Fr-01 a TC-Fr-10 | Usuario principal de testes |
| MT-DOC-01 | TC-Fr-01 a TC-Fr-08 | Documento para testes |

Consulte RF001/Testes/Frontend/MT-RF001-Frontend.md para estrutura completa.

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
