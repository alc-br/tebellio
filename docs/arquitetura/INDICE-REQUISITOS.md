# ÍNDICE DE REQUISITOS FUNCIONAIS
## GED Notarial SaaS - Referência Rápida

**Total de RFs:** 64+
**Total de Épicos:** 12
**Total de Fases:** 3

---

## FASE 1 - FUNDAMENTOS

### EPIC-001: Infraestrutura Multi-Tenant
- **RF-001** - Isolamento de Tenant [CRÍTICA]
- **RF-006** - Cadastro de Tenant [CRÍTICA]
- **RF-007** - Suspensão de Tenant [ALTA]

### EPIC-002: Gestão de Usuários e Autenticação
- **RF-003** - Controle de Acesso Granular (RBAC) [CRÍTICA]

### EPIC-003: Gestão de Competências e Séries
- **RF-002** - Gestão de Competências [CRÍTICA]
- **RF-004** - Configuração de Numeração [ALTA]
- **RF-005** - Gestão de Séries (Acervos) [CRÍTICA]

### EPIC-004: Auditoria e Compliance
- **RF-050** - Trilha de Auditoria Completa [CRÍTICA]
- **RF-051** - Consulta de Logs [ALTA]
- **RF-052** - Relatórios de Atividade [MÉDIA]
- **RF-053** - Detecção de Anomalias [MÉDIA]

**Total Fase 1:** 11 RFs

---

## FASE 2 - CORE DO SISTEMA

### EPIC-005: Gestão de Livros
- **RF-060** - Cadastro de Tipo de Livro [ALTA]
- **RF-061** - Abertura de Livro [CRÍTICA]
- **RF-062** - Termo de Abertura [ALTA]
- **RF-063** - Fechamento de Livro [ALTA]
- **RF-064** - Termo de Encerramento [ALTA]
- **RF-065** - Livro Eterno (Digital) [MÉDIA]
- **RF-066** - Controle de Folhas Disponíveis [ALTA]
- **RF-070** - Abertura com Série [CRÍTICA]
- **RF-072** - Validação de Paginação [CRÍTICA]
- **RF-078** - Chave de Vinculação (IntegrationHash) [ALTA]

### EPIC-006: Captura e Upload de Documentos
- **RF-010** - Tipologia Documental [ALTA]
- **RF-011** - Upload de Arquivo Individual [CRÍTICA]
- **RF-012** - Migração de Acervo Legado [ALTA]
- **RF-013** - Validação de Integridade [CRÍTICA]
- **RF-014** - Namespace de Armazenamento [CRÍTICA]
- **RF-015** - Digitalização em Massa (Bulk Scan) [ALTA]
- **RF-016** - Controle de Paginação (Frente/Verso) [CRÍTICA]
- **RF-017** - Reposicionamento de Página [BAIXA]
- **RF-018** - Exclusão Lógica de Página [MÉDIA]

### EPIC-007: Processamento OCR e Indexação
- **RF-020** - OCR Automático na Ingestão [ALTA]
- **RF-021** - Indexação com Metadados [ALTA]
- **RF-022** - Campos Dinâmicos por Competência [MÉDIA]
- **RF-023** - Sugestão Inteligente (IA) [BAIXA]
- **RF-024** - Mesa de Indexação Inteligente [ALTA]
- **RF-025** - OCR Sob Demanda (Retroativo) [MÉDIA]
- **RF-026** - Conversão para PDF Pesquisável [MÉDIA]

### EPIC-008: Busca e Recuperação
- **RF-030** - Busca Unificada (Google-like) [CRÍTICA]
- **RF-031** - Filtros Avançados [ALTA]
- **RF-032** - Busca por Intervalo de Páginas [ALTA]
- **RF-033** - Visualização de Documento [CRÍTICA]
- **RF-034** - Exportação de Resultados [MÉDIA]

**Total Fase 2:** 31 RFs

---

## FASE 3 - FUNCIONALIDADES AVANÇADAS

