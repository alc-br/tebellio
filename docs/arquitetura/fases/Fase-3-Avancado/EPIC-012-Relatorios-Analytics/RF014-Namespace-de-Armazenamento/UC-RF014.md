# Casos de Uso - RF014

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF014 - Namespace de Armazenamento
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Gerar Path de Armazenamento | Sistema cria caminho estruturado |
| UC02 | Resolver Namespace | Sistema localiza documento por referencia |
| UC03 | Migrar Entre Namespaces | Sistema move documentos entre estruturas |
| UC04 | Validar Consistencia | Sistema verifica integridade da estrutura |

---

## UC01 - Gerar Path de Armazenamento

### Descricao
Sistema gera caminho de armazenamento unico e estruturado para cada documento.

### Atores
- Sistema (automatico)

### Pre-condicoes
- Documento em processo de upload
- Metadados de destino definidos

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Recebe documento para armazenamento |
| 2 | - | Identifica tenant |
| 3 | - | Identifica competencia |
| 4 | - | Identifica serie |
| 5 | - | Identifica livro e folha |
| 6 | - | Gera UUID do documento |
| 7 | - | Monta path estruturado |
| 8 | - | Registra referencia no banco |

### Estrutura de Namespace

```
+-------------------------------------------------------------------------+
| Hierarquia de Namespace                                                 |
+-------------------------------------------------------------------------+
|                                                                         |
| /{ambiente}/{tenant_id}/{competencia}/{serie}/{ano}/{livro}/{pagina}   |
|                                                                         |
| Exemplo Real:                                                           |
| /prod/                                                                  |
|   └── 550e8400-e29b-41d4-a716-446655440000/    (tenant_id)             |
|       └── NOTAS/                                (competencia)           |
|           └── ESCRITURAS/                       (serie)                 |
|               └── 2025/                         (ano)                   |
|                   └── 45/                       (livro)                 |
|                       └── 123/                  (folha)                 |
|                           ├── frente/                                   |
|                           │   ├── original.pdf                         |
|                           │   ├── ocr.json                             |
|                           │   └── thumbnail.jpg                        |
|                           └── verso/                                    |
|                               ├── original.pdf                         |
|                               ├── ocr.json                             |
|                               └── thumbnail.jpg                        |
|                                                                         |
+-------------------------------------------------------------------------+
```

### Modelo de Dados

```json
{
  "documento_id": "uuid",
  "namespace": {
    "ambiente": "prod",
    "tenant_id": "550e8400-e29b-41d4-a716-446655440000",
    "competencia": "NOTAS",
    "serie": "ESCRITURAS",
    "ano": 2025,
    "livro": 45,
    "folha": 123,
    "lado": "FRENTE"
  },
  "paths": {
    "base": "/prod/550e8400.../NOTAS/ESCRITURAS/2025/45/123/frente",
    "original": "/prod/.../original.pdf",
    "ocr": "/prod/.../ocr.json",
    "thumbnail": "/prod/.../thumbnail.jpg"
  },
  "storage_provider": "S3",
  "bucket": "ged-notarial-prod",
  "criado_em": "2025-11-30T10:00:00Z"
}
```

### Regras de Formacao

| Componente | Formato | Exemplo |
|------------|---------|---------|
| ambiente | string lowercase | prod, staging, dev |
| tenant_id | UUID | 550e8400-e29b-41d4... |
| competencia | UPPER_SNAKE | NOTAS, CIVIL, RTD |
| serie | UPPER_SNAKE | ESCRITURAS, NASCIMENTO |
| ano | YYYY | 2025 |
| livro | numero | 45 |
| folha | numero | 123 |
| lado | lowercase | frente, verso |

### Interface de Configuracao

