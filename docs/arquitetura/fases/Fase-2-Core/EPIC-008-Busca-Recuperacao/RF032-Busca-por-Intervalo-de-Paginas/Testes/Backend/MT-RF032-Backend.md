# Massa de Teste Backend - RF032

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF032 - Busca por Intervalo de Paginas
**TC Relacionado:** TC-RF032-Backend
**Tipo:** Backend (API + Elasticsearch)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Livros | 5 | A-001 a A-005 |
| Paginas por Livro | 500 | 1 a 500 |
| Documentos Total | 2500 | - |
| Tenants | 2 | tenant-a, tenant-b |

---

## Documentos por Livro e Pagina

### MT-BE-DOCS-PAGINAS (Tenant A)

```sql
-- Livro A-001: 500 paginas
INSERT INTO documentos (id, tenant_id, numero, tipo, nome, livro, pagina, data_registro)
SELECT
  'doc-a001-' || generate_series,
  'tenant-a',
  'A001-' || generate_series,
  (ARRAY['NASCIMENTO', 'CASAMENTO', 'OBITO'])[1 + (generate_series % 3)],
  'Pessoa A001 Pag ' || generate_series,
  'A-001',
  generate_series,
  '2024-01-01'::date
FROM generate_series(1, 500);

-- Livro A-002: 500 paginas
INSERT INTO documentos (id, tenant_id, numero, tipo, nome, livro, pagina, data_registro)
SELECT
  'doc-a002-' || generate_series,
  'tenant-a',
  'A002-' || generate_series,
  'NASCIMENTO',
  'Pessoa A002 Pag ' || generate_series,
  'A-002',
  generate_series,
  '2024-01-01'::date
FROM generate_series(1, 500);

-- Livro B-001: 300 paginas
INSERT INTO documentos (id, tenant_id, numero, tipo, nome, livro, pagina, data_registro)
SELECT
  'doc-b001-' || generate_series,
  'tenant-a',
  'B001-' || generate_series,
  'CASAMENTO',
  'Casal B001 Pag ' || generate_series,
  'B-001',
  generate_series,
  '2024-01-01'::date
FROM generate_series(1, 300);
```

---

## Casos Especiais

### MT-BE-PAGINA-EXATA

```sql
-- Documento especifico para teste de pagina exata
INSERT INTO documentos (id, tenant_id, numero, tipo, nome, livro, pagina, data_registro)
VALUES
('doc-exact-125', 'tenant-a', '12345', 'NASCIMENTO', 'Joao da Silva Santos', 'A-001', 125, '2024-01-15');
```

---

## Intervalos de Teste

### MT-BE-INTERVALOS

| Intervalo | Livro | Resultado Esperado |
|-----------|-------|-------------------|
| 100-150 | A-001 | 51 documentos |
| 1-500 | A-001 | 500 documentos |
| 9000-9999 | A-001 | 0 documentos |
| 200-250 | A-002 | 51 documentos |

---

## Indice Elasticsearch

### MT-BE-INDEX-PAGINAS

```json
{
  "index": "ged_documentos",
  "mappings": {
    "properties": {
      "tenant_id": {"type": "keyword"},
      "numero": {"type": "keyword"},
      "tipo": {"type": "keyword"},
      "nome": {"type": "text", "analyzer": "brazilian"},
      "livro": {"type": "keyword"},
      "pagina": {"type": "integer"},
      "data_registro": {"type": "date"}
    }
  }
}
```

---

## Script de Indexacao

```typescript
// seed-elasticsearch-paginas.ts
import { Client } from '@elastic/elasticsearch';

const client = new Client({ node: 'http://localhost:9200' });

export async function seedElasticsearchPaginas() {
  await client.indices.delete({
    index: 'ged_documentos',
    ignore_unavailable: true
  });

  await client.indices.create({
    index: 'ged_documentos',
    body: MT_BE_INDEX_PAGINAS
  });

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
        livro: doc.livro,
        pagina: doc.pagina,
        data_registro: doc.data_registro
      }
    });
  }

  await client.indices.refresh({ index: 'ged_documentos' });
}
```

---

## Queries de Validacao

### Verificar Distribuicao por Livro

```sql
SELECT livro, COUNT(*), MIN(pagina), MAX(pagina)
FROM documentos
WHERE tenant_id = 'tenant-a'
GROUP BY livro;

-- Resultado esperado:
-- A-001: 500 docs, paginas 1-500
-- A-002: 500 docs, paginas 1-500
-- B-001: 300 docs, paginas 1-300
```

### Verificar Intervalo Especifico

```sql
SELECT COUNT(*)
FROM documentos
WHERE tenant_id = 'tenant-a'
  AND livro = 'A-001'
  AND pagina BETWEEN 100 AND 150;

-- Resultado esperado: 51
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-BE-DOCS-PAGINAS | TC-BE-01 a TC-BE-05 | Busca basica |
| MT-BE-PAGINA-EXATA | TC-BE-01 | Pagina exata |
| MT-BE-INTERVALOS | TC-BE-06 a TC-BE-09 | Intervalos complexos |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
