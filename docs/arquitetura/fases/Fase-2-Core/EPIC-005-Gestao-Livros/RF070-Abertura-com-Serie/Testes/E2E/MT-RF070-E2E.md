# Massa de Teste E2E - RF070

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF070 - Abertura com Serie
**TC Relacionado:** TC-RF070-E2E
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Usuarios E2E | 1 | Reusa MT-E2E-USER-ADMIN do RF001 |
| Series E2E | 4 | MT-E2E-SERIE-* |
| Livros E2E | 8 | Distribuidos entre series |

---

## Principio de Massa E2E

> **E2E usa dados REAIS no banco de dados.**
> Scripts de seed garantem estado consistente.

---

## Series E2E

### MT-E2E-SERIE-SEDE - Serie Principal

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-SERIE-SEDE |
| **UUID** | 550e8400-e29b-41d4-a716-446655440200 |
| **Codigo** | SEDE |
| **Nome** | Serie Sede Principal |
| **Competencia** | CIVIL |
| **Tenant** | MT-E2E-TENANT-A |
| **Status** | ATIVO |
| **Is_Padrao** | true |
| **Livros** | 5 |

---

### MT-E2E-SERIE-DISTRITO01 - Serie Distrito 01

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-SERIE-DISTRITO01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440201 |
| **Codigo** | DISTRITO-01 |
| **Nome** | Serie Distrito 01 |
| **Status** | ATIVO |
| **Is_Padrao** | false |
| **Livros** | 3 |

---

### MT-E2E-SERIE-DISTRITO02 - Serie Distrito 02

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-SERIE-DISTRITO02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440202 |
| **Codigo** | DISTRITO-02 |
| **Tenant** | MT-E2E-TENANT-A |
| **Status** | ATIVO |
| **Is_Padrao** | false |
| **Livros** | 0 |

**Uso:** Serie vazia para testes de criacao

---

## Livros E2E

### Livros da Serie SEDE (5 livros)

| ID | UUID | Numero | Serie | Tipo | Storage Path |
|----|------|--------|-------|------|--------------|
| 1 | uuid...300 | 1 | SEDE | LIVRO_A | /tenant/CIVIL/SEDE/LIVRO_A/001/ |
| 2 | uuid...301 | 2 | SEDE | LIVRO_A | /tenant/CIVIL/SEDE/LIVRO_A/002/ |
| 3 | uuid...302 | 3 | SEDE | LIVRO_A | /tenant/CIVIL/SEDE/LIVRO_A/003/ |
| 4 | uuid...303 | 4 | SEDE | LIVRO_B | /tenant/CIVIL/SEDE/LIVRO_B/004/ |
| 5 | uuid...304 | 5 | SEDE | LIVRO_A | /tenant/CIVIL/SEDE/LIVRO_A/005/ |

---

### Livros da Serie DISTRITO-01 (3 livros)

| ID | UUID | Numero | Serie | Tipo |
|----|------|--------|-------|------|
| 6 | uuid...305 | 1 | DISTRITO-01 | LIVRO_A |
| 7 | uuid...306 | 2 | DISTRITO-01 | LIVRO_A |
| 8 | uuid...307 | 3 | DISTRITO-01 | LIVRO_A |

---

## Script de Seed

