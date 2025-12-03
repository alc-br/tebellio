# Cenarios de Teste Frontend - RF033

**Versao:** 1.0 | **Data:** 2025-12-01 | **RF:** RF033

---

## Resumo: 20 cenarios | Frontend UI

---

## Componente DocumentViewer

### CN-FE-01 - Renderiza viewer
- Componente `<DocumentViewer />`
- Exibe PDF no iframe/canvas

### CN-FE-02 - Exibe metadados
- Painel lateral com informacoes
- Numero, tipo, nome, data, livro, pagina

### CN-FE-03 - Botao download
- Botao "Baixar PDF"
- Trigger download

### CN-FE-04 - Navegacao de paginas
- Botoes anterior/proxima
- Input de numero de pagina

### CN-FE-05 - Zoom in/out
- Botoes de zoom
- Scroll wheel zoom

### CN-FE-06 - Modo tela cheia
- Botao fullscreen
- ESC para sair

---

## Loading States

### CN-FE-07 - Loading ao carregar
- Skeleton/spinner enquanto carrega

### CN-FE-08 - Erro ao carregar
- Mensagem de erro
- Botao tentar novamente

---

## Acoes

### CN-FE-09 - Imprimir documento
- Botao "Imprimir"
- Abre dialogo de impressao

### CN-FE-10 - Compartilhar link
- Botao "Compartilhar"
- Copia link para clipboard

---

## Historico

| Versao | Data | Autor |
|--------|------|-------|
| 1.0 | 2025-12-01 | Agente Architect |
