# Massa de Teste Frontend - RF061

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF061 - Abertura de Livro
**TC Relacionado:** TC-RF061-Frontend
**Tipo:** Frontend (Componentes/UI)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Mocks de API | 5 | MT-FE-MOCK-* |
| Dados de Formulario | 3 | MT-FE-FORM-* |
| Listas Mockadas | 3 | MT-FE-LIST-* |

---

## Principio de Massa Frontend

> **API sempre MOCKADA.** Usamos MSW (Mock Service Worker) para simular respostas da API.

---

## Mocks de API

### MT-FE-MOCK-SUCCESS - Criar livro com sucesso

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-SUCCESS |
| **Endpoint** | POST /api/livros |
| **Status** | 201 Created |

#### Response

```json
{
  "id": "550e8400-e29b-41d4-a716-446655440200",
  "numero": 26,
  "tipo": {
    "id": "550e8400-e29b-41d4-a716-446655440010",
    "nome": "Livro A - Nascimentos"
  },
  "serie": {
    "id": "550e8400-e29b-41d4-a716-446655440020",
    "nome": "SEDE"
  },
  "status": "ABERTO",
  "paginacao": "SIMPLES",
  "data_abertura": "2025-12-01T10:00:00Z"
}
```

#### Configuracao MSW

```typescript
rest.post('/api/livros', (req, res, ctx) => {
  return res(
    ctx.status(201),
    ctx.json({
      id: '550e8400-e29b-41d4-a716-446655440200',
      numero: 26,
      status: 'ABERTO'
    })
  );
})
```

---

### MT-FE-MOCK-409-DUPLICATE - Numero duplicado

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-409-DUPLICATE |
| **Endpoint** | POST /api/livros |
| **Status** | 409 Conflict |

#### Response

```json
{
  "error": "duplicate_number",
  "message": "Numero ja utilizado nesta serie",
  "existing_livro_id": "uuid-livro-025"
}
```

---

### MT-FE-MOCK-LIST-LIVROS - Listagem de livros

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-LIST-LIVROS |
| **Endpoint** | GET /api/livros |
| **Status** | 200 OK |

#### Response

```json
{
  "items": [
    {
      "id": "1",
      "numero": 25,
      "tipo": { "nome": "Livro A" },
      "serie": { "nome": "SEDE" },
      "status": "ABERTO",
      "folhas_utilizadas": 120,
      "limite_folhas": 500
    },
    {
      "id": "2",
      "numero": 24,
      "tipo": { "nome": "Livro A" },
      "status": "ENCERRADO"
    }
  ],
  "totalCount": 2
}
```

---

## Dados de Formulario

### MT-FE-FORM-VALID - Dados validos

```typescript
export const formDataValid = {
  tipo_id: '550e8400-e29b-41d4-a716-446655440010',
  serie_id: '550e8400-e29b-41d4-a716-446655440020',
  numero: 26,
  paginacao: 'SIMPLES',
  limite_folhas: 500
};
```

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