```sql
-- ================================================
-- SEED E2E - RF070
-- ================================================

-- Limpar dados E2E anteriores
DELETE FROM livros WHERE serie_id IN (
  SELECT id FROM series WHERE tenant_id = '550e8400-e29b-41d4-a716-446655440000'
);
DELETE FROM series WHERE tenant_id = '550e8400-e29b-41d4-a716-446655440000';

-- ================================================
-- SERIES
-- ================================================

INSERT INTO series (id, tenant_id, competencia_id, codigo, nome, status, is_padrao, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440200', '550e8400-e29b-41d4-a716-446655440000', 'uuid-comp-civil', 'SEDE', 'Serie Sede Principal', 'ATIVO', true, NOW()),
('550e8400-e29b-41d4-a716-446655440201', '550e8400-e29b-41d4-a716-446655440000', 'uuid-comp-civil', 'DISTRITO-01', 'Serie Distrito 01', 'ATIVO', false, NOW()),
('550e8400-e29b-41d4-a716-446655440202', '550e8400-e29b-41d4-a716-446655440000', 'uuid-comp-civil', 'DISTRITO-02', 'Serie Distrito 02', 'ATIVO', false, NOW());

-- ================================================
-- LIVROS
-- ================================================

-- Livros da SEDE
INSERT INTO livros (id, tenant_id, competencia_id, serie_id, tipo_livro_id, numero, status, storage_path, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440300', '550e8400-e29b-41d4-a716-446655440000', 'uuid-comp-civil', '550e8400-e29b-41d4-a716-446655440200', 'uuid-tipo-livro-a', 1, 'ABERTO', '/tenant-a/CIVIL/SEDE/LIVRO_A/001/', NOW()),
('550e8400-e29b-41d4-a716-446655440301', '550e8400-e29b-41d4-a716-446655440000', 'uuid-comp-civil', '550e8400-e29b-41d4-a716-446655440200', 'uuid-tipo-livro-a', 2, 'ABERTO', '/tenant-a/CIVIL/SEDE/LIVRO_A/002/', NOW()),
('550e8400-e29b-41d4-a716-446655440302', '550e8400-e29b-41d4-a716-446655440000', 'uuid-comp-civil', '550e8400-e29b-41d4-a716-446655440200', 'uuid-tipo-livro-a', 3, 'ABERTO', '/tenant-a/CIVIL/SEDE/LIVRO_A/003/', NOW()),
('550e8400-e29b-41d4-a716-446655440303', '550e8400-e29b-41d4-a716-446655440000', 'uuid-comp-civil', '550e8400-e29b-41d4-a716-446655440200', 'uuid-tipo-livro-b', 4, 'ABERTO', '/tenant-a/CIVIL/SEDE/LIVRO_B/004/', NOW()),
('550e8400-e29b-41d4-a716-446655440304', '550e8400-e29b-41d4-a716-446655440000', 'uuid-comp-civil', '550e8400-e29b-41d4-a716-446655440200', 'uuid-tipo-livro-a', 5, 'ENCERRADO', '/tenant-a/CIVIL/SEDE/LIVRO_A/005/', NOW());

-- Livros da DISTRITO-01
INSERT INTO livros (id, tenant_id, competencia_id, serie_id, tipo_livro_id, numero, status, storage_path, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440305', '550e8400-e29b-41d4-a716-446655440000', 'uuid-comp-civil', '550e8400-e29b-41d4-a716-446655440201', 'uuid-tipo-livro-a', 1, 'ABERTO', '/tenant-a/CIVIL/DISTRITO-01/LIVRO_A/001/', NOW()),
('550e8400-e29b-41d4-a716-446655440306', '550e8400-e29b-41d4-a716-446655440000', 'uuid-comp-civil', '550e8400-e29b-41d4-a716-446655440201', 'uuid-tipo-livro-a', 2, 'ABERTO', '/tenant-a/CIVIL/DISTRITO-01/LIVRO_A/002/', NOW()),
('550e8400-e29b-41d4-a716-446655440307', '550e8400-e29b-41d4-a716-446655440000', 'uuid-comp-civil', '550e8400-e29b-41d4-a716-446655440201', 'uuid-tipo-livro-a', 3, 'ABERTO', '/tenant-a/CIVIL/DISTRITO-01/LIVRO_A/003/', NOW());

-- ================================================
-- FIM DO SEED
-- ================================================
```

---

## Cypress Commands

```typescript
// cypress/support/commands.ts

Cypress.Commands.add('criarSerie', (codigo: string, nome: string) => {
  cy.visit('/series/novo');
  cy.get('[data-testid="serie-codigo"]').type(codigo);
  cy.get('[data-testid="serie-nome"]').type(nome);
  cy.get('[data-testid="serie-competencia"]').select('CIVIL');
  cy.get('[data-testid="save-button"]').click();
  cy.get('[data-testid="toast-success"]').should('be.visible');
});

Cypress.Commands.add('criarLivro', (serieId: string, numero: number) => {
  cy.visit('/livros/novo');
  cy.get('[data-testid="livro-serie"]').select(serieId);
  cy.get('[data-testid="livro-numero"]').clear().type(numero.toString());
  cy.get('[data-testid="livro-tipo"]').select('LIVRO_A');
  cy.get('[data-testid="save-button"]').click();
});
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-E2E-SERIE-SEDE | TC-E2E-01, TC-E2E-02, TC-E2E-05 | Serie principal de testes |
| MT-E2E-SERIE-DISTRITO01 | TC-E2E-02, TC-E2E-03 | Serie secundaria |
| MT-E2E-SERIE-DISTRITO02 | TC-E2E-01 | Serie vazia para criacao |
| Livros SEDE | TC-E2E-03, TC-E2E-05 | Dados para filtros e validacoes |

---

## Checklist Pre-Execucao

- [ ] Ambiente de test/staging disponivel
- [ ] Banco de dados resetado
- [ ] Seed executado com sucesso
- [ ] Series criadas corretamente
- [ ] Livros distribuidos entre series
- [ ] Usuario admin cadastrado
- [ ] API rodando

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
