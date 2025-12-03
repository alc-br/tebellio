# Cenarios de Teste E2E - RF020

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF020 - OCR Automatico na Ingestao
**UC Relacionado:** UC-RF020
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Happy Path (Fluxo Feliz) | 6 | CN-E2E-01 a CN-E2E-06 |
| Fluxos Criticos | 5 | CN-E2E-07 a CN-E2E-11 |
| Integracao Real | 4 | CN-E2E-12 a CN-E2E-15 |
| **TOTAL** | **15** | - |

---

## Principio de Separacao E2E

> **E2E testa o FLUXO COMPLETO, de ponta a ponta.**
> Foco em "Happy Path" (caminho feliz) e fluxos criticos.
> Integracao real: Frontend + Backend + Banco de Dados + Motor OCR.
> Nao mocka nada - usa ambiente real (ou staging).

---

## Happy Path (Fluxo Feliz)

### CN-E2E-01 - Upload de imagem e OCR automatico completo

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-01 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 30s |

- **Pre-condicao:**
  - Ambiente de teste configurado
  - Tesseract instalado
  - Usuario logado
- **Fluxo:**
  1. Acessar pagina de documentos
  2. Clicar em "Novo Documento"
  3. Fazer upload de certidao_nascimento.png
  4. Aguardar upload completo
  5. Verificar status "Processando OCR"
  6. Aguardar conclusao (polling)
  7. Verificar texto extraido no preview
  8. Verificar confidence > 80%
  9. Verificar documento pesquisavel
- **Resultado Esperado:**
  - Documento salvo
  - OCR executado automaticamente
  - Texto extraido: "Certidao de Nascimento", "Joao Silva"
  - Confidence badge verde
  - Busca por "Joao Silva" retorna documento

---

### CN-E2E-02 - Editar texto OCR manualmente e salvar

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-02 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Documento com OCR concluido
- **Fluxo:**
  1. Abrir documento processado
  2. Clicar em "Editar Texto"
  3. Corrigir "Joao" para "Joao Pedro"
  4. Clicar em "Salvar"
  5. Verificar toast de sucesso
  6. Verificar preview atualizado
  7. Buscar por "Joao Pedro"
- **Resultado Esperado:**
  - Texto editado salvo
  - Preview reflete mudanca
  - Indice de busca atualizado
  - Busca encontra documento

---

### CN-E2E-03 - Processar PDF multipaginas em paralelo

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-03 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01 - FA02 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 60s |

- **Pre-condicao:**
  - PDF com 10 paginas disponivel
- **Fluxo:**
  1. Upload de escritura_10_paginas.pdf
  2. Verificar indicador "0 de 10 paginas"
  3. Aguardar processamento
  4. Verificar progresso em tempo real (2 de 10, 5 de 10...)
  5. Aguardar "10 de 10 paginas"
  6. Verificar texto de todas as paginas
- **Resultado Esperado:**
  - Todas as 10 paginas processadas
  - Texto extraido de cada pagina
  - Ordem preservada
  - Tempo < soma individual (paralelo)

---

### CN-E2E-04 - Reprocessar OCR com motor diferente

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-04 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC05 |
| **Prioridade** | Media |
| **Tempo Esperado** | < 45s |

- **Pre-condicao:**
  - Documento processado com Tesseract
  - AWS Textract configurado
- **Fluxo:**
  1. Abrir documento processado
  2. Clicar em "Reprocessar OCR"
  3. Selecionar motor "AWS Textract"
  4. Clicar em "Confirmar"
  5. Aguardar novo processamento
  6. Comparar resultados antes/depois
  7. Verificar confidence melhorou
- **Resultado Esperado:**
  - Novo job criado
  - Processado com AWS Textract
  - Texto novo armazenado
  - Historico mostra 2 processamentos
  - Confidence maior que processamento anterior

---

### CN-E2E-05 - Filtrar documentos por tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-05 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 10s |

