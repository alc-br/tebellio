# Casos de Teste Backend - RF032

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF032 - Busca por Intervalo de Paginas
**CN Relacionado:** CN-RF032-Backend
**MT Relacionado:** MT-RF032-Backend
**Tipo:** Backend (API + Elasticsearch)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Happy Path | 5 | TC-BE-01 a TC-BE-05 |
| Intervalos Complexos | 4 | TC-BE-06 a TC-BE-09 |
| Validacoes | 4 | TC-BE-10 a TC-BE-13 |
| Combinacoes | 2 | TC-BE-14 a TC-BE-15 |
| **TOTAL** | **15** | - |

---

## Framework e Configuracao

**Framework:** Jest + Supertest
**Banco:** PostgreSQL + Elasticsearch
**Coverage:** > 90%

---

## Happy Path

### TC-BE-01 - Busca por pagina exata

```typescript
describe('RF032 - Busca por Intervalo de Paginas', () => {
  beforeAll(async () => {
    await seedDatabase();
    await indexElasticsearch();
  });

  it('TC-BE-01: Busca por pagina exata retorna documento', async () => {
    // Arrange
    const token = generateToken({ tenant_id: 'tenant-a', roles: ['USER'] });

    // Act
    const response = await request(app)
      .get('/api/search')
      .query({ livro: 'A-001', pagina: 125 })
      .set('Authorization', `Bearer ${token}`)
      .expect(200);

    // Assert
    expect(response.body).toMatchObject({
      total: 1,
      items: expect.arrayContaining([
        expect.objectContaining({
          livro: 'A-001',
          pagina: 125
        })
      ])
    });
  });
});
```

---

### TC-BE-02 - Intervalo de paginas funciona

```typescript
it('TC-BE-02: Intervalo de paginas retorna todos documentos', async () => {
  const response = await request(app)
    .get('/api/search')
    .query({
      livro: 'A-001',
      pagina_inicio: 100,
      pagina_fim: 150
    })
    .set('Authorization', `Bearer ${token}`)
    .expect(200);

  // Verificar que todas paginas estao no intervalo
  response.body.items.forEach(item => {
    expect(item.livro).toBe('A-001');
    expect(item.pagina).toBeGreaterThanOrEqual(100);
    expect(item.pagina).toBeLessThanOrEqual(150);
  });

  expect(response.body.total).toBeGreaterThan(0);
});
```

---

### TC-BE-03 - Busca todas paginas de um livro

```typescript
it('TC-BE-03: Busca todas paginas de um livro', async () => {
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

### TC-BE-04 - Ordenacao por pagina

```typescript
it('TC-BE-04: Ordenacao por pagina funciona', async () => {
  const response = await request(app)
    .get('/api/search')
    .query({
      livro: 'A-001',
      sort: 'pagina',
      order: 'asc'
    })
    .set('Authorization', `Bearer ${token}`)
    .expect(200);

  // Verificar ordenacao
  for (let i = 1; i < response.body.items.length; i++) {
    expect(response.body.items[i].pagina).toBeGreaterThanOrEqual(
      response.body.items[i - 1].pagina
    );
  }
});
```

---

## Intervalos Complexos

### TC-BE-06 - Intervalo grande funciona

```typescript
it('TC-BE-06: Intervalo grande (500 paginas) funciona', async () => {
  const response = await request(app)
    .get('/api/search')
    .query({
      livro: 'A-001',
      pagina_inicio: 1,
      pagina_fim: 500
    })
    .set('Authorization', `Bearer ${token}`)
    .expect(200);

  expect(response.body.total).toBeGreaterThan(0);
});
```

---

### TC-BE-07 - Erro quando inicio > fim

```typescript
it('TC-BE-07: Erro quando pagina_inicio > pagina_fim', async () => {
  const response = await request(app)
    .get('/api/search')
    .query({
      livro: 'A-001',
      pagina_inicio: 150,
      pagina_fim: 100
    })
    .set('Authorization', `Bearer ${token}`)
    .expect(400);

  expect(response.body.error).toContain('pagina_inicio deve ser menor');
});
```

---

### TC-BE-08 - Intervalo sem resultados retorna vazio

```typescript
it('TC-BE-08: Intervalo sem resultados retorna vazio', async () => {
  const response = await request(app)
    .get('/api/search')
    .query({
      livro: 'A-001',
      pagina_inicio: 9000,
      pagina_fim: 9999
    })
    .set('Authorization', `Bearer ${token}`)
    .expect(200);

  expect(response.body.total).toBe(0);
  expect(response.body.items).toEqual([]);
});
```

---

## Validacoes

### TC-BE-10 - Erro quando livro nao informado

```typescript
it('TC-BE-10: Erro quando livro nao e informado', async () => {
  const response = await request(app)
    .get('/api/search')
    .query({ pagina: 100 })
    .set('Authorization', `Bearer ${token}`)
    .expect(400);

  expect(response.body.error).toContain('livro e obrigatorio');
});
```

---

### TC-BE-11 - Erro quando pagina negativa

```typescript
it('TC-BE-11: Erro quando pagina e negativa', async () => {
  const response = await request(app)
    .get('/api/search')
    .query({ livro: 'A-001', pagina: -5 })
    .set('Authorization', `Bearer ${token}`)
    .expect(400);

  expect(response.body.error).toContain('pagina deve ser maior que 0');
});
```

---

### TC-BE-13 - Erro quando intervalo muito grande

```typescript
it('TC-BE-13: Erro quando intervalo > 1000 paginas', async () => {
  const response = await request(app)
    .get('/api/search')
    .query({
      livro: 'A-001',
      pagina_inicio: 1,
      pagina_fim: 1001
    })
    .set('Authorization', `Bearer ${token}`)
    .expect(400);

  expect(response.body.error).toContain('intervalo maximo: 1000');
});
```

---

## Combinacoes

### TC-BE-14 - Pagina + tipo de documento

```typescript
it('TC-BE-14: Combinacao pagina + tipo funciona', async () => {
  const response = await request(app)
    .get('/api/search')
    .query({
      livro: 'A-001',
      pagina_inicio: 100,
      pagina_fim: 150,
      tipo: 'NASCIMENTO'
    })
    .set('Authorization', `Bearer ${token}`)
    .expect(200);

  response.body.items.forEach(item => {
    expect(item.tipo).toBe('NASCIMENTO');
    expect(item.pagina).toBeGreaterThanOrEqual(100);
    expect(item.pagina).toBeLessThanOrEqual(150);
  });
});
```

---

### TC-BE-15 - Pagina + busca textual

```typescript
it('TC-BE-15: Combinacao pagina + busca textual', async () => {
  const response = await request(app)
    .get('/api/search')
    .query({
      q: 'joao',
      livro: 'A-001',
      pagina_inicio: 100,
      pagina_fim: 150
    })
    .set('Authorization', `Bearer ${token}`)
    .expect(200);

  response.body.items.forEach(item => {
    expect(JSON.stringify(item).toLowerCase()).toContain('joao');
    expect(item.pagina).toBeGreaterThanOrEqual(100);
  });
});
```

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | UC | Prioridade |
|---------------|---------|-----|-----------|
| TC-BE-01 | CN-BE-01 | UC01 | Critica |
| TC-BE-02 | CN-BE-02 | UC01 | Critica |
| TC-BE-07 | CN-BE-07 | UC01-FA01 | Alta |
| TC-BE-14 | CN-BE-14 | UC03 | Alta |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
