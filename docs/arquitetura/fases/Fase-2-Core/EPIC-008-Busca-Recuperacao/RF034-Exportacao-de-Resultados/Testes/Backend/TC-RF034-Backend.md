# Casos de Teste Backend - RF034

**Versao:** 1.0 | **Data:** 2025-12-01 | **RF:** RF034

---

## Codigo de Testes

```typescript
describe('RF034 - Exportacao de Resultados', () => {
  it('TC-BE-01: Exportar para Excel funciona', async () => {
    const token = generateToken({ tenant_id: 'tenant-a' });

    const response = await request(app)
      .post('/api/export/excel')
      .set('Authorization', `Bearer ${token}`)
      .send({
        query: 'joao',
        filters: { tipo: 'NASCIMENTO' },
        columns: ['numero', 'tipo', 'nome', 'data_registro']
      })
      .expect(200);

    expect(response.headers['content-type']).toBe(
      'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    );
    expect(response.headers['content-disposition']).toContain('attachment');
    expect(response.headers['content-disposition']).toContain('.xlsx');
  });

  it('TC-BE-02: Colunas selecionadas respeitadas', async () => {
    const response = await request(app)
      .post('/api/export/excel')
      .set('Authorization', `Bearer ${token}`)
      .send({
        columns: ['numero', 'nome']
      })
      .expect(200);

    // Verificar arquivo Excel (usando biblioteca como xlsx)
    const workbook = XLSX.read(response.body);
    const worksheet = workbook.Sheets[workbook.SheetNames[0]];
    const headers = XLSX.utils.sheet_to_json(worksheet, { header: 1 })[0];

    expect(headers).toEqual(['numero', 'nome']);
  });

  it('TC-BE-04: Exportar para CSV funciona', async () => {
    const response = await request(app)
      .post('/api/export/csv')
      .set('Authorization', `Bearer ${token}`)
      .send({
        query: 'joao'
      })
      .expect(200);

    expect(response.headers['content-type']).toBe('text/csv; charset=utf-8');
    expect(response.text).toContain('numero,tipo,nome');
  });

  it('TC-BE-06: Relatorio PDF gerado', async () => {
    const response = await request(app)
      .post('/api/export/pdf')
      .set('Authorization', `Bearer ${token}`)
      .send({
        query: 'joao',
        template: 'lista-simples'
      })
      .expect(200);

    expect(response.headers['content-type']).toBe('application/pdf');
  });

  it('TC-BE-08: Download em lote retorna ZIP', async () => {
    const response = await request(app)
      .post('/api/export/batch-download')
      .set('Authorization', `Bearer ${token}`)
      .send({
        document_ids: ['doc-001', 'doc-002', 'doc-003']
      })
      .expect(200);

    expect(response.headers['content-type']).toBe('application/zip');
  });

  it('TC-BE-10: Limite de 10k registros validado', async () => {
    const response = await request(app)
      .post('/api/export/excel')
      .set('Authorization', `Bearer ${token}`)
      .send({
        query: '*', // Retorna mais de 10k
        limit: 15000
      })
      .expect(400);

    expect(response.body.error).toContain('maximo 10.000 registros');
  });

  it('TC-BE-13: Grande exportacao vai para background', async () => {
    const response = await request(app)
      .post('/api/export/excel')
      .set('Authorization', `Bearer ${token}`)
      .send({
        query: '*',
        async: true
      })
      .expect(202);

    expect(response.body).toMatchObject({
      job_id: expect.any(String),
      status: 'processing',
      message: 'Exportacao em andamento'
    });
  });

  it('TC-BE-14: Criar agendamento funciona', async () => {
    const response = await request(app)
      .post('/api/export/schedule')
      .set('Authorization', `Bearer ${token}`)
      .send({
        name: 'Relatorio Semanal',
        frequency: 'weekly',
        query: 'tipo:NASCIMENTO',
        format: 'excel',
        destination: {
          type: 'email',
          email: 'relatorios@cartorio.com.br'
        }
      })
      .expect(201);

    expect(response.body).toHaveProperty('id');
    expect(response.body.status).toBe('active');
  });

  it('TC-BE-18: Exportacao isolada por tenant', async () => {
    const tokenA = generateToken({ tenant_id: 'tenant-a' });
    const tokenB = generateToken({ tenant_id: 'tenant-b' });

    const responseA = await request(app)
      .post('/api/export/excel')
      .set('Authorization', `Bearer ${tokenA}`)
      .send({ query: '*' })
      .expect(200);

    const responseB = await request(app)
      .post('/api/export/excel')
      .set('Authorization', `Bearer ${tokenB}`)
      .send({ query: '*' })
      .expect(200);

    // Verificar que arquivos tem tamanhos diferentes (dados diferentes)
    expect(responseA.body.length).not.toBe(responseB.body.length);
  });
});
```

---

## Historico

| Versao | Data | Autor |
|--------|------|-------|
| 1.0 | 2025-12-01 | Agente Architect |
