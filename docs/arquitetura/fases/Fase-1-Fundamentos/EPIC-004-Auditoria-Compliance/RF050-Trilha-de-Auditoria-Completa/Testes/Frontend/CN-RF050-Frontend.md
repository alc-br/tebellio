# Cenários de Teste - RF050 Frontend

**Versão:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF050 - Trilha de Auditoria Completa
**Categoria:** Frontend Component Tests
**Status:** Em Desenvolvimento

---

## Índice de Cenários

| ID | Cenário | Prioridade | Complexidade |
|----|---------|------------|--------------|
| CN-FE-001 | Exibir lista de logs de auditoria | Alta | Baixa |
| CN-FE-002 | Filtrar logs por período | Alta | Média |
| CN-FE-003 | Filtrar logs por usuário | Média | Baixa |
| CN-FE-004 | Filtrar logs por ação | Média | Baixa |
| CN-FE-005 | Filtrar logs por status | Média | Baixa |
| CN-FE-006 | Combinar múltiplos filtros | Alta | Média |
| CN-FE-007 | Paginar lista de logs | Alta | Baixa |
| CN-FE-008 | Ordenar logs por coluna | Média | Baixa |
| CN-FE-009 | Exibir detalhes de um log | Alta | Média |
| CN-FE-010 | Exibir diff de alterações | Alta | Alta |
| CN-FE-011 | Visualizar timeline de recurso | Alta | Alta |
| CN-FE-012 | Exibir ícones por tipo de ação | Média | Baixa |
| CN-FE-013 | Colorir logs por status | Média | Baixa |
| CN-FE-014 | Formatar timestamps localmente | Alta | Média |
| CN-FE-015 | Exibir informações do usuário | Média | Baixa |
| CN-FE-016 | Mostrar IP e localização | Média | Média |
| CN-FE-017 | Exportar logs para CSV | Média | Média |
| CN-FE-018 | Exportar logs para PDF | Baixa | Alta |
| CN-FE-019 | Buscar em texto livre | Média | Média |
| CN-FE-020 | Loading states durante fetch | Alta | Baixa |
| CN-FE-021 | Tratamento de erros de API | Alta | Média |
| CN-FE-022 | Mensagens de lista vazia | Média | Baixa |
| CN-FE-023 | Responsividade em mobile | Alta | Média |
| CN-FE-024 | Acessibilidade (WCAG 2.1) | Alta | Alta |
| CN-FE-025 | Testes de componentes isolados | Alta | Média |

---

## CN-FE-001: Exibir Lista de Logs de Auditoria

### Descrição
Verificar que o componente exibe corretamente a lista de logs de auditoria com todas as informações relevantes.

### Pré-condições
- Usuário autenticado com permissão de leitura
- Logs de auditoria disponíveis

### Mockado da API
```typescript
GET /api/audit-logs?limit=20&offset=0

Response 200:
{
  "data": [
    {
      "id": "550e8400-e29b-41d4-a716-446655440001",
      "timestamp": "2025-12-01T10:00:00Z",
      "user": {
        "id": "789e4567-e89b-12d3-a456-426614174111",
        "name": "João Silva",
        "email": "joao@example.com"
      },
      "action": "CREATE",
      "resource_type": "livro",
      "resource_id": "550e8400-e29b-41d4-a716-446655440000",
      "status": "SUCCESS",
      "ip_address": "192.168.1.100"
    },
    {
      "id": "550e8400-e29b-41d4-a716-446655440002",
      "timestamp": "2025-12-01T11:00:00Z",
      "user": {
        "id": "789e4567-e89b-12d3-a456-426614174111",
        "name": "João Silva",
        "email": "joao@example.com"
      },
      "action": "UPDATE",
      "resource_type": "livro",
      "resource_id": "550e8400-e29b-41d4-a716-446655440000",
      "status": "SUCCESS",
      "ip_address": "192.168.1.100"
    }
  ],
  "pagination": {
    "total": 150,
    "limit": 20,
    "offset": 0,
    "pages": 8
  }
}
```

