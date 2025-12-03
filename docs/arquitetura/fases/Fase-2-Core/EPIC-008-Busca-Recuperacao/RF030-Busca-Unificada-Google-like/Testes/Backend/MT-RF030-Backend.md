# Massa de Teste Backend - RF030

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF030 - Busca Unificada (Google-like)
**TC Relacionado:** TC-RF030-Backend
**Tipo:** Backend (API + Elasticsearch)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Documentos Indexados | 500 | Distribuidos entre 2 tenants |
| Tenants | 2 | tenant-a, tenant-b |
| Indices Elasticsearch | 3 | docs, suggestions, logs |
| Usuarios | 2 | user-a, user-b |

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
  "total_docs": 300
}
```

### MT-BE-TENANT-B

```json
{
  "id": "550e8400-e29b-41d4-a716-446655440001",
  "nome": "Cartorio B",
  "total_docs": 200
}
```

---

## Documentos

### MT-BE-DOCS-BASIC (Tenant A)

```sql
INSERT INTO documentos (id, tenant_id, numero, tipo, nome, data_registro, livro, pagina, conteudo_ocr)
VALUES
('doc-001', 'tenant-a', '12345', 'NASCIMENTO', 'Joao da Silva Santos', '2024-01-15', 'A-001', 125, 'Certifico que nasceu Joao da Silva Santos...'),
('doc-002', 'tenant-a', '12346', 'NASCIMENTO', 'Maria Santos Oliveira', '2024-01-16', 'A-001', 127, 'Certifico que nasceu Maria Santos Oliveira...'),
('doc-003', 'tenant-a', '12347', 'CASAMENTO', 'Pedro Silva e Ana Costa', '2024-01-17', 'B-001', 45, 'Casaram-se Pedro Silva e Ana Costa...'),
('doc-004', 'tenant-a', '12348', 'NASCIMENTO', 'Jose Carlos Pereira', '2024-01-18', 'A-001', 129, 'Certifico que nasceu Jose Carlos Pereira...'),
('doc-005', 'tenant-a', '12349', 'NASCIMENTO', 'Joana Maria Silva', '2024-01-19', 'A-001', 131, 'Certifico que nasceu Joana Maria Silva...');
```

### MT-BE-DOCS-TENANT-B

```sql
INSERT INTO documentos (id, tenant_id, numero, tipo, nome, data_registro)
VALUES
('doc-101', 'tenant-b', '20001', 'NASCIMENTO', 'Ricardo Santos', '2024-01-10', 'A-001', 50),
('doc-102', 'tenant-b', '20002', 'NASCIMENTO', 'Juliana Costa', '2024-01-11', 'A-001', 52),
('doc-103', 'tenant-b', '20003', 'CASAMENTO', 'Lucas e Paula', '2024-01-12', 'B-001', 10);
```

---

## Indice Elasticsearch

### MT-BE-INDEX-DOCS

```json
{
  "index": "ged_documentos",
  "settings": {
    "number_of_shards": 1,
    "number_of_replicas": 0,
    "analysis": {
      "analyzer": {
        "brazilian": {
          "type": "custom",
          "tokenizer": "standard",
          "filter": ["lowercase", "brazilian_stem"]
        }
      }
    }
  },
  "mappings": {
    "properties": {
      "tenant_id": {"type": "keyword"},
      "numero": {"type": "keyword"},
      "tipo": {"type": "keyword"},
      "nome": {
        "type": "text",
        "analyzer": "brazilian",
        "fields": {
          "keyword": {"type": "keyword"},
          "suggest": {
            "type": "completion",
            "analyzer": "simple"
          }
        },
        "boost": 5.0
      },
      "conteudo_ocr": {
        "type": "text",
        "analyzer": "brazilian",
        "boost": 3.0
      },
      "numero_registro": {
        "type": "keyword",
        "boost": 4.0
      },
      "data_registro": {"type": "date"},
      "livro": {"type": "keyword"},
      "pagina": {"type": "integer"}
    }
  }
}
```

### Script de Indexacao

```typescript
// seed-elasticsearch.ts
import { Client } from '@elastic/elasticsearch';

