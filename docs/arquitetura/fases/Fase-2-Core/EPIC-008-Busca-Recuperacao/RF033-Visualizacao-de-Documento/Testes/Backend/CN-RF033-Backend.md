# Cenarios de Teste Backend - RF033

**Versao:** 1.0 | **Data:** 2025-12-01 | **RF:** RF033 - Visualizacao de Documento

---

## Resumo: 22 cenarios | Backend API

---

## Happy Path

### CN-BE-01 - Visualizar documento por ID
- GET /api/documentos/{id}
- Retorna metadados completos

### CN-BE-02 - Download de PDF
- GET /api/documentos/{id}/download
- Retorna arquivo PDF

### CN-BE-03 - Thumbnail do documento
- GET /api/documentos/{id}/thumbnail
- Retorna imagem miniatura

### CN-BE-04 - Metadados estruturados
- Retorna JSON com todos campos

### CN-BE-05 - OCR do documento
- GET /api/documentos/{id}/ocr
- Retorna texto extraido

---

## Controle de Acesso

### CN-BE-06 - Permissao de visualizacao
- Usuario com permissao VIEW pode visualizar
- Usuario sem permissao recebe 403

### CN-BE-07 - Isolamento multi-tenant
- Usuario so ve documentos do seu tenant
- Cross-tenant retorna 404

### CN-BE-08 - Log de acesso
- Cada visualizacao e registrada

---

## Formatos

### CN-BE-09 - PDF original
- Retorna PDF original

### CN-BE-10 - PDF pesquisavel
- PDF com camada OCR

### CN-BE-11 - Imagem TIFF
- GET /api/documentos/{id}/image?format=tiff

---

## Performance

### CN-BE-12 - Metadados < 50ms
- Resposta rapida

### CN-BE-13 - Download com streaming
- Documentos grandes via streaming

---

## Validacoes

### CN-BE-14 - Documento nao existe
- GET /api/documentos/invalid-id
- Retorna 404

### CN-BE-15 - ID malformado
- Retorna 400

---

## Historico

| Versao | Data | Autor |
|--------|------|-------|
| 1.0 | 2025-12-01 | Agente Architect |