```
+-------------------------------------------------------------------------+
| Configuracao de Namespace                                               |
+-------------------------------------------------------------------------+
|                                                                         |
| Prefixo de Ambiente: [prod____________]                                 |
|                                                                         |
| Estrutura de Path:                                                      |
| /{ambiente}/{tenant}/{competencia}/{serie}/{ano}/{livro}/{folha}       |
|                                                                         |
| Componentes:                                                            |
| +---------------------------------------------------------------------+ |
| | Componente   | Obrigatorio | Formato         | Posicao             | |
| |--------------|-------------|-----------------|---------------------| |
| | ambiente     | Sim         | string          | 1                   | |
| | tenant_id    | Sim         | UUID            | 2                   | |
| | competencia  | Sim         | UPPER_SNAKE     | 3                   | |
| | serie        | Sim         | UPPER_SNAKE     | 4                   | |
| | ano          | Sim         | YYYY            | 5                   | |
| | livro        | Sim         | numero          | 6                   | |
| | folha        | Sim         | numero          | 7                   | |
| | lado         | Sim         | frente/verso    | 8                   | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Exemplo de Path Gerado:                                                 |
| /prod/550e8400.../NOTAS/ESCRITURAS/2025/45/123/frente/original.pdf     |
|                                                                         |
|                                         [Cancelar]  [Salvar Configuracao]|
+-------------------------------------------------------------------------+
```

### Fluxos Alternativos

**FA01 - Documento sem Serie**
- **Condicao:** Competencia sem serie definida
- **Acao:** Sistema usa "DEFAULT" como serie

**FA02 - Livro Eterno**
- **Condicao:** Livro do tipo eterno (sem limite de folhas)
- **Acao:** Sistema usa particao por ano/mes

### Excecoes

**EX01 - Path Duplicado**
- **Condicao:** Documento ja existe naquele path
- **Acao:** Sistema rejeita e solicita revisao

### Pos-condicoes
- Path unico gerado
- Referencia registrada no banco
- Documento armazenado

### Regras de Negocio Aplicaveis
- RN-014.1: Path hierarquico por tenant/competencia/serie
- RN-014.2: Unicidade de path garantida

---

## UC02 - Resolver Namespace

### Descricao
Sistema localiza documento fisico a partir de referencia logica.

### Atores
- Sistema (interno)
- Usuario (busca)

### Pre-condicoes
- Referencia logica conhecida
- Documento existente

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Sistema recebe referencia | - |
| 2 | - | Identifica tipo de referencia |
| 3 | - | Consulta indice de namespace |
| 4 | - | Monta path completo |
| 5 | - | Verifica existencia no storage |
| 6 | - | Retorna URL de acesso |

### Tipos de Referencia

| Tipo | Formato | Exemplo |
|------|---------|---------|
| documento_id | UUID | 550e8400-e29b-41d4-a716-446655440000 |
| path_logico | string | NOTAS/ESCRITURAS/45/123/FRENTE |
| chave_integracao | string | ERP-2025-12345 |
| busca_metadados | query | livro=45&folha=123 |

### Resolucao de Referencia

```
+-------------------------------------------------------------------------+
| Resolucao de Namespace                                                  |
+-------------------------------------------------------------------------+
|                                                                         |
| Entrada:                                                                |
| +---------------------------------------------------------------------+ |
| | Tipo: path_logico                                                   | |
| | Valor: NOTAS/ESCRITURAS/45/123/FRENTE                              | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Processamento:                                                          |
| +---------------------------------------------------------------------+ |
| | 1. Parse do path logico                                             | |
| |    competencia = NOTAS                                              | |
| |    serie = ESCRITURAS                                               | |
| |    livro = 45                                                       | |
| |    folha = 123                                                      | |
| |    lado = FRENTE                                                    | |
| |                                                                     | |
| | 2. Consulta no indice                                               | |
| |    SELECT * FROM documentos                                         | |
| |    WHERE competencia = 'NOTAS'                                      | |
| |    AND serie = 'ESCRITURAS'                                         | |
| |    AND livro = 45                                                   | |
| |    AND folha = 123                                                  | |
| |    AND lado = 'FRENTE'                                              | |
| |                                                                     | |
| | 3. Documento encontrado: doc-uuid-123                               | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Saida:                                                                  |
| +---------------------------------------------------------------------+ |
| | documento_id: doc-uuid-123                                          | |
| | path_fisico: /prod/tenant-uuid/NOTAS/ESCRITURAS/2025/45/123/frente | |
| | url_acesso: https://s3.amazonaws.com/ged.../original.pdf            | |
| | status: ENCONTRADO                                                  | |
| +---------------------------------------------------------------------+ |
|                                                                         |
+-------------------------------------------------------------------------+
```

### Cache de Resolucao