const client = new Client({ node: 'http://localhost:9200' });

export async function seedElasticsearch() {
  // Deletar indice se existir
  await client.indices.delete({
    index: 'ged_documentos',
    ignore_unavailable: true
  });

  // Criar indice
  await client.indices.create({
    index: 'ged_documentos',
    body: MT_BE_INDEX_DOCS
  });

  // Indexar documentos Tenant A
  for (const doc of MT_BE_DOCS_BASIC) {
    await client.index({
      index: 'ged_documentos',
      id: doc.id,
      body: {
        tenant_id: doc.tenant_id,
        numero: doc.numero,
        tipo: doc.tipo,
        nome: doc.nome,
        data_registro: doc.data_registro,
        livro: doc.livro,
        pagina: doc.pagina,
        conteudo_ocr: doc.conteudo_ocr
      }
    });
  }

  // Refresh para garantir disponibilidade
  await client.indices.refresh({ index: 'ged_documentos' });

  console.log('Elasticsearch indexado com sucesso');
}
```

---

## Sugestoes de Autocomplete

### MT-BE-SUGGEST

```json
{
  "suggestions": [
    {"text": "Joao da Silva Santos", "weight": 5},
    {"text": "Joao Carlos Pereira", "weight": 3},
    {"text": "Joana Maria Silva", "weight": 2},
    {"text": "Jose Carlos Pereira", "weight": 4},
    {"text": "Maria Santos Oliveira", "weight": 3},
    {"text": "Pedro Silva", "weight": 2},
    {"text": "Ana Costa", "weight": 2}
  ]
}
```

---

## Usuarios

### MT-BE-USER-A

```json
{
  "id": "user-a-uuid",
  "tenant_id": "tenant-a",
  "email": "admin@cartorio-a.com.br",
  "roles": ["USER", "ADMIN"]
}
```

### MT-BE-USER-B

```json
{
  "id": "user-b-uuid",
  "tenant_id": "tenant-b",
  "email": "operador@cartorio-b.com.br",
  "roles": ["USER"]
}
```

---

## Setup de Testes

### jest.setup.ts

```typescript
import { seedDatabase } from './seed-database';
import { seedElasticsearch } from './seed-elasticsearch';

beforeAll(async () => {
  // Seed PostgreSQL
  await seedDatabase();

  // Seed Elasticsearch
  await seedElasticsearch();

  console.log('Massa de dados carregada');
});

afterAll(async () => {
  // Cleanup
  await cleanDatabase();
  await cleanElasticsearch();
});
```

---

## Queries de Validacao

### Verificar Isolamento

```sql
-- Contar docs por tenant
SELECT tenant_id, COUNT(*)
FROM documentos
GROUP BY tenant_id;

-- Resultado esperado:
-- tenant-a: 300
-- tenant-b: 200
```

### Verificar Indexacao

```typescript
const { body } = await esClient.count({
  index: 'ged_documentos',
  body: {
    query: {
      term: { tenant_id: 'tenant-a' }
    }
  }
});

expect(body.count).toBe(300);
```

---

## Dados de Performance

### MT-BE-PERF-DATASET

- **Total Docs:** 10.000
- **Tenant A:** 6.000
- **Tenant B:** 4.000
- **Tamanho Indice:** ~100 MB
- **Uso:** Testes de performance (TC-BE-19, TC-BE-20)

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-BE-DOCS-BASIC | TC-BE-01 a TC-BE-06 | Busca basica |
| MT-BE-SUGGEST | TC-BE-12 a TC-BE-15 | Autocomplete |
| MT-BE-TENANT-A/B | TC-BE-16 a TC-BE-18 | Isolamento |
| MT-BE-PERF-DATASET | TC-BE-19 a TC-BE-20 | Performance |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
