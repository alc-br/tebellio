# Casos de Teste Frontend - RF034

**Versao:** 1.0 | **Data:** 2025-12-01 | **RF:** RF034

---

## Codigo de Testes

```typescript
describe('RF034 - ExportModal', () => {
  it('TC-FE-01: Modal abre ao clicar Exportar', async () => {
    const user = userEvent.setup();
    render(<SearchResults items={mockItems} />);

    await user.click(screen.getByRole('button', { name: /exportar/i }));

    expect(screen.getByRole('dialog')).toBeInTheDocument();
    expect(screen.getByText(/exportar resultados/i)).toBeInTheDocument();
  });

  it('TC-FE-02: Selecionar formato funciona', async () => {
    const user = userEvent.setup();
    render(<ExportModal onExport={vi.fn()} />);

    await user.click(screen.getByLabelText(/excel/i));

    expect(screen.getByLabelText(/excel/i)).toBeChecked();
    expect(screen.getByText(/selecionar colunas/i)).toBeInTheDocument();
  });

  it('TC-FE-03: Selecionar colunas funciona', async () => {
    const user = userEvent.setup();
    render(<ExportModal format="excel" onExport={vi.fn()} />);

    await user.click(screen.getByLabelText(/numero/i));
    await user.click(screen.getByLabelText(/nome/i));

    expect(screen.getByLabelText(/numero/i)).toBeChecked();
    expect(screen.getByLabelText(/nome/i)).toBeChecked();
  });

  it('TC-FE-04: Selecionar registros funciona', async () => {
    const user = userEvent.setup();
    render(<ExportModal onExport={vi.fn()} />);

    await user.click(screen.getByLabelText(/todos os resultados/i));

    expect(screen.getByLabelText(/todos os resultados/i)).toBeChecked();
    expect(screen.getByText(/234 documentos/i)).toBeInTheDocument();
  });

  it('TC-FE-06: Download Excel inicia', async () => {
    const mockExport = vi.fn();
    const user = userEvent.setup();

    render(<ExportModal onExport={mockExport} />);

    await user.click(screen.getByLabelText(/excel/i));
    await user.click(screen.getByLabelText(/numero/i));
    await user.click(screen.getByRole('button', { name: /exportar/i }));

    expect(mockExport).toHaveBeenCalledWith({
      format: 'excel',
      columns: ['numero']
    });
  });

  it('TC-FE-09: Contador de selecionados atualiza', async () => {
    const user = userEvent.setup();
    render(<SearchResults items={mockItems} />);

    await user.click(screen.getByTestId('select-item-1'));
    await user.click(screen.getByTestId('select-item-2'));

    expect(screen.getByText(/2 selecionados/i)).toBeInTheDocument();
  });

  it('TC-FE-13: Progress bar exibida', () => {
    render(<ExportProgress progress={45} />);

    expect(screen.getByRole('progressbar')).toBeInTheDocument();
    expect(screen.getByText(/45%/i)).toBeInTheDocument();
  });

  it('TC-FE-14: Notificacao ao completar', async () => {
    render(<ExportNotification status="completed" downloadUrl="/download/123" />);

    expect(screen.getByText(/exportacao concluida/i)).toBeInTheDocument();
    expect(screen.getByRole('link', { name: /download/i })).toHaveAttribute(
      'href',
      '/download/123'
    );
  });
});
```

---

## Historico

| Versao | Data | Autor |
|--------|------|-------|
| 1.0 | 2025-12-01 | Agente Architect |
