# Cenarios de Teste Backend - RF034

**Versao:** 1.0 | **Data:** 2025-12-01 | **RF:** RF034 - Exportacao de Resultados

---

## Resumo: 24 cenarios | Backend API

---

## Exportacao Excel

### CN-BE-01 - Exportar para Excel
- POST /api/export/excel
- Body: { query, filters, columns }
- Retorna arquivo .xlsx

### CN-BE-02 - Selecao de colunas
- Usuario escolhe colunas especificas
- Excel contem apenas colunas selecionadas

### CN-BE-03 - Formatacao de dados
- Datas formatadas: dd/mm/yyyy
- Numeros formatados
- Headers em negrito

---

## Exportacao CSV

### CN-BE-04 - Exportar para CSV
- POST /api/export/csv
- Retorna arquivo .csv

### CN-BE-05 - Encoding UTF-8
- CSV com BOM UTF-8
- Caracteres especiais preservados

---

## Exportacao PDF

### CN-BE-06 - Relatorio PDF
- POST /api/export/pdf
- Retorna PDF formatado

### CN-BE-07 - Cabecalho e rodape
- Logo do cartorio
- Data de geracao
- Numeracao de paginas

---

## Download em Lote

### CN-BE-08 - Download multiplos PDFs
- POST /api/export/batch-download
- Retorna arquivo ZIP

### CN-BE-09 - Estrutura do ZIP
- PDFs organizados
- Arquivo indice.xlsx
- Metadados.json

---

## Limites

### CN-BE-10 - Limite de registros (10.000)
- Exportacao > 10k retorna erro
- Sugere filtrar ou agendar

### CN-BE-11 - Limite de tamanho (50 MB)
- ZIP > 50 MB processa em background

---

## Performance

### CN-BE-12 - Exportacao rapida < 5s
- Ate 1000 registros em < 5s

### CN-BE-13 - Background job para grandes
- > 1000 registros = job background
- Usuario notificado ao completar

---

## Agendamento

### CN-BE-14 - Criar agendamento
- POST /api/export/schedule
- Cria job recorrente

### CN-BE-15 - Executar agendamento
- Job executa na frequencia
- Envia email com anexo

---

## Validacoes

### CN-BE-16 - Validar colunas
- Colunas invalidas retornam erro

### CN-BE-17 - Validar formato
- Formato invalido retorna 400

---

## Isolamento

### CN-BE-18 - Exportacao isolada por tenant
- Apenas dados do tenant

---

## Historico

| Versao | Data | Autor |
|--------|------|-------|
| 1.0 | 2025-12-01 | Agente Architect |