```json
{
  "cache_config": {
    "provider": "Redis",
    "ttl_segundos": 3600,
    "max_entries": 100000,
    "key_pattern": "ns:{tenant}:{referencia_hash}"
  },
  "exemplo_entry": {
    "key": "ns:550e8400...:hash(NOTAS/ESCRITURAS/45/123/FRENTE)",
    "value": {
      "documento_id": "doc-uuid-123",
      "path_fisico": "/prod/...",
      "url_presigned": "https://...",
      "expires_at": "2025-11-30T11:00:00Z"
    }
  }
}
```

### Pos-condicoes
- Documento localizado
- URL de acesso gerada
- Cache atualizado

### Regras de Negocio Aplicaveis
- RN-014.3: Resolucao em tempo constante O(1)
- RN-014.4: Cache para referencias frequentes

---

## UC03 - Migrar Entre Namespaces

### Descricao
Sistema move documentos entre estruturas de namespace.

### Atores
- Administrador
- Sistema (automatico em reorganizacao)

### Pre-condicoes
- Documentos existentes
- Namespace destino valido

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Administrador define origem e destino | - |
| 2 | - | Valida namespace de destino |
| 3 | - | Verifica conflitos |
| 4 | - | Cria estrutura no destino |
| 5 | - | Copia arquivos |
| 6 | - | Atualiza referencias |
| 7 | - | Remove originais |
| 8 | - | Invalida cache |
| 9 | - | Registra migracao |

### Interface de Migracao

```
+-------------------------------------------------------------------------+
| Migracao de Namespace                                                   |
+-------------------------------------------------------------------------+
|                                                                         |
| Origem:                                                                 |
| +---------------------------------------------------------------------+ |
| | Namespace: /prod/tenant-uuid/NOTAS/DIVERSOS/2024/               | |
| | Documentos: 1.234                                                   | |
| | Tamanho: 2.5 GB                                                     | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Destino:                                                                |
| +---------------------------------------------------------------------+ |
| | Namespace: /prod/tenant-uuid/NOTAS/ESCRITURAS/2024/             | |
| | Operacao: MOVER (manter referencias)                                | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Opcoes:                                                                 |
| [x] Atualizar referencias no banco                                      |
| [x] Invalidar cache apos migracao                                      |
| [x] Manter copia por 30 dias (rollback)                                |
| [ ] Executar verificacao de integridade                                |
|                                                                         |
| Validacao Pre-Migracao:                                                 |
| +---------------------------------------------------------------------+ |
| | [OK] Namespace de destino valido                                    | |
| | [OK] Sem conflitos de path                                          | |
| | [OK] Espaco disponivel suficiente                                   | |
| | [OK] Permissoes adequadas                                           | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Impacto:                                                                |
| * 1.234 referencias de banco serao atualizadas                         |
| * 1.234 entradas de cache serao invalidadas                            |
| * Tempo estimado: ~15 minutos                                          |
|                                                                         |
|                                         [Cancelar]  [Iniciar Migracao]  |
+-------------------------------------------------------------------------+
```

### Progresso de Migracao

```
+-------------------------------------------------------------------------+
| Migracao em Andamento                                                   |
+-------------------------------------------------------------------------+
|                                                                         |
| Etapa 3 de 5: Copiando arquivos                                        |
|                                                                         |
| [================================>                        ] 56%        |
|                                                                         |
| Estatisticas:                                                           |
| +-------------------+-------------------+-------------------+           |
| | Arquivos          | Copiados          | Pendentes         |           |
| |      1.234        |        691        |        543        |           |
| +-------------------+-------------------+-------------------+           |
|                                                                         |
| Velocidade: 45 arquivos/min                                            |
| Tempo decorrido: 00:15:20                                               |
| Tempo restante: ~00:12:00                                               |
|                                                                         |
| Etapas:                                                                 |
| [OK] 1. Validacao                                                      |
| [OK] 2. Criacao de estrutura                                           |
| [>>] 3. Copia de arquivos (em andamento)                               |
| [--] 4. Atualizacao de referencias                                     |
| [--] 5. Limpeza e finalizacao                                          |
|                                                                         |
|                                                              [Cancelar] |
+-------------------------------------------------------------------------+
```

### Fluxos Alternativos

**FA01 - Migracao Parcial**
- **Condicao:** Apenas alguns documentos selecionados
- **Acao:** Sistema migra subset especifico