### Elementos Visuais Esperados
- Tabela com colunas: Data/Hora, Usuário, Ação, Recurso, Status, IP
- Badge de status colorido (SUCCESS = verde, ERROR = vermelho, DENIED = amarelo)
- Ícone representando tipo de ação
- Timestamp formatado no timezone local
- Nome do usuário clicável (link para perfil)

### Critérios de Aceite
- [ ] Lista renderizada corretamente
- [ ] 20 itens por página
- [ ] Informações de paginação exibidas
- [ ] Loading state enquanto carrega
- [ ] Timestamps em formato legível (DD/MM/YYYY HH:mm:ss)

---

## CN-FE-002: Filtrar Logs por Período

### Descrição
Verificar que o usuário pode filtrar logs por intervalo de datas.

### Componente
```tsx
<AuditLogFilters>
  <DateRangePicker
    startDate={startDate}
    endDate={endDate}
    onChange={handleDateChange}
  />
</AuditLogFilters>
```

### Interações
1. Usuário clica no campo de data inicial
2. Seleciona "01/11/2025"
3. Clica no campo de data final
4. Seleciona "30/11/2025"
5. Clica em "Aplicar Filtros"

### Comportamento Esperado
```typescript
// Query atualizada
GET /api/audit-logs?start_date=2025-11-01&end_date=2025-11-30&limit=20&offset=0
```

### Validações
- Data inicial não pode ser maior que data final
- Período máximo de 90 dias
- Datas futuras desabilitadas
- Mensagem de erro se período inválido

### Critérios de Aceite
- [ ] Date picker funciona corretamente
- [ ] Validações aplicadas
- [ ] Query string atualizada
- [ ] Lista recarregada com filtro aplicado
- [ ] Badge visual mostrando filtro ativo

---

## CN-FE-003: Filtrar Logs por Usuário

### Descrição
Verificar filtro de logs por usuário específico.

### Componente
```tsx
<UserSelect
  value={selectedUser}
  onChange={handleUserChange}
  options={users}
/>
```

### Interações
1. Usuário clica no select de usuário
2. Começa a digitar "João"
3. Lista filtra opções
4. Seleciona "João Silva"
5. Lista de logs atualiza

### Query Gerada
```
GET /api/audit-logs?user_id=789e4567-e89b-12d3-a456-426614174111
```

### Critérios de Aceite
- [ ] Autocomplete funciona
- [ ] Busca case-insensitive
- [ ] Foto do usuário exibida
- [ ] Filtro aplicado corretamente
- [ ] Badge "Usuário: João Silva" exibido

---

## CN-FE-004: Filtrar Logs por Ação

### Descrição
Verificar filtro por tipo de ação (CREATE, UPDATE, DELETE, etc).

### Componente
```tsx
<ActionFilter
  selected={selectedActions}
  onChange={handleActionChange}
  options={['CREATE', 'READ', 'UPDATE', 'DELETE', 'LOGIN', 'LOGOUT']}
/>
```

### Interações
1. Usuário abre dropdown de ações
2. Seleciona "CREATE"
3. Seleciona "DELETE"
4. Clica fora para fechar
5. Lista filtra para mostrar apenas CREATE e DELETE

### Query Gerada
```
GET /api/audit-logs?actions=CREATE,DELETE
```

### Critérios de Aceite
- [ ] Múltiplas ações selecionáveis
- [ ] Ícone visual para cada ação
- [ ] Contador de ações selecionadas
- [ ] Botão "Limpar" para resetar

---

## CN-FE-005: Filtrar Logs por Status

### Descrição
Verificar filtro por status (SUCCESS, ERROR, DENIED).

### Componente
```tsx
<StatusFilter
  selected={selectedStatuses}
  onChange={handleStatusChange}
/>
```

### Estados Visuais
- SUCCESS: Badge verde com ícone ✓
- ERROR: Badge vermelho com ícone ✗
- DENIED: Badge amarelo com ícone ⚠

