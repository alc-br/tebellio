# Casos de Teste Backend - RF030

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF030 - Busca Unificada (Google-like)
**CN Relacionado:** CN-RF030-Backend
**MT Relacionado:** MT-RF030-Backend
**Tipo:** Backend (API + Elasticsearch)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Happy Path | 6 | TC-BE-01 a TC-BE-06 |
| Busca Avancada | 5 | TC-BE-07 a TC-BE-11 |
| Autocomplete | 4 | TC-BE-12 a TC-BE-15 |
| Isolamento | 3 | TC-BE-16 a TC-BE-18 |
| Performance | 2 | TC-BE-19 a TC-BE-20 |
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

### TC-BE-01 - Busca simples retorna resultados

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-01 |
| **Cenario** | CN-BE-01 |
| **Massa** | MT-BE-DOCS-BASIC |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |

#### Codigo de Teste

```typescript
describe('RF030 - Busca Unificada', () => {
  beforeAll(async () => {
    await seedDatabase();
    await indexElasticsearch();
  });

  it('TC-BE-01: Busca simples retorna resultados', async () => {
    // Arrange
    const token = generateToken({ tenant_id: 'tenant-a', roles: ['USER'] });

    // Act
    const response = await request(app)
      .get('/api/search')
      .query({ q: 'joao' })
      .set('Authorization', `Bearer ${token}`)
      .expect(200);

    // Assert
    expect(response.body).toMatchObject({
      query: 'joao',
      total: expect.any(Number),
      took_ms: expect.any(Number),
      items: expect.arrayContaining([
        expect.objectContaining({
          id: expect.any(String),
          nome: expect.stringContaining('Joao'),
          score: expect.any(Number)
        })
      ])
    });

    expect(response.body.took_ms).toBeLessThan(100);
    expect(response.body.total).toBeGreaterThan(0);
  });
});
```

#### Criterios de Aprovacao
- [ ] HTTP 200 OK
- [ ] Resultados retornados
- [ ] Apenas docs do tenant
- [ ] Tempo < 100ms

---

### TC-BE-02 - Busca com multiplos termos (AND)

```typescript
it('TC-BE-02: Busca com multiplos termos', async () => {
  const response = await request(app)
    .get('/api/search')
    .query({ q: 'joao silva' })
    .set('Authorization', `Bearer ${token}`)
    .expect(200);

  expect(response.body.items).toEqual(
    expect.arrayContaining([
      expect.objectContaining({
        nome: expect.stringMatching(/joao.*silva/i)
      })
    ])
  );
});
```

---

### TC-BE-03 - Busca por frase exata

```typescript
it('TC-BE-03: Busca por frase exata', async () => {
  const response = await request(app)
    .get('/api/search')
    .query({ q: '"joao da silva"' })
    .set('Authorization', `Bearer ${token}`)
    .expect(200);

  // Verificar que todos resultados tem a frase na ordem
  response.body.items.forEach(item => {
    expect(item.nome.toLowerCase()).toContain('joao da silva');
  });
});
```

---

### TC-BE-04 - Paginacao funciona

```typescript
it('TC-BE-04: Paginacao funciona', async () => {
  const page1 = await request(app)
    .get('/api/search')
    .query({ q: 'joao', page: 1, size: 10 })
    .set('Authorization', `Bearer ${token}`)
    .expect(200);

  const page2 = await request(app)
    .get('/api/search')
    .query({ q: 'joao', page: 2, size: 10 })
    .set('Authorization', `Bearer ${token}`)
    .expect(200);

  expect(page1.body.items).toHaveLength(10);
  expect(page2.body.items).toHaveLength(10);
  expect(page1.body.items[0].id).not.toBe(page2.body.items[0].id);
});
```

---

## Busca Avancada

### TC-BE-07 - Operador AND funciona

```typescript
it('TC-BE-07: Operador AND funciona', async () => {
  const response = await request(app)
    .get('/api/search')
    .query({ q: 'joao AND silva' })
    .set('Authorization', `Bearer ${token}`)
    .expect(200);

  response.body.items.forEach(item => {
    const text = JSON.stringify(item).toLowerCase();
    expect(text).toContain('joao');
    expect(text).toContain('silva');
  });
});
```

---

### TC-BE-08 - Operador OR funciona

