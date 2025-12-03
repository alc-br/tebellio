# Casos de Teste Backend - RF031

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF031 - Filtros Avancados
**CN Relacionado:** CN-RF031-Backend
**MT Relacionado:** MT-RF031-Backend
**Tipo:** Backend (API + Elasticsearch)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Happy Path | 6 | TC-BE-01 a TC-BE-06 |
| Filtros Combinados | 5 | TC-BE-07 a TC-BE-11 |
| Filtros de Data | 4 | TC-BE-12 a TC-BE-15 |
| Agregacoes | 3 | TC-BE-16 a TC-BE-18 |
| Isolamento | 2 | TC-BE-19 a TC-BE-20 |
| **TOTAL** | **20** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 20 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Framework e Configuracao

**Framework:** Jest + Supertest
**Banco:** PostgreSQL + Elasticsearch
**Coverage:** > 90%

---

## Happy Path

### TC-BE-01 - Filtro por tipo funciona

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-01 |
| **Cenario** | CN-BE-01 |
| **Massa** | MT-BE-DOCS-TIPOS |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |

#### Codigo de Teste

```typescript
describe('RF031 - Filtros Avancados', () => {
  beforeAll(async () => {
    await seedDatabase();
    await indexElasticsearch();
  });

  it('TC-BE-01: Filtro por tipo retorna apenas o tipo especificado', async () => {
    // Arrange
    const token = generateToken({ tenant_id: 'tenant-a', roles: ['USER'] });

    // Act
    const response = await request(app)
      .get('/api/search')
      .query({ tipo: 'NASCIMENTO' })
      .set('Authorization', `Bearer ${token}`)
      .expect(200);

    // Assert
    expect(response.body).toMatchObject({
      total: expect.any(Number),
      items: expect.any(Array),
      filters_applied: {
        tipo: ['NASCIMENTO']
      }
    });

    // Verificar que todos itens sao do tipo NASCIMENTO
    response.body.items.forEach(item => {
      expect(item.tipo).toBe('NASCIMENTO');
    });

    expect(response.body.total).toBeGreaterThan(0);
  });
});
```

#### Criterios de Aprovacao
- [ ] HTTP 200 OK
- [ ] Apenas tipo NASCIMENTO retornado
- [ ] filters_applied correto
- [ ] Isolamento por tenant

---

### TC-BE-02 - Filtro por intervalo de datas

```typescript
it('TC-BE-02: Filtro por intervalo de datas funciona', async () => {
  const response = await request(app)
    .get('/api/search')
    .query({
      data_inicio: '2024-01-01',
      data_fim: '2024-12-31'
    })
    .set('Authorization', `Bearer ${token}`)
    .expect(200);

  // Verificar que todas datas estao no intervalo
  response.body.items.forEach(item => {
    const data = new Date(item.data_registro);
    expect(data >= new Date('2024-01-01')).toBe(true);
    expect(data <= new Date('2024-12-31')).toBe(true);
  });
});
```

---

### TC-BE-03 - Filtro por livro

```typescript
it('TC-BE-03: Filtro por livro retorna apenas o livro especificado', async () => {
  const response = await request(app)
    .get('/api/search')
    .query({ livro: 'A-001' })
    .set('Authorization', `Bearer ${token}`)
    .expect(200);

  response.body.items.forEach(item => {
    expect(item.livro).toBe('A-001');
  });
});
```

---

### TC-BE-05 - Filtro multiplo (tipo + data)

```typescript
it('TC-BE-05: Filtros multiplos funcionam combinados', async () => {
  const response = await request(app)
    .get('/api/search')
    .query({
      tipo: 'NASCIMENTO',
      data_inicio: '2024-01-01',
      data_fim: '2024-12-31'
    })
    .set('Authorization', `Bearer ${token}`)
    .expect(200);

  response.body.items.forEach(item => {
    expect(item.tipo).toBe('NASCIMENTO');
    const data = new Date(item.data_registro);
    expect(data.getFullYear()).toBe(2024);
  });
});
```

---

## Filtros Combinados

### TC-BE-07 - Multiplos tipos com OR

```typescript
it('TC-BE-07: Filtro com multiplos tipos (OR)', async () => {
  const response = await request(app)
    .get('/api/search')
    .query({ tipo: 'NASCIMENTO,CASAMENTO' })
    .set('Authorization', `Bearer ${token}`)
    .expect(200);

  const tipos = response.body.items.map(i => i.tipo);
  const uniqueTipos = [...new Set(tipos)];

  expect(uniqueTipos.every(t => ['NASCIMENTO', 'CASAMENTO'].includes(t))).toBe(true);
});
```