**FA02 - Rollback**
- **Condicao:** Erro durante migracao
- **Acao:** Sistema restaura estado original

### Pos-condicoes
- Documentos no novo namespace
- Referencias atualizadas
- Cache invalidado
- Audit log registrado

### Regras de Negocio Aplicaveis
- RN-014.5: Migracao atomica (tudo ou nada)
- RN-014.6: Copia de seguranca antes de migracao

---

## UC04 - Validar Consistencia

### Descricao
Sistema verifica integridade entre referencias logicas e arquivos fisicos.

### Atores
- Sistema (job agendado)
- Administrador (manual)

### Pre-condicoes
- Namespace configurado
- Documentos armazenados

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Sistema inicia validacao | - |
| 2 | - | Lista referencias no banco |
| 3 | - | Verifica existencia de arquivos |
| 4 | - | Detecta orfaos no storage |
| 5 | - | Identifica referencias quebradas |
| 6 | - | Gera relatorio de inconsistencias |
| 7 | - | Sugere acoes corretivas |

### Tipos de Inconsistencia

| Tipo | Descricao | Severidade |
|------|-----------|------------|
| ORFAO | Arquivo existe mas sem referencia no banco | MEDIA |
| QUEBRADO | Referencia no banco mas arquivo ausente | CRITICA |
| DUPLICADO | Mesmo arquivo em multiplos paths | BAIXA |
| PATH_INVALIDO | Path nao segue padrao de namespace | MEDIA |

### Relatorio de Consistencia

```
+-------------------------------------------------------------------------+
| Relatorio de Consistencia de Namespace                                  |
+-------------------------------------------------------------------------+
|                                                                         |
| Periodo de Analise: 30/11/2025                                         |
| Tenant: 1o Tabelionato de Notas de Sao Paulo                           |
|                                                                         |
| Resumo:                                                                 |
| +-------------------+-------------------+-------------------+           |
| | Total Referencias | Arquivos Storage  | Status            |           |
| |     45.230        |     45.235        |  ! Atencao        |           |
| +-------------------+-------------------+-------------------+           |
|                                                                         |
| Inconsistencias Detectadas:                                             |
| +---------------------------------------------------------------------+ |
| | Tipo          | Qtd | Severidade | Acao Sugerida                    | |
| |---------------|-----|------------|----------------------------------| |
| | Orfaos        | 5   | Media      | Verificar e vincular ou remover  | |
| | Quebrados     | 0   | Critica    | -                                | |
| | Duplicados    | 2   | Baixa      | Remover duplicatas               | |
| | Path Invalido | 0   | Media      | -                                | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Detalhamento - Arquivos Orfaos:                                        |
| +---------------------------------------------------------------------+ |
| | Path                                              | Tamanho | Acao   | |
| |-------------------------------------------------|---------|--------| |
| | /prod/.../NOTAS/temp_upload_001.pdf              | 2.3 MB  | [!]    | |
| | /prod/.../NOTAS/temp_upload_002.pdf              | 1.8 MB  | [!]    | |
| | /prod/.../CIVIL/backup_old_123.pdf               | 5.1 MB  | [!]    | |
| | /prod/.../RTD/test_file.pdf                      | 0.5 MB  | [!]    | |
| | /prod/.../PROTESTO/migrated_copy.pdf             | 3.2 MB  | [!]    | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| Recomendacoes:                                                          |
| 1. Revisar arquivos orfaos e decidir acao                              |
| 2. Agendar limpeza de temporarios apos 30 dias                         |
| 3. Monitorar uploads incompletos                                        |
|                                                                         |
|                   [Exportar CSV]  [Executar Limpeza]  [Fechar]         |
+-------------------------------------------------------------------------+
```

### Pos-condicoes
- Inconsistencias identificadas
- Relatorio gerado
- Acoes sugeridas

### Regras de Negocio Aplicaveis
- RN-014.7: Validacao semanal de consistencia
- RN-014.8: Alerta para referencias quebradas

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-014.1, RN-014.2 | RF001, RF002 | CN01-CN12 |
| UC02 | RN-014.3, RN-014.4 | UC01 | CN13-CN22 |
| UC03 | RN-014.5, RN-014.6 | UC01 | CN23-CN35 |
| UC04 | RN-014.7, RN-014.8 | UC01 | CN36-CN45 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