- **Pre-condicao:**
  - Usuario do Tenant A logado
  - Documentos OCR em Tenant A (3) e Tenant B (5)
- **Fluxo:**
  1. Navegar para listagem de documentos
  2. Verificar quantidade de documentos
  3. Buscar por texto que existe no Tenant B
  4. Verificar resultados
- **Resultado Esperado:**
  - Apenas 3 documentos listados (Tenant A)
  - Nenhum documento do Tenant B aparece
  - Busca NAO retorna docs do Tenant B
  - Isolamento confirmado

---

### CN-E2E-06 - Monitorar dashboard de OCR

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-06 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |
| **Tempo Esperado** | < 10s |

- **Pre-condicao:**
  - Usuario admin logado
  - Jobs de OCR processados
- **Fluxo:**
  1. Navegar para "Dashboard OCR"
  2. Verificar metricas exibidas
  3. Verificar fila em tempo real
  4. Verificar grafico de performance
- **Resultado Esperado:**
  - queue_size exibido
  - Taxa de sucesso calculada
  - Tempo medio exibido
  - Grafico renderizado

---

## Fluxos Criticos

### CN-E2E-07 - Tratamento de falha de OCR

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-07 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:**
  - Arquivo corrompido disponivel
- **Fluxo:**
  1. Upload de arquivo_corrompido.png
  2. Verificar mensagem de erro
  3. Verificar que OCR NAO foi iniciado
  4. Verificar log de erro
- **Resultado Esperado:**
  - Mensagem "Arquivo corrompido"
  - Job NAO criado
  - Usuario orientado a enviar novo arquivo

---

### CN-E2E-08 - Cancelar job de OCR em andamento

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-08 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - PDF grande em processamento
- **Fluxo:**
  1. Upload de PDF grande (50 paginas)
  2. Aguardar inicio do processamento
  3. Clicar em "Cancelar OCR"
  4. Confirmar cancelamento
  5. Verificar status
- **Resultado Esperado:**
  - Job cancelado
  - Status: CANCELLED
  - Processamento interrompido
  - Recursos liberados

---

### CN-E2E-09 - Baixa confianca requer revisao manual

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-09 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:**
  - Imagem de baixa qualidade
- **Fluxo:**
  1. Upload de imagem_baixa_qualidade.jpg
  2. Aguardar OCR
  3. Verificar confidence < 50%
  4. Verificar alerta de revisao
  5. Clicar em "Revisar Agora"
  6. Editar texto
  7. Salvar
- **Resultado Esperado:**
  - Badge vermelho de confianca
  - Alerta "Revisao manual recomendada"
  - Editor abre corretamente
  - Texto salvo apos revisao

---

### CN-E2E-10 - Motor OCR indisponivel (fallback)

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-10 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC04 - EX02 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 30s |

- **Pre-condicao:**
  - AWS Textract configurado como padrao
  - AWS Textract offline (simulado)
- **Fluxo:**
  1. Upload de documento
  2. Sistema tenta AWS Textract
  3. Falha detectada
  4. Fallback para Tesseract
  5. Processamento concluido
- **Resultado Esperado:**
  - Primeira tentativa falha
  - Retry com motor alternativo
  - Processamento completa com Tesseract
  - Log de fallback registrado

---

### CN-E2E-11 - Timeout em pagina complexa

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-11 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC04 |
| **Prioridade** | Media |
| **Tempo Esperado** | < 60s |

- **Pre-condicao:**
  - Imagem muito complexa
  - Timeout configurado: 30s
- **Fluxo:**
  1. Upload de imagem_complexa.tif
  2. Processamento inicia
  3. Aguardar 30s
  4. Timeout ocorre
  5. Verificar retry agendado
  6. Aguardar retry com timeout maior
- **Resultado Esperado:**
  - Timeout apos 30s
  - Status: RETRY
  - Segundo processamento com timeout 60s
  - Conclusao bem-sucedida

---

## Integracao Real