### Critérios de Aceite
- [ ] Toggle buttons para cada status
- [ ] Cores adequadas
- [ ] Múltiplos status selecionáveis
- [ ] Filtro aplicado corretamente

---

## CN-FE-009: Exibir Detalhes de um Log

### Descrição
Verificar que ao clicar em um log, um modal/drawer exibe todos os detalhes.

### Interação
1. Usuário clica em uma linha da tabela
2. Drawer slide da direita
3. Exibe informações completas do log

### Conteúdo do Drawer

#### Seção: Informações Gerais
- ID do Log
- Data/Hora (com precisão de milissegundos)
- Status (badge colorido)
- Duração (se disponível)

#### Seção: Usuário
- Nome completo
- Email
- Foto
- Role/Perfil

#### Seção: Ação
- Tipo de ação (com ícone)
- Recurso afetado (tipo + ID)
- Link para o recurso (se disponível)

#### Seção: Contexto Técnico
- IP Address
- User Agent (parseado: "Chrome 120 no Windows 10")
- Request ID
- Session ID

#### Seção: Alterações (se UPDATE)
```tsx
<DiffViewer
  oldValues={log.old_values}
  newValues={log.new_values}
  splitView={false}
/>
```

#### Seção: Integridade
- Hash do log
- Previous hash
- Status de verificação: ✓ Íntegro

### Critérios de Aceite
- [ ] Drawer abre suavemente
- [ ] Todas as informações exibidas
- [ ] Diff legível e colorido
- [ ] Botão "Fechar" funciona
- [ ] ESC fecha o drawer
- [ ] Click fora fecha o drawer

---

## CN-FE-010: Exibir Diff de Alterações

### Descrição
Verificar visualização de diferenças entre old_values e new_values.

### Dados de Teste
```json
{
  "old_values": {
    "nome": "Livro de Notas 1",
    "status": "ABERTO",
    "folhas_usadas": 50
  },
  "new_values": {
    "nome": "Livro de Notas 001",
    "status": "ENCERRADO",
    "folhas_usadas": 100
  }
}
```

### Visualização Esperada

```
┌─────────────────┬───────────────────────┬────────────────────────┐
│ Campo           │ Valor Anterior        │ Valor Novo             │
├─────────────────┼───────────────────────┼────────────────────────┤
│ nome            │ Livro de Notas 1      │ Livro de Notas 001     │
│                 │ (fundo vermelho claro)│ (fundo verde claro)    │
├─────────────────┼───────────────────────┼────────────────────────┤
│ status          │ ABERTO                │ ENCERRADO              │
│                 │ (fundo vermelho claro)│ (fundo verde claro)    │
├─────────────────┼───────────────────────┼────────────────────────┤
│ folhas_usadas   │ 50                    │ 100                    │
│                 │ (fundo vermelho claro)│ (fundo verde claro)    │
└─────────────────┴───────────────────────┴────────────────────────┘
```

### Funcionalidades
- Highlight de caracteres diferentes (word-level diff)
- Cores: vermelho para removido, verde para adicionado
- Opção de visualização: lado a lado ou unificada
- Campos não alterados: exibidos em cinza ou ocultados

### Critérios de Aceite
- [ ] Diff visualmente claro
- [ ] Cores contrastantes (acessibilidade)
- [ ] Tipos de dados preservados (número não vira string)
- [ ] JSON formatado se valor for objeto

---

## CN-FE-011: Visualizar Timeline de Recurso

### Descrição
Verificar componente de timeline que mostra histórico completo de um recurso.

### Rota
```
/audit/resource/livro/550e8400-e29b-41d4-a716-446655440000
```

### Layout da Timeline

```
Livro: Livro de Notas 001
ID: 550e8400-e29b-41d4-a716-446655440000

Timeline:

● 01/12/2025 09:00  [ENCERRADO]
│ João Silva atualizou o status
│ ABERTO → ENCERRADO
│

● 15/06/2025 14:30  [ATUALIZADO]
│ Maria Santos renomeou
│ "Livro de Notas 1" → "Livro de Notas 001"
│

● 01/01/2025 10:00  [CRIADO]
│ João Silva criou o livro
│ Nome: "Livro de Notas 1"
│ Status: ABERTO
```