### EPIC-009: Assinatura Digital
- **RF-040** - Armazenamento WORM [CRÍTICA]
- **RF-041** - Criptografia em Repouso [CRÍTICA]
- **RF-042** - Criptografia em Trânsito [CRÍTICA]
- **RF-043** - Assinatura Digital ICP-Brasil [ALTA]
- **RF-044** - Assinatura em Lote (Batch) [ALTA]
- **RF-045** - Granularidade de Assinatura [MÉDIA]
- **RF-046** - Verificação de Assinatura [ALTA]
- **RF-047** - Gestão de Certificados [ALTA]

### EPIC-010: API de Integração com ERPs
- **RF-090** - Autenticação de API [CRÍTICA]
- **RF-091** - Endpoint: CreateBook [ALTA]
- **RF-092** - Endpoint: UploadPage [ALTA]
- **RF-093** - Endpoint: GetPagesByRange (Smart Retrieval) [ALTA]
- **RF-094** - Endpoint: GetSinglePage [MÉDIA]
- **RF-095** - Endpoint: SearchDocuments [ALTA]
- **RF-096** - Endpoint: GetBookInfo [MÉDIA]
- **RF-097** - Webhook de Eventos [MÉDIA]

### EPIC-011: Correição Online
- **RF-080** - Portal do Juiz Corregedor [ALTA]
- **RF-081** - Geração de Link de Correição [ALTA]
- **RF-082** - Visualizador Flipbook [ALTA]
- **RF-083** - Anotações do Corregedor [MÉDIA]
- **RF-084** - Relatório de Correição [MÉDIA]

### EPIC-012: Relatórios e Analytics
- RFs complementares distribuídos nas fases anteriores
- Dashboards e métricas consolidadas

**Total Fase 3:** 21 RFs

---

## LEGENDA DE PRIORIDADES

- **[CRÍTICA]** - Essencial para operação básica do sistema (MVP)
- **[ALTA]** - Importante para funcionalidade completa
- **[MÉDIA]** - Melhoria significativa, não bloqueante
- **[BAIXA]** - Nice to have, pode ser implementado depois

---

## ORDEM RECOMENDADA DE IMPLEMENTAÇÃO

### Sprint 1-4 (MVP Básico)
1. RF-001, RF-006 (Multi-tenant)
2. RF-003 (RBAC)
3. RF-002, RF-005 (Competências)
4. RF-061, RF-070 (Livros básicos)

### Sprint 5-8 (Captura)
5. RF-011, RF-014, RF-016 (Upload básico)
6. RF-013 (Integridade)
7. RF-015 (Bulk scan)

### Sprint 9-12 (Busca)
8. RF-030, RF-033 (Busca básica)
9. RF-031, RF-032 (Filtros)

### Sprint 13+ (Avançado)
10. RF-050, RF-051 (Auditoria)
11. RF-020, RF-021 (OCR)
12. RF-043, RF-044 (Assinatura)
13. RF-090-097 (APIs)

---

## LOCALIZAÇÃO DOS ARQUIVOS

```
/Users/alc/Documents/Projetos/GED/docs/arquitetura/fases/
├── Fase-1-Fundamentos/
│   ├── EPIC-001-Infraestrutura-MultiTenant/
│   ├── EPIC-002-Gestao-Usuarios-Autenticacao/
│   ├── EPIC-003-Gestao-Competencias-Series/
│   └── EPIC-004-Auditoria-Compliance/
│
├── Fase-2-Core/
│   ├── EPIC-005-Gestao-Livros/
│   ├── EPIC-006-Captura-Upload-Documentos/
│   ├── EPIC-007-Processamento-OCR-Indexacao/
│   └── EPIC-008-Busca-Recuperacao/
│
└── Fase-3-Avancado/
    ├── EPIC-009-Assinatura-Digital/
    ├── EPIC-010-API-Integracao-ERPs/
    ├── EPIC-011-Correicao-Online/
    └── EPIC-012-Relatorios-Analytics/
```

---

## REFERÊNCIAS

- **Documento Principal:** Especificação Funcional GED Notarial v3.0
- **Índice Master:** /Users/alc/Documents/Projetos/GED/docs/arquitetura/fases/README.md
- **Relatório Completo:** /Users/alc/Documents/Projetos/GED/docs/arquitetura/RELATORIO-ESTRUTURA-REQUISITOS.md

---

**Última Atualização:** 2025-11-30
**Responsável:** Agente Architect
