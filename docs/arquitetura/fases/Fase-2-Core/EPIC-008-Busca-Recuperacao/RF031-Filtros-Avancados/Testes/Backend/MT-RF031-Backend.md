# Massa de Teste Backend - RF031

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF031 - Filtros Avancados
**TC Relacionado:** TC-RF031-Backend
**Tipo:** Backend (API + Elasticsearch)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Documentos Indexados | 500 | Distribuidos entre 2 tenants |
| Tenants | 2 | tenant-a, tenant-b |
| Tipos de Documento | 3 | NASCIMENTO, CASAMENTO, OBITO |
| Livros | 5 | A-001 a A-005 |
| Anos | 3 | 2022, 2023, 2024 |

---

## Principio de Massa Backend

> **Backend usa dados REAIS no banco e Elasticsearch.**
> Seeds SQL + Scripts de indexacao.
> Estado resetado antes de cada suite de testes.

---

## Tenants

### MT-BE-TENANT-A

```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "nome": "Cartorio A",
  "total_docs": 300,
  "distribuicao": {
    "NASCIMENTO": 150,
    "CASAMENTO": 100,
    "OBITO": 50
  }
}
```

### MT-BE-TENANT-B

```json
{
  "id": "550e8400-e29b-41d4-a716-446655440001",
  "nome": "Cartorio B",
  "total_docs": 200,
  "distribuicao": {
    "NASCIMENTO": 100,
    "CASAMENTO": 70,
    "OBITO": 30
  }
}
```

---

## Documentos por Tipo

### MT-BE-DOCS-TIPOS (Tenant A)

```sql
-- Nascimentos
INSERT INTO documentos (id, tenant_id, numero, tipo, nome, data_registro, livro, pagina, competencia, serie)
SELECT
  'doc-nasc-' || generate_series,
  'tenant-a',
  'NASC-' || generate_series,
  'NASCIMENTO',
  'Pessoa Nasc ' || generate_series,
  '2024-01-01'::date + (generate_series || ' days')::interval,
  'A-00' || (1 + (generate_series % 3)),
  generate_series,
  'CIVIL',
  'SEDE'
FROM generate_series(1, 150);

-- Casamentos
INSERT INTO documentos (id, tenant_id, numero, tipo, nome, data_registro, livro, pagina, competencia, serie)
SELECT
  'doc-casa-' || generate_series,
  'tenant-a',
  'CASA-' || generate_series,
  'CASAMENTO',
  'Casal ' || generate_series,
  '2024-01-01'::date + (generate_series || ' days')::interval,
  'B-00' || (1 + (generate_series % 2)),
  generate_series,
  'CIVIL',
  'SEDE'
FROM generate_series(1, 100);

-- Obitos
INSERT INTO documentos (id, tenant_id, numero, tipo, nome, data_registro, livro, pagina, competencia, serie)
SELECT
  'doc-obito-' || generate_series,
  'tenant-a',
  'OBIT-' || generate_series,
  'OBITO',
  'Pessoa Obito ' || generate_series,
  '2024-01-01'::date + (generate_series || ' days')::interval,
  'C-001',
  generate_series,
  'CIVIL',
  'SEDE'
FROM generate_series(1, 50);
```

---

## Documentos por Periodo

### MT-BE-DOCS-DATAS

```sql
-- 2022
INSERT INTO documentos (tenant_id, tipo, data_registro, ano)
SELECT 'tenant-a', 'NASCIMENTO', '2022-01-01'::date + (generate_series || ' days')::interval, 2022
FROM generate_series(1, 50);

-- 2023
INSERT INTO documentos (tenant_id, tipo, data_registro, ano)
SELECT 'tenant-a', 'NASCIMENTO', '2023-01-01'::date + (generate_series || ' days')::interval, 2023
FROM generate_series(1, 75);

-- 2024
INSERT INTO documentos (tenant_id, tipo, data_registro, ano)
SELECT 'tenant-a', 'NASCIMENTO', '2024-01-01'::date + (generate_series || ' days')::interval, 2024
FROM generate_series(1, 150);
```

---

## Indice Elasticsearch

### MT-BE-INDEX-FILTERS

```json
{
  "index": "ged_documentos",
  "mappings": {
    "properties": {
      "tenant_id": {"type": "keyword"},
      "numero": {"type": "keyword"},
      "tipo": {"type": "keyword"},
      "nome": {"type": "text", "analyzer": "brazilian"},
      "data_registro": {"type": "date"},
      "ano": {"type": "integer"},
      "livro": {"type": "keyword"},
      "pagina": {"type": "integer"},
      "competencia": {"type": "keyword"},
      "serie": {"type": "keyword"}
    }
  }
}
```

---

## Agregacoes Esperadas

### MT-BE-AGGREGATIONS

```json
{
  "tenant_a": {
    "tipo": {
      "NASCIMENTO": 150,
      "CASAMENTO": 100,
      "OBITO": 50
    },
    "ano": {
      "2022": 50,
      "2023": 75,
      "2024": 175
    },
    "livro": {
      "A-001": 50,
      "A-002": 50,
      "A-003": 50,
      "B-001": 50,
      "B-002": 50,
      "C-001": 50
    },
    "competencia": {
      "CIVIL": 300
    }
  }
}
```

---

## Script de Indexacao

```typescript
// seed-elasticsearch-filters.ts
import { Client } from '@elastic/elasticsearch';

const client = new Client({ node: 'http://localhost:9200' });

export async function seedElasticsearchFilters() {
  // Deletar indice se existir
  await client.indices.delete({
    index: 'ged_documentos',
    ignore_unavailable: true
  });

  // Criar indice
  await client.indices.create({
    index: 'ged_documentos',
    body: MT_BE_INDEX_FILTERS
  });

  // Indexar documentos
  const docs = await loadDocsFromDatabase();

  for (const doc of docs) {
    await client.index({
      index: 'ged_documentos',
      id: doc.id,
      body: {
        tenant_id: doc.tenant_id,
        numero: doc.numero,
        tipo: doc.tipo,
        nome: doc.nome,
        data_registro: doc.data_registro,
        ano: new Date(doc.data_registro).getFullYear(),
        livro: doc.livro,
        pagina: doc.pagina,
        competencia: doc.competencia,
        serie: doc.serie
      }
    });
  }

  // Refresh
  await client.indices.refresh({ index: 'ged_documentos' });

  console.log('Elasticsearch indexado com sucesso');
}
```

---

## Queries de Validacao

### Verificar Distribuicao por Tipo

```sql
SELECT tipo, COUNT(*)
FROM documentos
WHERE tenant_id = 'tenant-a'
GROUP BY tipo;

-- Resultado esperado:
-- NASCIMENTO: 150
-- CASAMENTO: 100
-- OBITO: 50
```

### Verificar Distribuicao por Ano

```sql
SELECT EXTRACT(YEAR FROM data_registro) as ano, COUNT(*)
FROM documentos
WHERE tenant_id = 'tenant-a'
GROUP BY ano
ORDER BY ano;

-- Resultado esperado:
-- 2022: 50
-- 2023: 75
-- 2024: 175
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-BE-DOCS-TIPOS | TC-BE-01, TC-BE-07 | Filtros por tipo |
| MT-BE-DOCS-DATAS | TC-BE-02, TC-BE-12 a TC-BE-15 | Filtros de data |
| MT-BE-AGGREGATIONS | TC-BE-16 a TC-BE-18 | Agregacoes |
| MT-BE-TENANT-A/B | TC-BE-19 a TC-BE-20 | Isolamento |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
