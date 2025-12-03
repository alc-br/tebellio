# Casos de Teste Frontend - RF061

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF061 - Abertura de Livro
**CN Relacionado:** CN-RF061-Frontend
**MT Relacionado:** MT-RF061-Frontend
**Tipo:** Frontend (Componentes/UI)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Wizard de Abertura | 6 | TC-FE-01 a TC-FE-06 |
| Listagem | 2 | TC-FE-07, TC-FE-08 |
| Tratamento de Erros | 3 | TC-FE-09 a TC-FE-11 |
| Acessibilidade | 2 | TC-FE-12, TC-FE-13 |
| **TOTAL** | **13** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 13 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Principio de Teste Frontend

> **API sempre MOCKADA com MSW.** Testamos COMO a interface REAGE a diferentes respostas.

---

## Testes do Wizard (UC02)

### TC-FE-01 - Renderizacao completa do wizard

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-01 |
| **Cenario** | CN-FE-01 |
| **Massa** | N/A |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { render, screen } from '@testing-library/react';
import { WizardAberturaLivro } from './WizardAberturaLivro';

describe('WizardAberturaLivro', () => {
  it('TC-FE-01: deve renderizar wizard completo', () => {
    render(<WizardAberturaLivro />);

    expect(screen.getByText(/1\. Tipo de Livro/i)).toBeInTheDocument();
    expect(screen.getByText(/2\. Serie/i)).toBeInTheDocument();
    expect(screen.getByText(/3\. Configuracoes/i)).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /Proximo/i })).toBeEnabled();
  });
});
```

---

### TC-FE-02 - Criar livro com sucesso (fluxo completo)

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-02 |
| **Cenario** | CN-FE-06 |
| **Massa** | MT-FE-MOCK-SUCCESS |
| **Prioridade** | Critica |
| **Status** | Pendente |

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | UC |
|---------------|---------|-------|-----|
| TC-FE-01 | CN-FE-01 | N/A | UC02 |
| TC-FE-02 | CN-FE-06 | MT-FE-MOCK-SUCCESS | UC02 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