```typescript
it('TC-BE-08: Operador OR funciona', async () => {
  const response = await request(app)
    .get('/api/search')
    .query({ q: 'joao OR jose' })
    .set('Authorization', `Bearer ${token}`)
    .expect(200);

  const hasJoao = response.body.items.some(i =>
    JSON.stringify(i).toLowerCase().includes('joao')
  );
  const hasJose = response.body.items.some(i =>
    JSON.stringify(i).toLowerCase().includes('jose')
  );

  expect(hasJoao || hasJose).toBe(true);
});
```

---

### TC-BE-10 - Busca por campo especifico

```typescript
it('TC-BE-10: Busca por campo especifico', async () => {
  const response = await request(app)
    .get('/api/search')
    .query({ q: 'nome:joao' })
    .set('Authorization', `Bearer ${token}`)
    .expect(200);

  response.body.items.forEach(item => {
    expect(item.nome.toLowerCase()).toContain('joao');
  });
});
```

---

## Autocomplete

### TC-BE-12 - Autocomplete retorna sugestoes

```typescript
it('TC-BE-12: Autocomplete retorna sugestoes', async () => {
  const response = await request(app)
    .get('/api/search/suggest')
    .query({ q: 'joa', min_length: 3 })
    .set('Authorization', `Bearer ${token}`)
    .expect(200);

  expect(response.body).toHaveProperty('suggestions');
  expect(response.body.suggestions).toEqual(
    expect.arrayContaining([
      expect.objectContaining({
        text: expect.stringMatching(/^joa/i),
        score: expect.any(Number)
      })
    ])
  );
  expect(response.body.took_ms).toBeLessThan(50);
});
```

---

### TC-BE-13 - Autocomplete min 3 caracteres

```typescript
it('TC-BE-13: Autocomplete min 3 caracteres', async () => {
  const response = await request(app)
    .get('/api/search/suggest')
    .query({ q: 'jo' })
    .set('Authorization', `Bearer ${token}`)
    .expect(200);

  expect(response.body.suggestions).toEqual([]);
  expect(response.body.message).toContain('Minimo 3 caracteres');
});
```

---

## Isolamento Multi-tenant

### TC-BE-16 - Busca retorna apenas docs do tenant

```typescript
it('TC-BE-16: Busca isolada por tenant', async () => {
  // Arrange
  const tokenA = generateToken({ tenant_id: 'tenant-a' });
  const tokenB = generateToken({ tenant_id: 'tenant-b' });

  // Act
  const responseA = await request(app)
    .get('/api/search')
    .query({ q: '*' })
    .set('Authorization', `Bearer ${tokenA}`)
    .expect(200);

  const responseB = await request(app)
    .get('/api/search')
    .query({ q: '*' })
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

## Performance

### TC-BE-19 - Busca simples < 100ms

```typescript
it('TC-BE-19: Busca simples < 100ms', async () => {
  const start = Date.now();

  const response = await request(app)
    .get('/api/search')
    .query({ q: 'joao' })
    .set('Authorization', `Bearer ${token}`)
    .expect(200);

  const elapsed = Date.now() - start;

  expect(elapsed).toBeLessThan(100);
  expect(response.body.took_ms).toBeLessThan(100);
});
```

---

### TC-BE-20 - Busca complexa < 500ms

```typescript
it('TC-BE-20: Busca complexa < 500ms', async () => {
  const start = Date.now();

  const response = await request(app)
    .get('/api/search')
    .query({
      q: '(joao OR jose) AND tipo:NASCIMENTO AND data:[2024-01-01 TO 2024-12-31]'
    })
    .set('Authorization', `Bearer ${token}`)
    .expect(200);

  const elapsed = Date.now() - start;

  expect(elapsed).toBeLessThan(500);
});
```

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | UC | Prioridade |
|---------------|---------|-------|-----|-----------|
| TC-BE-01 | CN-BE-01 | MT-BE-DOCS-BASIC | UC01 | Critica |
| TC-BE-07 | CN-BE-07 | MT-BE-DOCS-BASIC | UC02 | Alta |
| TC-BE-12 | CN-BE-12 | MT-BE-SUGGEST | UC03 | Alta |
| TC-BE-16 | CN-BE-20 | MT-BE-MULTI-TENANT | UC01 | Critica |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
