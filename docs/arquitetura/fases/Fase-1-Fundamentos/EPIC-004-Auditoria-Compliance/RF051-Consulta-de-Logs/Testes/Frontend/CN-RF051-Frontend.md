# Cenarios de Teste - Frontend - RF051

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF051 - Consulta de Logs
**Framework:** React + TypeScript
**Casos de Uso:** UC01, UC02, UC03, UC04, UC05

---

## Indice

- [Componentes de Interface](#componentes-de-interface)
- [Tela de Consulta](#tela-de-consulta)
- [Filtros e Busca](#filtros-e-busca)
- [Listagem de Logs](#listagem-de-logs)
- [Detalhe do Log](#detalhe-do-log)
- [Exportacao](#exportacao)
- [Filtros Salvos](#filtros-salvos)

---

## Componentes de Interface

### Estrutura de Componentes

```
AuditLogsPage/
├── AuditLogsPage.tsx (Container)
├── components/
│   ├── LogsFilters.tsx
│   ├── LogsTable.tsx
│   ├── LogDetail.tsx
│   ├── ExportDialog.tsx
│   ├── SavedFiltersMenu.tsx
│   └── QuickSearch.tsx
├── hooks/
│   ├── useAuditLogs.ts
│   ├── useLogFilters.ts
│   └── useExport.ts
└── types/
    └── audit-log.types.ts
```

---

## Tela de Consulta

### CN-FRONT-001: Renderizacao Inicial da Tela
**UC Relacionado:** UC01
**Prioridade:** Alta
**Tipo:** Renderizacao

**Pre-condicao:**
- Usuario autenticado com permissao AUDIT_READ
- Navegacao para /auditoria/logs

**Comportamento Esperado:**
1. Componente `AuditLogsPage` renderiza
2. Titulo "Logs de Auditoria" exibido
3. Filtros visiveis com valores default
4. Periodo default: ultimas 24h
5. Loader exibido durante fetch inicial
6. Tabela de logs renderizada com dados
7. Paginacao exibida

**Elementos UI:**
- Header com titulo
- Painel de filtros (colapsavel)
- Campo de busca rapida
- Tabela de logs
- Controles de paginacao
- Botoes: Exportar, Salvar Filtro

---

### CN-FRONT-002: Loading State
**UC Relacionado:** UC01
**Prioridade:** Alta
**Tipo:** Estado

**Comportamento:**
- Durante fetch inicial: Skeleton loader na tabela
- Durante filtro: Overlay de loading na tabela
- Spinner nos botoes de acao durante processamento
- Desabilitar controles durante loading

**Elementos:**
```tsx
<TableSkeleton rows={20} />
<LoadingOverlay visible={isLoading} />
<Button loading={isExporting}>Exportar</Button>
```

---

### CN-FRONT-003: Error State
**UC Relacionado:** UC01
**Prioridade:** Alta
**Tipo:** Estado

**Cenarios de Erro:**
1. **Erro de Autenticacao (401)**
   - Redirecionar para login
   - Exibir mensagem: "Sessao expirada"

2. **Erro de Permissao (403)**
   - Exibir alerta: "Voce nao tem permissao para acessar logs de auditoria"
   - Desabilitar toda a interface

3. **Erro de Servidor (500)**
   - Exibir mensagem: "Erro ao carregar logs. Tente novamente."
   - Botao "Tentar Novamente"

4. **Erro de Rede**
   - Exibir: "Sem conexao com o servidor"
   - Botao "Recarregar"

---

### CN-FRONT-004: Empty State
**UC Relacionado:** UC01 - EX03
**Prioridade:** Media
**Tipo:** Estado

**Comportamento:**
- Quando nenhum log encontrado
- Exibir icone de busca vazia
- Mensagem: "Nenhum log encontrado com os filtros aplicados"
- Sugestoes:
  - "Tente ampliar o periodo"
  - "Remova alguns filtros"
  - "Use a busca rapida"
- Botao "Limpar Filtros"

---

## Filtros e Busca

### CN-FRONT-005: Painel de Filtros - Exibicao
**UC Relacionado:** UC01
**Prioridade:** Alta
**Tipo:** Funcional

**Filtros Disponiveis:**

1. **Periodo (Date Range Picker)**
   - Label: "Periodo"
   - Campos: Data Inicio, Data Fim
   - Botoes rapidos: Hoje, Ontem, Ultimos 7 dias, Ultimos 30 dias
   - Validacao: data_inicio <= data_fim

2. **Usuario (Autocomplete)**
   - Label: "Usuario"
   - Placeholder: "Buscar usuario..."
   - Busca dinamica (debounce 300ms)
   - Exibir: nome e email

3. **Acao (Multi-Select)**
   - Label: "Acao"
   - Opcoes: CREATE, READ, UPDATE, DELETE, LOGIN, etc
   - Placeholder: "Todas as acoes"
   - Badge com numero selecionado

4. **Recurso (Select)**
   - Label: "Tipo de Recurso"
   - Opcoes: Livro, Ato, Usuario, Documento, etc
   - Placeholder: "Todos os recursos"

5. **Status (Select)**
   - Label: "Status"
   - Opcoes: SUCCESS, ERROR, DENIED
   - Com badge colorido

6. **Severidade (Select)**
   - Label: "Severidade"
   - Opcoes: INFO, WARNING, ERROR, CRITICAL
   - Com icone por nivel

7. **IP (Text Input)**
   - Label: "Endereco IP"
   - Placeholder: "192.168.1.100"
   - Validacao de formato IP

**Botoes:**
- "Pesquisar" (primario)
- "Limpar" (secundario)
- "Salvar Filtro" (outline)

---

### CN-FRONT-006: Aplicacao de Filtros
**UC Relacionado:** UC01
**Prioridade:** Alta
**Tipo:** Funcional

**Comportamento:**
1. Usuario preenche filtros
2. Clica em "Pesquisar"
3. Loading overlay exibido
4. Request enviado com filtros
5. Tabela atualizada com resultados
6. URL atualizada com query params
7. Badge com numero de filtros ativos

**Validacoes:**
- Periodo maximo: 90 dias
- Se > 90 dias: Exibir warning "Periodo muito amplo. Considere usar exportacao"
- Data inicio <= Data fim

---

### CN-FRONT-007: Limpar Filtros
**UC Relacionado:** UC01
**Prioridade:** Media
**Tipo:** Funcional

**Comportamento:**
1. Usuario clica em "Limpar"
2. Todos os filtros resetados para default
3. Periodo volta para ultimas 24h
4. Tabela recarregada com filtros default
5. URL limpa (sem query params)

---

### CN-FRONT-008: Busca Rapida
**UC Relacionado:** UC01 - FA01
**Prioridade:** Media
**Tipo:** Funcional

**Comportamento:**
1. Campo de busca no topo da tela
2. Placeholder: "Buscar por usuario, IP, recurso..."
3. Debounce de 500ms
4. Busca em tempo real
5. Icone de loading durante busca
6. Botao "X" para limpar busca

**Busca em:**
- Nome do usuario
- Email do usuario
- Endereco IP
- ID do recurso
- Nome do recurso

---

### CN-FRONT-009: Filtros Rapidos (Quick Filters)
**UC Relacionado:** UC01
**Prioridade:** Baixa
**Tipo:** Funcional

**Botoes de Filtro Rapido:**
```tsx
<Chip onClick={() => applyQuickFilter('errors')}>
  Erros Hoje
</Chip>
<Chip onClick={() => applyQuickFilter('access-denied')}>
  Acessos Negados
</Chip>
<Chip onClick={() => applyQuickFilter('logins')}>
  Logins
</Chip>
<Chip onClick={() => applyQuickFilter('critical')}>
  Criticos
</Chip>
```

**Comportamento:**
- Clique aplica filtro predefinido
- Badge "ativo" quando aplicado
- Pode combinar com outros filtros

---

## Listagem de Logs

### CN-FRONT-010: Tabela de Logs - Renderizacao
**UC Relacionado:** UC01
**Prioridade:** Alta
**Tipo:** Renderizacao

**Colunas da Tabela:**

| Coluna | Largura | Ordenavel | Formato |
|--------|---------|-----------|---------|
| Data/Hora | 180px | Sim | DD/MM/YYYY HH:mm:ss |
| Usuario | 200px | Sim | Nome + Avatar |
| Acao | 120px | Sim | Badge colorido |
| Recurso | 200px | Sim | Tipo + ID |
| Status | 100px | Sim | Badge (verde/vermelho/amarelo) |
| IP | 140px | Nao | 192.168.1.100 |
| Acoes | 80px | Nao | Botao "Ver" |

**Comportamento:**
- Linhas alternam cores (zebrado)
- Hover effect nas linhas
- Clique na linha abre detalhe
- Double-click copia ID do log

---

### CN-FRONT-011: Ordenacao de Colunas
**UC Relacionado:** UC01
**Prioridade:** Alta
**Tipo:** Funcional

**Comportamento:**
1. Usuario clica no header da coluna
2. Icone de ordenacao atualizado (↑/↓)
3. Primeira clique: ASC
4. Segunda clique: DESC
5. Terceira clique: Remove ordenacao
6. Tabela recarrega com nova ordem
7. URL atualizada com sort params

**Colunas Ordenaveis:**
- Data/Hora (default: DESC)
- Usuario
- Acao
- Recurso
- Status

---

### CN-FRONT-012: Paginacao
**UC Relacionado:** UC01
**Prioridade:** Alta
**Tipo:** Funcional

**Controles:**
```tsx
<Pagination
  page={currentPage}
  totalPages={totalPages}
  totalRecords={totalRecords}
  pageSize={pageSize}
  onPageChange={handlePageChange}
  onPageSizeChange={handlePageSizeChange}
/>
```

**Elementos:**
- Botoes: Primeira, Anterior, Proxima, Ultima
- Input para ir para pagina especifica
- Select de page_size: 10, 20, 50, 100
- Info: "Exibindo 1-20 de 500 registros"

**Comportamento:**
- Clique em pagina: Carrega novos dados
- URL atualizada com page param
- Desabilitar botoes quando no limite
- Scroll para topo ao mudar pagina

---

### CN-FRONT-013: Formatacao de Dados
**UC Relacionado:** UC01
**Prioridade:** Media
**Tipo:** UI/UX

**Formatacoes:**

1. **Data/Hora:**
   ```tsx
   // Hoje: "Hoje as 14:30"
   // Ontem: "Ontem as 10:15"
   // Outros: "15/11/2025 09:30"
   // Tooltip: Data completa com timezone
   ```

2. **Usuario:**
   ```tsx
   <Avatar src={user.avatar} />
   <div>
     <strong>{user.name}</strong>
     <span>{user.email}</span>
   </div>
   ```

3. **Acao:**
   ```tsx
   <Badge color={getActionColor(action)}>
     {ACTION_LABELS[action]}
   </Badge>
   ```

4. **Status:**
   ```tsx
   <Badge color={status === 'SUCCESS' ? 'green' : 'red'}>
     <Icon /> {status}
   </Badge>
   ```

5. **IP com Geolocation:**
   ```tsx
   <Tooltip content="Sao Paulo, SP - Brasil">
     <span>{ipAddress}</span>
     <Flag country="BR" />
   </Tooltip>
   ```

---

### CN-FRONT-014: Selecao de Logs
**UC Relacionado:** UC03
**Prioridade:** Media
**Tipo:** Funcional

**Comportamento:**
- Checkbox na primeira coluna
- Checkbox "Selecionar Todos" no header
- Badge com numero selecionado
- Barra de acoes aparece quando > 0 selecionados
- Acoes em lote: Exportar Selecionados

```tsx
<ActionBar visible={selectedCount > 0}>
  {selectedCount} logs selecionados
  <Button>Exportar Selecionados</Button>
  <Button>Limpar Selecao</Button>
</ActionBar>
```

---

## Detalhe do Log

### CN-FRONT-015: Modal de Detalhe
**UC Relacionado:** UC02
**Prioridade:** Alta
**Tipo:** Renderizacao

**Trigger:**
- Clique na linha da tabela
- Clique no botao "Ver"
- URL: /auditoria/logs/:logId

**Modal/Drawer:**
- Largura: 60% da tela (ou drawer lateral)
- Header: ID do log + badge de status
- Botao fechar (X)
- Botoes: Anterior, Proximo, Copiar, Ver Historico

**Secoes:**

1. **Cabecalho**
   - Timestamp (local + UTC)
   - Severidade (badge)
   - Status (badge)

2. **Usuario e Sessao**
   - Avatar + Nome + Email
   - Perfil
   - ID da Sessao
   - IP + Geolocalizacao
   - Dispositivo (parseado do user-agent)

3. **Acao e Recurso**
   - Tipo de acao
   - Tipo de recurso + ID
   - Link para o recurso (se existir)

4. **Dados Alterados**
   - Tabs: Diff, JSON Antes, JSON Depois
   - Diff visual side-by-side

5. **Metadados**
   - Request ID
   - Duracao (ms)
   - Hash de integridade
   - Status da assinatura

---

### CN-FRONT-016: Visualizacao de Diff
**UC Relacionado:** UC02
**Prioridade:** Alta
**Tipo:** Funcional

**Modos de Visualizacao:**

1. **Diff Side-by-Side:**
   ```tsx
   <DiffViewer
     oldValue={log.old_values}
     newValue={log.new_values}
     splitView={true}
     showDiffOnly={false}
   />
   ```

2. **JSON Antes:**
   ```tsx
   <JsonViewer
     data={log.old_values}
     collapsed={1}
     theme="dark"
   />
   ```

3. **JSON Depois:**
   ```tsx
   <JsonViewer
     data={log.new_values}
     collapsed={1}
     theme="dark"
   />
   ```

**Features:**
- Highlight de campos alterados
- Expand/collapse de objetos
- Copy to clipboard
- Search dentro do JSON

---

### CN-FRONT-017: Navegacao Entre Logs
**UC Relacionado:** UC02 - FA01
**Prioridade:** Media
**Tipo:** Funcional

**Botoes:**
- "< Anterior" (desabilitado se primeiro)
- "> Proximo" (desabilitado se ultimo)

**Comportamento:**
1. Clique em "Proximo"
2. Modal atualiza para proximo log da lista
3. URL atualizada
4. Animacao de transicao (slide)

**Atalhos:**
- Seta esquerda: Anterior
- Seta direita: Proximo
- ESC: Fechar modal

---

### CN-FRONT-018: Copiar Log
**UC Relacionado:** UC02 - FA03
**Prioridade:** Baixa
**Tipo:** Funcional

**Botao "Copiar":**
1. Copia JSON completo do log para clipboard
2. Toast: "Log copiado para a area de transferencia"
3. Feedback visual no botao (checkmark)

```tsx
const handleCopy = async () => {
  await navigator.clipboard.writeText(JSON.stringify(log, null, 2));
  showToast('Log copiado!');
};
```

---

### CN-FRONT-019: Ver Historico do Recurso
**UC Relacionado:** UC02 - FA02, UC04
**Prioridade:** Media
**Tipo:** Navegacao

**Botao "Ver Historico":**
1. Clique no botao
2. Redireciona para tela de historico do recurso
3. URL: /auditoria/historico/:resourceType/:resourceId
4. Filtros aplicados automaticamente

---

### CN-FRONT-020: Alerta de Integridade
**UC Relacionado:** UC02 - EX02
**Prioridade:** Alta
**Tipo:** Seguranca

**Quando hash invalido:**
```tsx
<Alert severity="error" icon={<WarningIcon />}>
  <AlertTitle>Alerta de Seguranca</AlertTitle>
  Hash de integridade nao confere. Este log pode ter sido adulterado.
  <br />
  <small>
    Hash armazenado: {log.hash}
    <br />
    Hash calculado: {calculatedHash}
  </small>
</Alert>
```

**Comportamento:**
- Alerta vermelho destacado
- Icone de aviso
- Log toda a tela com overlay vermelho
- Botao "Reportar Incidente"

---

## Exportacao

### CN-FRONT-021: Dialogo de Exportacao
**UC Relacionado:** UC03
**Prioridade:** Alta
**Tipo:** Funcional

**Trigger:**
- Botao "Exportar" na tela principal
- Botao "Exportar Selecionados" na action bar

**Dialog:**
```tsx
<ExportDialog
  open={exportDialogOpen}
  filters={currentFilters}
  selectedLogs={selectedLogs}
  onExport={handleExport}
  onClose={handleCloseDialog}
/>
```

**Campos:**

1. **Formato**
   - Radio buttons: CSV, JSON, JSON Lines
   - Descricao de cada formato

2. **Campos a Incluir**
   - Multi-select com todos os campos disponiveis
   - Checkbox "Selecionar Todos"
   - Campos agrupados: Usuario, Recurso, Metadados

3. **Opcoes Adicionais**
   - Checkbox "Incluir dados alterados (old_values/new_values)"
   - Checkbox "Compactar em ZIP"

4. **Preview**
   - "Estimativa: ~1.500 registros (~250 KB)"
   - Warning se > 10.000 registros

**Botoes:**
- "Cancelar"
- "Exportar" (primario)

---

### CN-FRONT-022: Processo de Exportacao
**UC Relacionado:** UC03
**Prioridade:** Alta
**Tipo:** Funcional

**Fluxo:**
1. Usuario clica em "Exportar"
2. Dialog fecha
3. Toast: "Exportacao iniciada"
4. Icone de notificacao com badge
5. Progresso exibido em toast persistente
6. Quando completo: Toast "Exportacao concluida. Clique para baixar"
7. Clique no toast: Download do arquivo

**Estados:**
```tsx
<ExportProgress
  status="processing" // queued, processing, completed, failed
  progress={45} // 0-100
  estimatedTime={30} // segundos
  onCancel={handleCancelExport}
/>
```

---

### CN-FRONT-023: Download de Arquivo
**UC Relacionado:** UC03
**Prioridade:** Alta
**Tipo:** Funcional

**Comportamento:**
1. Exportacao completa
2. Notificacao com botao "Baixar"
3. Clique no botao
4. Download inicia automaticamente
5. Nome do arquivo: logs-export-YYYY-MM-DD-HHmmss.csv

```tsx
const handleDownload = async (exportId: string) => {
  const response = await api.get(`/audit/exports/${exportId}/download`);
  const blob = new Blob([response.data]);
  const url = window.URL.createObjectURL(blob);
  const link = document.createElement('a');
  link.href = url;
  link.download = `logs-export-${Date.now()}.csv`;
  link.click();
};
```

---

### CN-FRONT-024: Limite de Exportacao
**UC Relacionado:** UC03 - EX01
**Prioridade:** Media
**Tipo:** Validacao

**Quando > 100.000 registros:**
```tsx
<Alert severity="warning">
  <AlertTitle>Limite Excedido</AlertTitle>
  A exportacao excede o limite de 100.000 registros.
  <br />
  Por favor, refine os filtros ou entre em contato com o suporte.
  <br />
  <br />
  Estimativa atual: {estimatedRecords.toLocaleString()} registros
</Alert>
```

**Comportamento:**
- Desabilitar botao "Exportar"
- Sugerir filtros mais restritivos
- Link para documentacao

---

### CN-FRONT-025: Exportacao em Background
**UC Relacionado:** UC03 - FA02
**Prioridade:** Media
**Tipo:** Funcional

**Quando > 10.000 registros:**
```tsx
<Alert severity="info">
  Esta exportacao sera processada em segundo plano.
  Voce recebera uma notificacao quando estiver pronta.
  <br />
  Um email tambem sera enviado para: {userEmail}
</Alert>
```

**Comportamento:**
- Exportacao vai para fila
- Usuario pode fechar o dialog
- Icone de notificacao mostra status
- Email enviado quando completo
- Link no email para download

---

## Filtros Salvos

### CN-FRONT-026: Menu de Filtros Salvos
**UC Relacionado:** UC05
**Prioridade:** Media
**Tipo:** Funcional

**Localizacao:**
- Dropdown "Filtros Salvos" acima dos filtros
- Icone de estrela

**Menu:**
```tsx
<SavedFiltersMenu>
  <MenuItem>
    <StarIcon /> Meus Erros
  </MenuItem>
  <MenuItem>
    <ShareIcon /> Alteracoes Criticas (compartilhado)
  </MenuItem>
  <Divider />
  <MenuItem onClick={openSaveDialog}>
    <AddIcon /> Salvar Filtro Atual
  </MenuItem>
  <MenuItem onClick={openManageDialog}>
    <SettingsIcon /> Gerenciar Filtros
  </MenuItem>
</SavedFiltersMenu>
```

---

### CN-FRONT-027: Salvar Filtro
**UC Relacionado:** UC05
**Prioridade:** Media
**Tipo:** Funcional

**Dialog:**
```tsx
<SaveFilterDialog>
  <TextField
    label="Nome do Filtro"
    required
    placeholder="Ex: Erros de Hoje"
  />
  <TextField
    label="Descricao"
    multiline
    rows={3}
    placeholder="Descreva o proposito deste filtro..."
  />
  <Checkbox
    label="Compartilhar com outros usuarios"
    checked={shared}
  />
  <ColorPicker
    label="Cor (opcional)"
    value={color}
  />

  <Button>Cancelar</Button>
  <Button primary>Salvar</Button>
</SaveFilterDialog>
```

**Validacoes:**
- Nome obrigatorio
- Nome unico (verificar duplicacao)
- Se duplicado: "Ja existe um filtro com este nome"

---

### CN-FRONT-028: Aplicar Filtro Salvo
**UC Relacionado:** UC05
**Prioridade:** Media
**Tipo:** Funcional

**Comportamento:**
1. Usuario seleciona filtro no menu
2. Filtros aplicados automaticamente
3. Variaveis processadas ({{today}}, {{now}})
4. Tabela recarregada
5. Badge "Filtro: Nome do Filtro" exibido
6. Botao "Editar Filtro" disponivel

---

### CN-FRONT-029: Gerenciar Filtros
**UC Relacionado:** UC05
**Prioridade:** Media
**Tipo:** Funcional

**Dialog de Gerenciamento:**
```tsx
<ManageFiltersDialog>
  <List>
    {savedFilters.map(filter => (
      <ListItem key={filter.id}>
        <ColorDot color={filter.color} />
        <div>
          <strong>{filter.name}</strong>
          {filter.shared && <ShareIcon />}
          <br />
          <small>{filter.description}</small>
        </div>
        <IconButton onClick={() => editFilter(filter)}>
          <EditIcon />
        </IconButton>
        <IconButton onClick={() => deleteFilter(filter)}>
          <DeleteIcon />
        </IconButton>
      </ListItem>
    ))}
  </List>
</ManageFiltersDialog>
```

**Acoes:**
- Editar filtro
- Deletar filtro
- Duplicar filtro
- Compartilhar/Descompartilhar
- Definir como padrao

---

### CN-FRONT-030: Deletar Filtro
**UC Relacionado:** UC05
**Prioridade:** Baixa
**Tipo:** Funcional

**Confirmacao:**
```tsx
<ConfirmDialog
  title="Deletar Filtro?"
  message={`Tem certeza que deseja deletar o filtro "${filter.name}"?`}
  confirmText="Deletar"
  confirmColor="error"
  onConfirm={handleDelete}
  onCancel={handleCancel}
/>
```

---

## Responsividade

### CN-FRONT-031: Mobile View
**Prioridade:** Media
**Tipo:** UI/UX

**Adaptacoes:**
- Filtros em drawer lateral
- Tabela vira lista de cards
- Paginacao simplificada
- Botoes empilhados verticalmente
- Modal de detalhe ocupa tela inteira

---

### CN-FRONT-032: Tablet View
**Prioridade:** Media
**Tipo:** UI/UX

**Adaptacoes:**
- Tabela com scroll horizontal
- Algumas colunas ocultas (prioridade)
- Filtros colapsados por padrao

---

## Acessibilidade

### CN-FRONT-033: Navegacao por Teclado
**Prioridade:** Alta
**Tipo:** Acessibilidade

**Atalhos:**
- Tab: Navegar entre elementos
- Enter: Selecionar/Ativar
- Espaco: Checkbox
- Esc: Fechar modal
- Ctrl+F: Focar busca rapida
- Ctrl+E: Abrir exportacao
- Setas: Navegar tabela

---

### CN-FRONT-034: Screen Reader
**Prioridade:** Alta
**Tipo:** Acessibilidade

**Requisitos:**
- Labels em todos os inputs
- aria-labels nos botoes de icone
- aria-live regions para notificacoes
- Tabela com headers semanticos
- Anuncios de mudancas de estado

---

## Performance

### CN-FRONT-035: Virtualizacao de Lista
**Prioridade:** Media
**Tipo:** Performance

**Quando > 100 registros:**
- Usar react-virtual ou react-window
- Renderizar apenas linhas visiveis
- Smooth scroll

---

### CN-FRONT-036: Debounce e Throttle
**Prioridade:** Alta
**Tipo:** Performance

**Aplicar em:**
- Busca rapida: debounce 500ms
- Autocomplete de usuario: debounce 300ms
- Scroll: throttle 100ms
- Resize: throttle 200ms

---

## Matriz de Cobertura

| UC | Cenarios | Prioridade Alta | Prioridade Media | Prioridade Baixa |
|----|----------|----------------|------------------|------------------|
| UC01 | CN-FRONT-001 a CN-FRONT-014 | 8 | 5 | 1 |
| UC02 | CN-FRONT-015 a CN-FRONT-020 | 3 | 2 | 1 |
| UC03 | CN-FRONT-021 a CN-FRONT-025 | 3 | 2 | 0 |
| UC04 | Coberto em CN-FRONT-019 | - | - | - |
| UC05 | CN-FRONT-026 a CN-FRONT-030 | 0 | 5 | 0 |
| Extras | CN-FRONT-031 a CN-FRONT-036 | 3 | 3 | 0 |
| **TOTAL** | **36** | **17** | **17** | **2** |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial - 36 cenarios frontend |
