# GUIA DE TRADUCAO (i18n)

**Versao:** 2.0
**Data:** 2025-11-30

---

## Objetivo

Este guia documenta os pontos que devem ser traduzidos para garantir uma funcionalidade internacionalizada. Adapte conforme o framework e bibliotecas do projeto.

---

## Checklist de Traducao

Use este checklist para garantir que nenhum ponto foi esquecido:

- [ ] **Templates HTML** - Titulos, labels, botoes, placeholders
- [ ] **Mensagens no codigo** - Confirmacoes, dialogos, tooltips
- [ ] **Validacoes Frontend** - Mensagens de erro de formulario
- [ ] **Validacoes Backend** - Mensagens de erro da API
- [ ] **Toasts e Notificacoes** - Mensagens de sucesso/erro
- [ ] **Tooltips e Hints** - Ajudas contextuais
- [ ] **Badges e Status** - Labels de status
- [ ] **Breadcrumbs e Navegacao** - Titulos de navegacao
- [ ] **Tabelas** - Cabecalhos de colunas, mensagens "sem dados"
- [ ] **Paginacao** - Labels do paginador
- [ ] **Filtros** - Labels e opcoes
- [ ] **Dialogos de Confirmacao** - Titulos, mensagens, botoes
- [ ] **Mensagens de Erro HTTP** - Tratamento de erros da API
- [ ] **Pluralizacao** - Textos que mudam com quantidade

---

## Estrutura de Arquivos de Traducao

### Localizacao Sugerida

```
frontend/
└── i18n/
    ├── pt.json     <- Portugues (principal)
    ├── en.json     <- Ingles
    └── es.json     <- Espanhol (se necessario)
```

### Estrutura Hierarquica

```json
{
  "modulo": {
    "title": "Titulo",
    "subtitle": "Subtitulo",
    "fields": {
      "name": "Nome",
      "email": "Email"
    },
    "errors": {
      "required": "Campo obrigatorio",
      "invalid": "Valor invalido"
    },
    "buttons": {
      "save": "Salvar",
      "cancel": "Cancelar"
    }
  }
}
```

### Convencao de Nomenclatura

- Use **kebab-case** para chaves (ex: `new-user`, `clear-filters`)
- Hierarquia: `modulo.submodulo.chave`
- Prefixos comuns:
  - `field-*` - Campos de formulario
  - `error-*` - Mensagens de erro
  - `button-*` - Botoes
  - `tooltip-*` - Tooltips
  - `action-*` - Acoes de menu

---

## Traducao em Templates HTML

### Titulos e Labels

```html
<!-- ERRADO (texto hardcoded) -->
<h2>Usuarios</h2>

<!-- CORRETO (usando sistema de traducao) -->
<h2>{{ 'users.title' | translate }}</h2>
```

### Botoes

```html
<!-- ERRADO -->
<button>Novo Usuario</button>

<!-- CORRETO -->
<button>{{ 'users.new-user' | translate }}</button>
```

### Labels de Formulario

```html
<!-- ERRADO -->
<label>Email</label>

<!-- CORRETO -->
<label>{{ 'users.field-email' | translate }}</label>
```

### Placeholders

```html
<!-- ERRADO -->
<input placeholder="Digite o nome">

<!-- CORRETO -->
<input [placeholder]="'users.search-placeholder' | translate">
```

---

## Traducao em Codigo

### Mensagens de Confirmacao

```typescript
// ERRADO
const title = 'Excluir usuario';

// CORRETO
const title = this.translateService.translate('users.dialog-delete-title');
```

### Interpolacao de Variaveis

```json
{
  "users": {
    "delete-message": "Deseja excluir o usuario {{nome}}?"
  }
}
```

```typescript
this.translateService.translate('users.delete-message', { nome: usuario.nome });
```

---

## Validacoes de Formulario

### Frontend

```html
<!-- ERRADO -->
<span class="error">Email e obrigatorio</span>

<!-- CORRETO -->
<span class="error">{{ 'users.error-email-required' | translate }}</span>
```

### Backend (Python/FastAPI exemplo)

```python
# Usar codigos de erro que o frontend traduz
raise HTTPException(
    status_code=400,
    detail="validation.email-already-exists"
)
```

---

## Pluralizacao

```html
<!-- ERRADO -->
<span>{{count}} usuarios</span>

<!-- CORRETO -->
<span>
  {{count}} {{ count === 1 ? ('users.singular' | translate) : ('users.plural' | translate) }}
</span>
```

```json
{
  "users": {
    "singular": "usuario",
    "plural": "usuarios"
  }
}
```

---

## Boas Praticas

### SEMPRE FAZER

1. Usar sistema de traducao em todos os textos visiveis
2. Nomenclatura consistente de chaves
3. Interpolar variaveis corretamente
4. Tratar pluralizacao
5. Organizar hierarquicamente no JSON
6. Traduzir todos os idiomas necessarios

### NUNCA FAZER

1. Texto hardcoded em templates
2. Mensagens hardcoded no codigo
3. Misturar idiomas no mesmo arquivo
4. Esquecer tooltips ou hints
5. Concatenar strings traduzidas
6. Deixar chaves sem traducao em algum idioma

---

## Checklist Final

Antes de considerar traducao completa:

- [ ] Todos os textos visiveis usam sistema de traducao
- [ ] Todas as mensagens no codigo usam traducao
- [ ] Todas as chaves existem em todos os arquivos de idioma
- [ ] Validacoes de formulario traduzidas
- [ ] Tooltips e hints traduzidos
- [ ] Mensagens de erro HTTP traduzidas
- [ ] Dialogos de confirmacao traduzidos
- [ ] Badges e status traduzidos
- [ ] Filtros e opcoes traduzidos
- [ ] Cabecalhos de tabela traduzidos
- [ ] Botoes e acoes traduzidos
- [ ] Placeholders traduzidos
- [ ] Pluralizacao implementada
- [ ] Teste manual em todos os idiomas

---

## Estrutura Recomendada de Chaves

```json
{
  "modulo": {
    "title": "Titulo da Pagina",
    "subtitle": "Subtitulo",
    "new": "Novo Item",
    "filters": "Filtros",
    "clear-filters": "Limpar Filtros",
    "search-placeholder": "Placeholder de busca",
    "empty": "Nenhum registro encontrado",
    "count-singular": "registro encontrado",
    "count-plural": "registros encontrados",
    "fields": {
      "name": "Nome",
      "email": "Email"
    },
    "columns": {
      "name": "Nome",
      "status": "Status"
    },
    "actions": {
      "edit": "Editar",
      "delete": "Excluir"
    },
    "buttons": {
      "save": "Salvar",
      "cancel": "Cancelar"
    },
    "errors": {
      "required": "Campo obrigatorio",
      "invalid": "Valor invalido"
    },
    "dialogs": {
      "delete-title": "Excluir Item",
      "delete-message": "Deseja excluir {{nome}}?"
    }
  }
}
```

---

## Documentos Relacionados

- **GUIA-DEVELOPER.md** - Guia geral de desenvolvimento
- **GUIA-LAYOUT.md** - Padroes de layout

---

**Ultima Atualizacao:** 2025-11-30
**Versao:** 2.0