---

### TC-BE-11 - Filtros + busca textual

```typescript
it('TC-BE-11: Filtros combinados com busca textual', async () => {
  const response = await request(app)
    .get('/api/search')
    .query({
      q: 'joao',
      tipo: 'NASCIMENTO',
      data_inicio: '2024-01-01',
      data_fim: '2024-12-31'
    })
    .set('Authorization', `Bearer ${token}`)
    .expect(200);

  response.body.items.forEach(item => {
    expect(item.tipo).toBe('NASCIMENTO');
    expect(JSON.stringify(item).toLowerCase()).toContain('joao');
  });
});
```

---

## Filtros de Data

### TC-BE-13 - Periodo ultimo mes

```typescript
it('TC-BE-13: Filtro de periodo ultimo mes', async () => {
  const response = await request(app)
    .get('/api/search')
    .query({ periodo: 'ultimo_mes' })
    .set('Authorization', `Bearer ${token}`)
    .expect(200);

  const hoje = new Date();
  const umMesAtras = new Date();
  umMesAtras.setMonth(hoje.getMonth() - 1);

  response.body.items.forEach(item => {
    const data = new Date(item.data_registro);
    expect(data >= umMesAtras).toBe(true);
    expect(data <= hoje).toBe(true);
  });
});
```

---

## Agregacoes

### TC-BE-16 - Agregacao por tipo

```typescript
it('TC-BE-16: Agregacao por tipo retorna contagens', async () => {
  const response = await request(app)
    .get('/api/search/aggregations')
    .query({ field: 'tipo' })
    .set('Authorization', `Bearer ${token}`)
    .expect(200);

  expect(response.body).toHaveProperty('aggregations');
  expect(response.body.aggregations).toHaveProperty('tipo');

  const tipos = response.body.aggregations.tipo;
  expect(tipos).toMatchObject({
    NASCIMENTO: expect.any(Number),
    CASAMENTO: expect.any(Number),
    OBITO: expect.any(Number)
  });
});
```

---

### TC-BE-18 - Facetas multiplas

```typescript
it('TC-BE-18: Facetas multiplas retornam todas agregacoes', async () => {
  const response = await request(app)
    .get('/api/search/facets')
    .set('Authorization', `Bearer ${token}`)
    .expect(200);

  expect(response.body).toHaveProperty('facets');
  expect(response.body.facets).toHaveProperty('tipo');
  expect(response.body.facets).toHaveProperty('ano');
  expect(response.body.facets).toHaveProperty('livro');
  expect(response.body.facets).toHaveProperty('competencia');
});
```

---

## Isolamento Multi-tenant

### TC-BE-19 - Filtros isolados por tenant

```typescript
it('TC-BE-19: Filtros respeitam isolamento tenant', async () => {
  // Arrange
  const tokenA = generateToken({ tenant_id: 'tenant-a' });
  const tokenB = generateToken({ tenant_id: 'tenant-b' });

  // Act
  const responseA = await request(app)
    .get('/api/search')
    .query({ tipo: 'NASCIMENTO' })
    .set('Authorization', `Bearer ${tokenA}`)
    .expect(200);

  const responseB = await request(app)
    .get('/api/search')
    .query({ tipo: 'NASCIMENTO' })
    .set('Authorization', `Bearer ${tokenB}`)
    .expect(200);

  // Assert
  responseA.body.items.forEach(item => {
    expect(item.tenant_id).toBe('tenant-a');
  });

  responseB.body.items.forEach(item => {
    expect(item.tenant_id).toBe('tenant-b');
  });

  // Verificar que nao ha overlap
  const idsA = responseA.body.items.map(i => i.id);
  const idsB = responseB.body.items.map(i => i.id);
  const intersection = idsA.filter(id => idsB.includes(id));
  expect(intersection).toHaveLength(0);
});
```

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | UC | Prioridade |
|---------------|---------|-------|-----|-----------|
| TC-BE-01 | CN-BE-01 | MT-BE-DOCS-TIPOS | UC01 | Critica |
| TC-BE-02 | CN-BE-02 | MT-BE-DOCS-DATAS | UC01 | Critica |
| TC-BE-07 | CN-BE-07 | MT-BE-DOCS-TIPOS | UC02 | Alta |
| TC-BE-16 | CN-BE-16 | MT-BE-DOCS-FULL | UC04 | Alta |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
