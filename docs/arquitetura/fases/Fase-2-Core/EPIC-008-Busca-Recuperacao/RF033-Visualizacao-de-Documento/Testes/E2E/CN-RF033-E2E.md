# Cenarios de Teste E2E - RF033

**Versao:** 1.0 | **Data:** 2025-12-01 | **RF:** RF033

---

## Resumo: 12 cenarios | Cypress

---

## Happy Path

### CN-E2E-01 - Visualizar documento da busca
1. Buscar "joao"
2. Clicar no primeiro resultado
3. Verificar viewer aberto
4. Verificar PDF carregado

### CN-E2E-02 - Download de documento
1. Abrir documento
2. Clicar "Baixar PDF"
3. Verificar arquivo baixado

### CN-E2E-03 - Navegar entre paginas
1. Abrir documento multipaginas
2. Clicar "Proxima pagina"
3. Verificar pagina 2
4. Clicar "Anterior"
5. Verificar pagina 1

---

## Controles

### CN-E2E-04 - Zoom in/out
1. Clicar zoom in 2x
2. Verificar zoom 150%
3. Clicar zoom out
4. Verificar zoom 125%

### CN-E2E-05 - Tela cheia
1. Clicar fullscreen
2. Verificar modo tela cheia
3. Pressionar ESC
4. Verificar saiu de tela cheia

---

## Metadados

### CN-E2E-06 - Exibir todos metadados
1. Verificar numero
2. Verificar tipo
3. Verificar nome
4. Verificar data
5. Verificar livro/pagina

---

## Performance

### CN-E2E-07 - Documento carrega < 3s
1. Abrir documento
2. Medir tempo ate renderizacao
3. Verificar < 3 segundos

---

## Historico

| Versao | Data | Autor |
|--------|------|-------|
| 1.0 | 2025-12-01 | Agente Architect |
