# Massa de Teste Backend - RF093

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF093 - Endpoint GetPagesByRange (Smart Retrieval)
**TC Relacionado:** TC-RF093-Backend
**Tipo:** Backend (API)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Tenants | 2 | MT-TENANT-01, MT-TENANT-02 |
| Usuarios | 2 | MT-USER-01, MT-USER-02 |
| Tokens JWT | 4 | MT-JWT-01 a MT-JWT-04 |
| Dados de Teste | 10+ | Conforme necessidade do RF |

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

---

## Usuarios

### MT-USER-01 - Admin Tenant A

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440010 |
| **Tenant** | MT-TENANT-01 |
| **Email** | admin@cartorio-a.com.br |
| **Roles** | ["Admin", "API_User"] |

---

## Tokens JWT

### MT-JWT-01 - Token valido do Tenant A

| Campo | Valor |
|-------|-------|
| **ID** | MT-JWT-01 |
| **Tenant ID** | 550e8400-e29b-41d4-a716-446655440000 |
| **Scopes** | books:read books:write pages:read pages:write |
| **Expires At** | 2025-12-01 23:59:59 |

---

## Dados Especificos do Endpoint GetPagesByRange (Smart Retrieval)

_Massa de teste especifica para as operacoes deste RF_

---

## Scripts de Setup

```sql
-- ================================================
-- MASSA DE TESTE - RF093 Backend
-- ================================================

-- Setup completo dos dados necessarios
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-TENANT-01 | Todos | Tenant principal de testes |
| MT-USER-01 | Todos | Usuario com permissoes completas |
| MT-JWT-01 | Testes positivos | Token valido |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial - Script automatizado |