### Componente
```tsx
<ResourceTimeline
  resourceType="livro"
  resourceId="550e8400-e29b-41d4-a716-446655440000"
/>
```

### Elementos Visuais
- Linha vertical conectando eventos
- Círculos coloridos por tipo de evento
- Data/hora formatada
- Nome do usuário com foto pequena
- Resumo da alteração
- Botão "Ver detalhes" para cada evento
- Estado atual destacado no topo

### Critérios de Aceite
- [ ] Timeline em ordem cronológica descendente
- [ ] Ícones adequados por tipo de evento
- [ ] Cores consistentes
- [ ] Loading skeleton enquanto carrega
- [ ] Scroll infinito se muitos eventos
- [ ] Indicador de "primeiro registro"

---

## CN-FE-012: Exibir Ícones por Tipo de Ação

### Descrição
Verificar que cada tipo de ação tem um ícone visual consistente.

### Mapeamento de Ícones

| Ação | Ícone | Cor |
|------|-------|-----|
| CREATE | ➕ Plus Circle | Verde |
| READ | 👁 Eye | Azul |
| UPDATE | ✏️ Edit | Amarelo |
| DELETE | 🗑 Trash | Vermelho |
| LOGIN | 🔓 Login | Verde |
| LOGOUT | 🔒 Logout | Cinza |
| LOGIN_FAILED | ⚠️ Alert | Vermelho |
| ACCESS_DENIED | 🚫 Block | Vermelho |
| CONFIG_CHANGE | ⚙️ Settings | Laranja |
| BACKUP | 💾 Save | Azul |

### Componente
```tsx
<ActionIcon action="CREATE" size="md" />
// Renderiza: <PlusCircleIcon className="text-green-600" />
```

### Critérios de Aceite
- [ ] Todos os tipos de ação mapeados
- [ ] Ícones da biblioteca Heroicons
- [ ] Cores semânticas
- [ ] Tamanhos consistentes (sm, md, lg)
- [ ] Tooltip com nome da ação ao hover

---

## CN-FE-013: Colorir Logs por Status

### Descrição
Verificar que logs têm indicação visual de status.

### Esquema de Cores

#### SUCCESS
- Badge: `bg-green-100 text-green-800`
- Borda da linha: `border-l-4 border-green-500`

#### ERROR
- Badge: `bg-red-100 text-red-800`
- Borda da linha: `border-l-4 border-red-500`

#### DENIED
- Badge: `bg-yellow-100 text-yellow-800`
- Borda da linha: `border-l-4 border-yellow-500`

### Acessibilidade
- Não depender apenas de cor (usar ícones também)
- Contraste WCAG AAA
- Texto legível

### Critérios de Aceite
- [ ] Cores semânticas consistentes
- [ ] Modo escuro suportado
- [ ] Acessível para daltônicos
- [ ] Ícones complementam cores

---

## CN-FE-014: Formatar Timestamps Localmente

### Descrição
Verificar que timestamps UTC são convertidos para timezone local do usuário.

### Entrada (API)
```json
{
  "timestamp": "2025-12-01T14:30:00.000Z"
}
```

### Saída (UI) - Timezone: America/Sao_Paulo (UTC-3)

**Formato Longo:**
```
01 de Dezembro de 2025 às 11:30:45
```

**Formato Curto:**
```
01/12/2025 11:30
```

**Formato Relativo (se < 24h):**
```
3 horas atrás
```

### Biblioteca
```tsx
import { formatDistanceToNow, format } from 'date-fns';
import { ptBR } from 'date-fns/locale';

<FormattedDate
  date={log.timestamp}
  format="relative" // ou "short", "long"
/>
```

### Critérios de Aceite
- [ ] Timezone detectado automaticamente
- [ ] Formato pt-BR
- [ ] Tooltip mostra timestamp exato ao hover
- [ ] Atualiza automaticamente (timestamps relativos)

