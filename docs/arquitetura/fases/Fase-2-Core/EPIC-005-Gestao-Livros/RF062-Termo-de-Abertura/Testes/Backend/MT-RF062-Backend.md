# Massa de Teste Backend - RF062

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF062 - Termo de Abertura
**TC Relacionado:** TC-RF062-Backend
**Tipo:** Backend (API)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Tenants | 2 | MT-TENANT-01, MT-TENANT-02 |
| Usuarios | 3 | MT-USER-01, MT-USER-02, MT-USER-OPERADOR |
| Livros | 5 | MT-LIVRO-01 a MT-LIVRO-05 |
| Modelos de Termo | 2 | MT-MODELO-TERMO-01, MT-MODELO-TERMO-02 |
| Certificados | 4 | MT-CERT-A1-VALIDO, MT-CERT-A3-VALIDO, MT-CERT-EXPIRADO, MT-CERT-REVOGADO |
| Termos | 3 | MT-TERMO-PENDENTE, MT-TERMO-ASSINADO, MT-TERMO-ADULTERADO |

---

## Tenants

### MT-TENANT-01 - Cartorio A

| Campo | Valor |
|-------|-------|
| **UUID** | 650e8400-e29b-41d4-a716-446655440000 |
| **Nome** | 1º Ofício de Notas de São Paulo |
| **CNPJ** | 12.345.678/0001-01 |
| **CNS** | 12345-6 |
| **Comarca** | São Paulo/SP |
| **Status** | ATIVO |

### MT-TENANT-02 - Cartorio B

| Campo | Valor |
|-------|-------|
| **UUID** | 650e8400-e29b-41d4-a716-446655440001 |
| **Nome** | 2º Ofício de Registro Civil |
| **CNPJ** | 98.765.432/0001-99 |
| **Status** | ATIVO |

---

## Usuarios

### MT-USER-01 - Admin com Permissao de Assinatura

| Campo | Valor |
|-------|-------|
| **UUID** | 650e8400-e29b-41d4-a716-446655440010 |
| **Tenant** | MT-TENANT-01 |
| **Email** | admin@cartorio-a.com.br |
| **Senha** | Admin@123 |
| **Nome** | João da Silva |
| **Roles** | ["Admin", "ASSINAR_TERMO"] |

### MT-USER-OPERADOR - Operador sem Permissao

| Campo | Valor |
|-------|-------|
| **UUID** | 650e8400-e29b-41d4-a716-446655440012 |
| **Tenant** | MT-TENANT-01 |
| **Email** | operador@cartorio-a.com.br |
| **Roles** | ["Operador"] |

---

## Livros

### MT-LIVRO-01 - Livro com Termo Pendente

| Campo | Valor |
|-------|-------|
| **UUID** | 650e8400-e29b-41d4-a716-446655440100 |
| **Tenant** | MT-TENANT-01 |
| **Numero** | 100 |
| **Competencia** | NOTAS |
| **Tipo** | ESCRITURAS |
| **Total Folhas** | 500 |
| **Serie** | SEDE |

### MT-LIVRO-ASSINADO-01 - Livro com Termo Assinado

| Campo | Valor |
|-------|-------|
| **UUID** | 650e8400-e29b-41d4-a716-446655440102 |
| **Tenant** | MT-TENANT-01 |
| **Numero** | 101 |
| **Termo Status** | ASSINADO |

---

## Modelos de Termo

### MT-MODELO-TERMO-01 - Modelo Padrao

| Campo | Valor |
|-------|-------|
| **UUID** | 650e8400-e29b-41d4-a716-446655440200 |
| **Tenant** | MT-TENANT-01 |
| **Competencia** | NOTAS |
| **Template** | TERMO DE ABERTURA... {{NUMERO_LIVRO}} {{CARTORIO_NOME}} |

---

## Certificados Digitais

### MT-CERT-A1-VALIDO

| Campo | Valor |
|-------|-------|
| **Tipo** | A1 (PFX) |
| **Titular** | João da Silva |
| **Serial** | ABC123456789 |
| **Validade** | 2026-12-01 |
| **PIN** | senha123 |

### MT-CERT-EXPIRADO

| Campo | Valor |
|-------|-------|
| **Tipo** | A1 |
| **Validade** | 2023-12-01 |
| **Status** | EXPIRADO |

### MT-CERT-REVOGADO

| Campo | Valor |
|-------|-------|
| **Serial** | REVOKED123 |
| **Status** | REVOGADO |

---

## Termos

### MT-TERMO-PENDENTE

| Campo | Valor |
|-------|-------|
| **UUID** | 650e8400-e29b-41d4-a716-446655440300 |
| **Livro** | MT-LIVRO-01 |
| **Status** | PENDENTE_ASSINATURA |

### MT-TERMO-ASSINADO

| Campo | Valor |
|-------|-------|
| **UUID** | 650e8400-e29b-41d4-a716-446655440301 |
| **Livro** | MT-LIVRO-ASSINADO-01 |
| **Status** | ASSINADO |
| **Signatario** | João da Silva |

### MT-TERMO-ADULTERADO

| Campo | Valor |
|-------|-------|
| **Status** | ASSINADO |
| **PDF Modificado** | true |
| **Hash Invalido** | true |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