### CN-E2E-12 - Fluxo completo: Upload -> OCR -> Busca

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-12 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 40s |

- **Pre-condicao:**
  - Sistema completo rodando
- **Fluxo:**
  1. Login como usuario@cartorio.com.br
  2. Upload de certidao.png
  3. Aguardar OCR automatico
  4. Verificar texto extraido
  5. Navegar para busca
  6. Buscar por "Joao Silva"
  7. Verificar documento encontrado
  8. Abrir documento
  9. Verificar texto destacado
- **Resultado Esperado:**
  - Fluxo completo funciona
  - Integracao entre todos componentes
  - Busca encontra documento
  - Highlight funciona

---

### CN-E2E-13 - Isolamento multi-tenant em OCR

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-13 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 30s |

- **Pre-condicao:**
  - 2 usuarios de tenants diferentes
  - Navegadores separados
- **Fluxo:**
  1. Usuario A: Login e upload doc1.png
  2. Usuario B: Login e upload doc2.png
  3. Aguardar ambos processarem
  4. Usuario A: Buscar texto de doc2
  5. Usuario B: Buscar texto de doc1
  6. Verificar resultados
- **Resultado Esperado:**
  - Usuario A NAO ve doc2
  - Usuario B NAO ve doc1
  - Cada um ve apenas seus documentos
  - Isolamento completo confirmado

---

### CN-E2E-14 - Configurar motor OCR e aplicar

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-14 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 30s |

- **Pre-condicao:**
  - Usuario admin
- **Fluxo:**
  1. Login como admin
  2. Navegar para "Configuracoes > OCR"
  3. Alterar motor padrao para AWS Textract
  4. Configurar idiomas: pt-BR, en
  5. Salvar configuracao
  6. Upload de novo documento
  7. Verificar que AWS Textract foi usado
- **Resultado Esperado:**
  - Configuracao salva
  - Novo documento usa AWS Textract
  - Idiomas aplicados
  - tenant_id na config

---

### CN-E2E-15 - Notificacao em tempo real (WebSocket)

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-15 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |
| **Tempo Esperado** | < 30s |

- **Pre-condicao:**
  - WebSocket configurado
  - Usuario logado
- **Fluxo:**
  1. Upload de documento
  2. Manter pagina aberta
  3. Aguardar processamento em background
  4. Verificar notificacao toast aparece
  5. Clicar na notificacao
  6. Verificar redirecionamento
- **Resultado Esperado:**
  - Notificacao em tempo real
  - Toast com link para documento
  - Redirecionamento correto
  - Sem necessidade de reload

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | Ferramenta |
|---------|-----|-----------|------------|------------|
| CN-E2E-01 | UC01 | Happy Path | Critica | Cypress |
| CN-E2E-02 | UC01 | Happy Path | Alta | Cypress |
| CN-E2E-03 | UC01 | Happy Path | Alta | Cypress |
| CN-E2E-04 | UC05 | Happy Path | Media | Cypress |
| CN-E2E-05 | UC01 | Happy Path | Critica | Cypress |
| CN-E2E-07 | UC04 | Fluxo Critico | Alta | Cypress |
| CN-E2E-09 | UC04 | Fluxo Critico | Alta | Cypress |
| CN-E2E-12 | UC01 | Integracao | Critica | Cypress |
| CN-E2E-13 | UC01 | Integracao | Critica | Cypress (multi-session) |

---

## Cobertura de Requisitos

| Regra de Negocio | Cenarios E2E que Cobrem |
|------------------|-------------------------|
| RN-020.1: OCR automatico | CN-E2E-01, CN-E2E-03 |
| RN-020.2: Motor configuravel | CN-E2E-04, CN-E2E-14 |
| RN-020.3: Processamento assincrono | CN-E2E-03, CN-E2E-06 |
| RN-020.4: Tratamento de falhas | CN-E2E-07, CN-E2E-09, CN-E2E-10 |
| RN-020.5: Reprocessamento | CN-E2E-04 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