---

## CN-FE-016: Mostrar IP e Localização

### Descrição
Verificar exibição de informações de IP e geolocalização.

### Dados de Entrada
```json
{
  "ip_address": "203.0.113.42",
  "location": {
    "country": "BR",
    "region": "SP",
    "city": "São Paulo"
  }
}
```

### Visualização

```
IP: 203.0.113.42
📍 São Paulo, SP - Brasil
```

### Componente
```tsx
<IPLocation
  ip={log.ip_address}
  location={log.location}
/>
```

### Funcionalidades Extras
- Clicar no IP abre mapa
- Flag do país exibida
- Tooltip com informações técnicas (ISP, ASN)

### Critérios de Aceite
- [ ] IP formatado corretamente
- [ ] Localização legível
- [ ] Flag do país
- [ ] Fallback se localização indisponível

---

## CN-FE-017: Exportar Logs para CSV

### Descrição
Verificar que usuário pode exportar logs filtrados para CSV.

### Interação
1. Usuário aplica filtros desejados
2. Clica em "Exportar" > "CSV"
3. Loading spinner aparece
4. Download inicia automaticamente

### Formato CSV
```csv
"ID","Data/Hora","Usuário","Email","Ação","Recurso","Status","IP"
"550e8400-e29b-41d4-a716-446655440001","01/12/2025 10:00:00","João Silva","joao@example.com","CREATE","livro","SUCCESS","192.168.1.100"
"550e8400-e29b-41d4-a716-446655440002","01/12/2025 11:00:00","João Silva","joao@example.com","UPDATE","livro","SUCCESS","192.168.1.100"
```

### Limitações
- Máximo 10.000 registros por exportação
- Colunas configuráveis (usuário escolhe quais incluir)

### Critérios de Aceite
- [ ] CSV válido gerado
- [ ] Encoding UTF-8 with BOM (Excel compatível)
- [ ] Nome do arquivo: `audit-logs-YYYY-MM-DD-HHmmss.csv`
- [ ] Loading state durante geração
- [ ] Mensagem de sucesso após download

---

## CN-FE-020: Loading States Durante Fetch

### Descrição
Verificar estados de loading apropriados enquanto dados são carregados.

### Estados

#### 1. Skeleton Loading (primeira carga)
```tsx
<Table>
  <tbody>
    {[1, 2, 3, 4, 5].map(i => (
      <tr key={i}>
        <td><Skeleton width="150px" /></td>
        <td><Skeleton width="100px" /></td>
        <td><Skeleton width="80px" /></td>
        <td><Skeleton width="120px" /></td>
      </tr>
    ))}
  </tbody>
</Table>
```

#### 2. Spinner Overlay (recarregamento)
```tsx
<div className="relative">
  <Table data={logs} />
  {isRefetching && (
    <div className="absolute inset-0 bg-white/50 flex items-center justify-center">
      <Spinner />
    </div>
  )}
</div>
```

#### 3. Progress Bar (exportação)
```tsx
<ProgressBar
  value={exportProgress}
  max={100}
  label={`Exportando... ${exportProgress}%`}
/>
```

### Critérios de Aceite
- [ ] Skeleton na primeira carga
- [ ] Spinner em recarregamentos
- [ ] Sem "flash" de conteúdo
- [ ] Estados acessíveis (aria-busy)
- [ ] Timeout de 30s com mensagem de erro

---

## CN-FE-021: Tratamento de Erros de API

### Descrição
Verificar que erros da API são tratados e exibidos adequadamente.

### Cenários de Erro

#### 1. Erro 401 (Não Autorizado)
```tsx
<Alert severity="error">
  Sessão expirada. Por favor, faça login novamente.
  <Button onClick={redirectToLogin}>Ir para Login</Button>
</Alert>
```

#### 2. Erro 403 (Sem Permissão)
```tsx
<EmptyState
  icon={<LockIcon />}
  title="Acesso negado"
  description="Você não tem permissão para visualizar logs de auditoria."
/>
```

