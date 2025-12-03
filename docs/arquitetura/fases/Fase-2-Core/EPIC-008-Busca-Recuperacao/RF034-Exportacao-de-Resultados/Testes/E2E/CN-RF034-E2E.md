# Cenarios de Teste E2E - RF034

**Versao:** 1.0 | **Data:** 2025-12-01 | **RF:** RF034

---

## Resumo: 12 cenarios | Cypress

---

## Happy Path

### CN-E2E-01 - Exportar para Excel
1. Buscar documentos
2. Clicar "Exportar"
3. Selecionar "Excel"
4. Escolher colunas
5. Clicar "Exportar"
6. Verificar arquivo baixado

### CN-E2E-02 - Exportar para CSV
1. Abrir modal exportacao
2. Selecionar "CSV"
3. Exportar
4. Verificar arquivo .csv

### CN-E2E-03 - Exportar para PDF
1. Selecionar "PDF"
2. Escolher template
3. Exportar
4. Verificar PDF gerado

---

## Download em Lote

### CN-E2E-04 - Selecionar multiplos e baixar
1. Marcar 5 documentos
2. Clicar "Baixar Selecionados"
3. Configurar ZIP
4. Verificar arquivo .zip baixado

---

## Agendamento

### CN-E2E-05 - Criar agendamento
1. Clicar "Agendar Exportacao"
2. Preencher formulario
3. Salvar
4. Verificar em "Meus Agendamentos"

### CN-E2E-06 - Editar agendamento
1. Abrir agendamento existente
2. Modificar frequencia
3. Salvar
4. Verificar alteracao

---

## Progress

### CN-E2E-07 - Exportacao grande mostra progress
1. Exportar > 1000 registros
2. Verificar progress bar
3. Aguardar conclusao
4. Verificar notificacao

---

## Historico

| Versao | Data | Autor |
|--------|------|-------|
| 1.0 | 2025-12-01 | Agente Architect |
