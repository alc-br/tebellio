# Casos de Teste Frontend - RF033

**Versao:** 1.0 | **Data:** 2025-12-01 | **RF:** RF033

---

## Codigo de Testes

```typescript
describe('RF033 - DocumentViewer', () => {
  it('TC-FE-01: Renderiza viewer corretamente', () => {
    render(<DocumentViewer documentId="doc-001" />);

    expect(screen.getByTestId('pdf-viewer')).toBeInTheDocument();
    expect(screen.getByTestId('metadata-panel')).toBeInTheDocument();
  });

  it('TC-FE-02: Exibe metadados do documento', async () => {
    render(<DocumentViewer documentId="doc-001" />);

    await waitFor(() => {
      expect(screen.getByText(/12345/)).toBeInTheDocument();
      expect(screen.getByText(/NASCIMENTO/)).toBeInTheDocument();
      expect(screen.getByText(/Joao Silva/)).toBeInTheDocument();
    });
  });

  it('TC-FE-03: Botao download funciona', async () => {
    const user = userEvent.setup();
    render(<DocumentViewer documentId="doc-001" />);

    const downloadBtn = screen.getByRole('button', { name: /baixar/i });
    await user.click(downloadBtn);

    expect(mockDownload).toHaveBeenCalledWith('/api/documentos/doc-001/download');
  });

  it('TC-FE-04: Navegacao de paginas funciona', async () => {
    const user = userEvent.setup();
    render(<DocumentViewer documentId="doc-001" />);

    await user.click(screen.getByRole('button', { name: /proxima/i }));

    expect(screen.getByText(/Pagina 2/)).toBeInTheDocument();
  });

  it('TC-FE-05: Zoom funciona', async () => {
    const user = userEvent.setup();
    render(<DocumentViewer documentId="doc-001" />);

    await user.click(screen.getByRole('button', { name: /zoom in/i }));

    const viewer = screen.getByTestId('pdf-viewer');
    expect(viewer).toHaveStyle({ transform: 'scale(1.25)' });
  });

  it('TC-FE-07: Loading state exibido', () => {
    render(<DocumentViewer documentId="doc-001" isLoading={true} />);

    expect(screen.getByTestId('loading-skeleton')).toBeInTheDocument();
  });

  it('TC-FE-08: Erro exibido quando falha', () => {
    render(<DocumentViewer documentId="doc-001" error="Erro ao carregar" />);

    expect(screen.getByText(/erro ao carregar/i)).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /tentar novamente/i })).toBeInTheDocument();
  });
});
```

---

## Historico

| Versao | Data | Autor |
|--------|------|-------|
| 1.0 | 2025-12-01 | Agente Architect |
