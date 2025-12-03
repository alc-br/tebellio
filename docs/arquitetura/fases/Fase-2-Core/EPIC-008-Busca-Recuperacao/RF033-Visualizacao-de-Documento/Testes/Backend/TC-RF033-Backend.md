# Casos de Teste Backend - RF033

**Versao:** 1.0 | **Data:** 2025-12-01 | **RF:** RF033

---

## Codigo de Testes

```typescript
describe('RF033 - Visualizacao de Documento', () => {
  it('TC-BE-01: Visualizar documento retorna metadados', async () => {
    const token = generateToken({ tenant_id: 'tenant-a' });

    const response = await request(app)
      .get('/api/documentos/doc-001')
      .set('Authorization', `Bearer ${token}`)
      .expect(200);

    expect(response.body).toMatchObject({
      id: 'doc-001',
      numero: '12345',
      tipo: 'NASCIMENTO',
      nome: expect.any(String),
      data_registro: expect.any(String),
      livro: expect.any(String),
      pagina: expect.any(Number)
    });
  });

  it('TC-BE-02: Download de PDF funciona', async () => {
    const response = await request(app)
      .get('/api/documentos/doc-001/download')
      .set('Authorization', `Bearer ${token}`)
      .expect(200);

    expect(response.headers['content-type']).toBe('application/pdf');
    expect(response.headers['content-disposition']).toContain('attachment');
  });

  it('TC-BE-03: Thumbnail retorna imagem', async () => {
    const response = await request(app)
      .get('/api/documentos/doc-001/thumbnail')
      .set('Authorization', `Bearer ${token}`)
      .expect(200);

    expect(response.headers['content-type']).toMatch(/image\/(jpeg|png)/);
  });

  it('TC-BE-06: Permissao de visualizacao validada', async () => {
    const tokenSemPermissao = generateToken({
      tenant_id: 'tenant-a',
      roles: []
    });

    await request(app)
      .get('/api/documentos/doc-001')
      .set('Authorization', `Bearer ${tokenSemPermissao}`)
      .expect(403);
  });

  it('TC-BE-07: Isolamento tenant funciona', async () => {
    const tokenTenantB = generateToken({ tenant_id: 'tenant-b' });

    await request(app)
      .get('/api/documentos/doc-001')
      .set('Authorization', `Bearer ${tokenTenantB}`)
      .expect(404);
  });

  it('TC-BE-08: Log de acesso registrado', async () => {
    await request(app)
      .get('/api/documentos/doc-001')
      .set('Authorization', `Bearer ${token}`)
      .expect(200);

    const logs = await db.query(
      'SELECT * FROM access_logs WHERE document_id = $1',
      ['doc-001']
    );

    expect(logs.rows).toHaveLength(1);
    expect(logs.rows[0].action).toBe('VIEW');
  });

  it('TC-BE-14: Documento nao existe retorna 404', async () => {
    await request(app)
      .get('/api/documentos/invalid-id')
      .set('Authorization', `Bearer ${token}`)
      .expect(404);
  });
});
```

---

## Historico

| Versao | Data | Autor |
|--------|------|-------|
| 1.0 | 2025-12-01 | Agente Architect |
