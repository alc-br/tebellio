# Cenarios de Teste Frontend - RF034

**Versao:** 1.0 | **Data:** 2025-12-01 | **RF:** RF034

---

## Resumo: 18 cenarios | Frontend UI

---

## Modal de Exportacao

### CN-FE-01 - Abrir modal de exportacao
- Botao "Exportar" na lista de resultados
- Modal com opcoes

### CN-FE-02 - Selecionar formato
- Radio buttons: Excel, CSV, PDF
- Opcoes especificas por formato

### CN-FE-03 - Selecionar colunas
- Checkboxes para cada coluna
- "Selecionar todas" / "Limpar"

### CN-FE-04 - Selecionar registros
- Todos os resultados
- Apenas selecionados
- Pagina atual

---

## Exportacao Excel

### CN-FE-05 - Configurar Excel
- Selecionar colunas
- Preview de colunas

### CN-FE-06 - Download Excel
- Botao "Exportar"
- Download inicia

---

## Exportacao PDF

### CN-FE-07 - Selecionar template PDF
- Dropdown com templates
- Preview do template

### CN-FE-08 - Configurar cabecalho
- Checkbox: Logo
- Checkbox: Data
- Checkbox: Criterios de busca

---

## Download em Lote

### CN-FE-09 - Selecionar multiplos documentos
- Checkboxes nos cards
- Contador de selecionados

### CN-FE-10 - Configurar ZIP
- Organizacao: pasta unica, por tipo, por livro
- Nomenclatura dos arquivos

---

## Agendamento

### CN-FE-11 - Abrir formulario de agendamento
- Botao "Agendar Exportacao"
- Formulario modal

### CN-FE-12 - Configurar agendamento
- Nome do agendamento
- Frequencia: diario, semanal, mensal
- Horario
- Destino: email, pasta

---

## Progress

### CN-FE-13 - Exibir progress bar
- Para exportacoes grandes
- Percentual de conclusao

### CN-FE-14 - Notificacao ao completar
- Toast: "Exportacao concluida"
- Link para download

---

## Historico

| Versao | Data | Autor |
|--------|------|-------|
| 1.0 | 2025-12-01 | Agente Architect |
