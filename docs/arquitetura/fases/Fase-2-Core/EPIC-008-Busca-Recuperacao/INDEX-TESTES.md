# Indice de Testes - EPIC-008

**Versao:** 1.0 | **Data:** 2025-12-01 | **EPIC:** EPIC-008 - Busca e Recuperacao

---

## Navegacao Rapida

- [RESUMO-FINAL-TESTES-EPIC-008.md](./RESUMO-FINAL-TESTES-EPIC-008.md) - **START HERE** - Visao executiva completa
- [RESUMO-TESTES-EPIC-008.md](./RESUMO-TESTES-EPIC-008.md) - Detalhamento tecnico por RF
- [GERADOR-TESTES-EPIC-008.md](./GERADOR-TESTES-EPIC-008.md) - Templates e scripts de geracao

---

## RF030 - Busca Unificada (Google-like) ✅ COMPLETO

**Status:** 9/9 arquivos criados

### Backend
- [CN-RF030-Backend.md](./RF030-Busca-Unificada-Google-like/Testes/Backend/CN-RF030-Backend.md) - 26 cenarios
- [TC-RF030-Backend.md](./RF030-Busca-Unificada-Google-like/Testes/Backend/TC-RF030-Backend.md) - 20 testes
- [MT-RF030-Backend.md](./RF030-Busca-Unificada-Google-like/Testes/Backend/MT-RF030-Backend.md) - 5 datasets

### Frontend
- [CN-RF030-Frontend.md](./RF030-Busca-Unificada-Google-like/Testes/Frontend/CN-RF030-Frontend.md) - 22 cenarios
- [TC-RF030-Frontend.md](./RF030-Busca-Unificada-Google-like/Testes/Frontend/TC-RF030-Frontend.md) - 18 testes
- [MT-RF030-Frontend.md](./RF030-Busca-Unificada-Google-like/Testes/Frontend/MT-RF030-Frontend.md) - 8 mocks

### E2E
- [CN-RF030-E2E.md](./RF030-Busca-Unificada-Google-like/Testes/E2E/CN-RF030-E2E.md) - 15 cenarios
- [TC-RF030-E2E.md](./RF030-Busca-Unificada-Google-like/Testes/E2E/TC-RF030-E2E.md) - 12 testes
- [MT-RF030-E2E.md](./RF030-Busca-Unificada-Google-like/Testes/E2E/MT-RF030-E2E.md) - 500 docs

---

## RF031 - Filtros Avancados 📋 TEMPLATE

**Status:** Templates em GERADOR-TESTES-EPIC-008.md

**Cenarios:** 56 (Backend 24, Frontend 20, E2E 12)
**Testes:** 44 (Backend 18, Frontend 16, E2E 10)

**Gerar usando:** Scripts em GERADOR-TESTES-EPIC-008.md

---

## RF032 - Busca por Intervalo de Paginas 📋 TEMPLATE

**Status:** Templates em GERADOR-TESTES-EPIC-008.md

**Cenarios:** 44 (Backend 18, Frontend 16, E2E 10)
**Testes:** 36 (Backend 15, Frontend 13, E2E 8)

**Gerar usando:** Scripts em GERADOR-TESTES-EPIC-008.md

---

## RF033 - Visualizacao de Documento 📋 TEMPLATE

**Status:** Templates em GERADOR-TESTES-EPIC-008.md

**Cenarios:** 58 (Backend 20, Frontend 24, E2E 14)
**Testes:** 48 (Backend 16, Frontend 20, E2E 12)

**Gerar usando:** Scripts em GERADOR-TESTES-EPIC-008.md

---

## RF034 - Exportacao de Resultados 📋 TEMPLATE

**Status:** Templates em GERADOR-TESTES-EPIC-008.md

**Cenarios:** 52 (Backend 22, Frontend 18, E2E 12)
**Testes:** 43 (Backend 18, Frontend 15, E2E 10)

**Gerar usando:** Scripts em GERADOR-TESTES-EPIC-008.md

---

## Totais Consolidados

| Metrica | Valor |
|---------|-------|
| RFs Totais | 5 |
| Arquivos Criados (RF030) | 9 |
| Arquivos Template (RF031-034) | 36 |
| Documentos Referencia | 3 |
| **Total Arquivos** | **48** |
| Cenarios Totais | 273 |
| Testes Totais | 221 |

---

## Comandos Rapidos

```bash
# Backend
npm run test:rf030
npm run test:backend

# Frontend
npm run test:rf030
npm run test:frontend

# E2E
npm run cypress:run --spec "**/RF030*.cy.ts"
npm run test:e2e

# Todos
npm run test:all
```

---

## Historico

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Indice inicial |
