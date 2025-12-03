# GUIA-LAYOUT.md

Guia de padronizacao de layout e uso de componentes visuais.

**Versao:** 2.0
**Data:** 2025-11-30

---

## 1. Visao Geral

Este guia documenta os padroes de layout estabelecidos para o projeto e orienta sobre como utilizar os componentes disponiveis de forma consistente.

---

## 2. Leitura Obrigatoria

Antes de desenvolver qualquer tela:

1. **Documentacao do framework/template utilizado**
2. **Componentes disponiveis no projeto**
3. **Padroes de estilo estabelecidos**

---

## 3. Padroes de Layout Estabelecidos

### 3.1 Estrutura Base de Pagina

```html
<div class="page-container">
    <div class="page-content">
        <!-- Conteudo da pagina -->
    </div>
</div>
```

**Regras:**
- Manter consistencia entre paginas
- Usar classes de estilo do projeto
- Responsividade (mobile/desktop)

### 3.2 Cabecalho de Pagina (Titulo + Acoes)

```html
<div class="page-header">
    <div>
        <!-- Breadcrumb (opcional) -->
        <nav class="breadcrumb">...</nav>

        <!-- Titulo -->
        <h2 class="page-title">Titulo da Pagina</h2>

        <!-- Subtitulo -->
        <p class="page-subtitle">Descricao da pagina</p>
    </div>

    <!-- Botoes de acao -->
    <div class="page-actions">
        <button>Criar Novo</button>
    </div>
</div>
```

### 3.3 Cards de Conteudo

```html
<div class="card">
    <!-- Header do card -->
    <div class="card-header">
        <h3>Titulo do Card</h3>
        <p>Descricao</p>
    </div>

    <!-- Conteudo -->
    <div class="card-body">
        <!-- Conteudo aqui -->
    </div>
</div>
```

### 3.4 Tabelas

```html
<table class="data-table">
    <thead>
        <tr>
            <th>Coluna 1</th>
            <th>Coluna 2</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>Valor 1</td>
            <td>Valor 2</td>
        </tr>
    </tbody>
</table>
```

### 3.5 Campos de Busca

```html
<div class="search-field">
    <input type="text" placeholder="Buscar...">
    <button type="submit">Buscar</button>
</div>
```

### 3.6 Status Badges

```html
<span class="badge badge-success">Ativo</span>
<span class="badge badge-danger">Inativo</span>
```

### 3.7 Menu de Acoes

```html
<div class="actions-menu">
    <button class="menu-trigger">...</button>
    <ul class="menu-items">
        <li><a href="#">Editar</a></li>
        <li><a href="#">Excluir</a></li>
    </ul>
</div>
```

### 3.8 Estado Vazio

```html
<div class="empty-state">
    <div class="empty-icon">
        <!-- Icone -->
    </div>
    <h3>Nenhum item encontrado</h3>
    <p>Clique em "Criar" para adicionar o primeiro item</p>
</div>
```

---

## 4. Regras de Padronizacao

### 4.1 Obrigatorias

1. **Usar sistema de traducao** para textos - nunca hardcoded
2. **Usar biblioteca de icones padrao** do projeto
3. **Sempre incluir estados vazios** nas listagens
4. **Sempre incluir loading states** durante carregamento
5. **Sempre usar classes de estilo** do padrao do projeto

### 4.2 Responsividade

- Testar em diferentes tamanhos de tela
- Mobile-first ou desktop-first (conforme projeto)
- Breakpoints consistentes

### 4.3 Tamanhos de Icones

- Pequeno - Breadcrumbs, detalhes
- Padrao - Botoes, menus
- Medio - Cards
- Grande - Estados vazios

---

## 5. Checklist de Desenvolvimento

Antes de considerar uma tela pronta:

- [ ] Layout segue estrutura padrao
- [ ] Titulo e subtitulo com traducoes
- [ ] Cards com estilos consistentes
- [ ] Tabela com estados de hover
- [ ] Menu de acoes implementado
- [ ] Estado vazio implementado
- [ ] Loading state implementado
- [ ] Paginacao quando necessario
- [ ] Responsividade testada (mobile/desktop)
- [ ] Dark mode funcionando (se aplicavel)

---

## 6. Documentos Relacionados

- **GUIA-DEVELOPER.md** - Guia geral de desenvolvimento
- **GUIA-TRANSLATE.md** - Internacionalizacao

---

**Ultima Atualizacao:** 2025-11-30
**Versao:** 2.0