#### 3. Erro 500 (Erro do Servidor)
```tsx
<Alert severity="error">
  Erro ao carregar logs. Tente novamente em alguns instantes.
  <Button onClick={retry}>Tentar Novamente</Button>
</Alert>
```

#### 4. Erro de Rede
```tsx
<Alert severity="warning">
  Sem conexão com a internet. Verifique sua conexão.
</Alert>
```

### Critérios de Aceite
- [ ] Mensagens claras e amigáveis
- [ ] Botões de ação apropriados
- [ ] Erros não quebram a aplicação
- [ ] Logs de erro no console (dev mode)
- [ ] Sentry/tracking de erros (prod)

---

## CN-FE-023: Responsividade em Mobile

### Descrição
Verificar que interface funciona bem em dispositivos móveis.

### Breakpoints

#### Desktop (>= 1024px)
- Tabela completa com todas as colunas
- Sidebar de filtros visível

#### Tablet (768px - 1023px)
- Tabela com colunas principais
- Colunas secundárias ocultáveis
- Filtros em dropdown

#### Mobile (< 768px)
- Cards ao invés de tabela
- Filtros em bottom sheet
- Ações em menu hambúrguer

### Layout Mobile
```tsx
<Card>
  <CardHeader>
    <ActionBadge action="CREATE" />
    <StatusBadge status="SUCCESS" />
  </CardHeader>
  <CardBody>
    <div className="flex items-center gap-2 mb-2">
      <UserAvatar user={log.user} size="sm" />
      <span className="font-medium">{log.user.name}</span>
    </div>
    <div className="text-sm text-gray-600">
      {log.resource_type} • {formatRelativeTime(log.timestamp)}
    </div>
  </CardBody>
  <CardActions>
    <Button size="sm" onClick={openDetails}>
      Ver Detalhes
    </Button>
  </CardActions>
</Card>
```

### Critérios de Aceite
- [ ] Legível em telas pequenas
- [ ] Touch targets >= 44px
- [ ] Scroll horizontal evitado
- [ ] Filtros acessíveis
- [ ] Performance mantida

---

## CN-FE-024: Acessibilidade (WCAG 2.1)

### Descrição
Verificar conformidade com WCAG 2.1 Nível AA.

### Checklist

#### Navegação por Teclado
- [ ] Tab navega entre elementos focáveis
- [ ] Shift+Tab volta
- [ ] Enter abre detalhes de log
- [ ] Escape fecha modais/drawers
- [ ] Foco visível em todos os elementos

#### Leitores de Tela
- [ ] Tabela tem `<caption>`
- [ ] Headers com `scope` apropriado
- [ ] Botões com `aria-label` descritivo
- [ ] Loading states com `aria-busy="true"`
- [ ] Alertas com `role="alert"`

#### Contraste de Cores
- [ ] Texto tem contraste >= 4.5:1
- [ ] Texto grande >= 3:1
- [ ] Ícones não dependem apenas de cor

#### Semântica HTML
- [ ] Headings hierárquicos (h1, h2, h3)
- [ ] Landmarks (main, nav, aside)
- [ ] Listas usam `<ul>` ou `<ol>`
- [ ] Botões são `<button>`, não `<div>`

### Ferramentas de Teste
- axe DevTools
- WAVE
- Lighthouse
- Teclado apenas (sem mouse)
- NVDA/JAWS screen readers

### Critérios de Aceite
- [ ] 0 erros no axe DevTools
- [ ] Score Lighthouse >= 90
- [ ] Navegação completa por teclado
- [ ] Testado com leitor de tela

---

## Resumo de Prioridades

| Prioridade | Cenários | Sprint |
|------------|----------|--------|
| Alta | CN-FE-001, 002, 006, 007, 009, 010, 011, 014, 020, 021, 023, 024 | 1-2 |
| Média | CN-FE-003, 004, 005, 008, 012, 013, 015, 016, 017, 019, 022, 025 | 2-3 |
| Baixa | CN-FE-018 | 3 |

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Sistema | Criação inicial |
