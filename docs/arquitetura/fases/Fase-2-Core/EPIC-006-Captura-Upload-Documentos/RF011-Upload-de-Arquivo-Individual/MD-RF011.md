# Modelo de Dados - RF011

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF011 - Upload de Arquivo Individual
**Banco de Dados:** PostgreSQL

---

## 1. Diagrama de Entidades

```
┌─────────────────┐       ┌─────────────────────┐       ┌──────────────────────┐
│    tenants      │       │     documentos      │       │   arquivos_upload    │
├─────────────────┤       ├─────────────────────┤       ├──────────────────────┤
│ id (PK)         │──┐    │ id (PK)             │──┐    │ id (PK)              │
│ nome            │  │    │ tenant_id (FK)      │  │    │ tenant_id (FK)       │──┐
│ ...             │  └───>│ ...                 │  └───>│ documento_id (FK)    │  │
└─────────────────┘       └─────────────────────┘       │ nome_arquivo         │  │
                                                         │ tamanho              │  │
                                                         │ mime_type            │  │
                                                         │ path_storage         │  │
                                                         │ hash_sha256          │  │
                                                         │ ...                  │  │
                                                         └──────────────────────┘  │
                                                                       │           │
                                                                       │           │
                                                             ┌─────────┴────────┐  │
                                                             │ versoes_arquivo  │  │
                                                             ├──────────────────┤  │
                                                             │ id (PK)          │  │
                                                             │ tenant_id (FK)   │<─┘
                                                             │ arquivo_id (FK)  │
                                                             │ versao           │
                                                             │ path_storage     │
                                                             │ hash_sha256      │
                                                             │ ...              │
                                                             └──────────────────┘
```

---

## 2. Entidades

### 2.1 Tabela: arquivos_upload

**Descricao:** Armazena metadados de arquivos enviados individualmente via upload, incluindo informacoes de integridade e localizacao fisica.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants (multi-tenancy) |
| documento_id | UUID | SIM | NULL | FK para documentos (se vinculado) |
| nome_arquivo | VARCHAR(500) | NAO | - | Nome original do arquivo |
| nome_arquivo_sanitizado | VARCHAR(500) | NAO | - | Nome sanitizado para armazenamento |
| tamanho | BIGINT | NAO | - | Tamanho do arquivo em bytes |
| mime_type | VARCHAR(100) | NAO | - | Tipo MIME do arquivo |
| extensao | VARCHAR(10) | NAO | - | Extensao do arquivo |
| path_storage | TEXT | NAO | - | Caminho completo no storage |
| hash_sha256 | VARCHAR(64) | NAO | - | Hash SHA-256 para integridade |
| magic_bytes | VARCHAR(20) | SIM | NULL | Magic bytes verificados |
| formato_validado | VARCHAR(50) | NAO | - | Formato validado (PDF, TIFF, JPEG, PNG) |
| resolucao_dpi | INTEGER | SIM | NULL | Resolucao em DPI (se aplicavel) |
| paginas | INTEGER | SIM | NULL | Numero de paginas (para PDF) |
| largura | INTEGER | SIM | NULL | Largura em pixels (imagens) |
| altura | INTEGER | SIM | NULL | Altura em pixels (imagens) |
| thumbnail_path | TEXT | SIM | NULL | Caminho do thumbnail gerado |
| ocr_path | TEXT | SIM | NULL | Caminho do arquivo de texto OCR |
| status_upload | VARCHAR(50) | NAO | 'enviado' | Status: enviado, validado, processado, erro |
| status_processamento | VARCHAR(50) | NAO | 'pendente' | Status: pendente, processando, concluido, falha |
| erro_validacao | TEXT | SIM | NULL | Mensagem de erro de validacao |
| avisos_validacao | TEXT | SIM | NULL | Avisos durante validacao (JSON) |
| metadata_exif | TEXT | SIM | NULL | Metadados EXIF extraidos (JSON) |
| virus_scan_status | VARCHAR(50) | SIM | NULL | Status do scan de virus |
| virus_scan_resultado | TEXT | SIM | NULL | Resultado do scan de virus |
| data_upload | TIMESTAMP | NAO | NOW() | Data/hora do upload |
| data_validacao | TIMESTAMP | SIM | NULL | Data/hora da validacao |
| data_processamento | TIMESTAMP | SIM | NULL | Data/hora do processamento |
| ip_origem | VARCHAR(45) | SIM | NULL | IP de origem do upload |
| user_agent | TEXT | SIM | NULL | User agent do navegador |
| versao_atual | INTEGER | NAO | 1 | Versao atual do arquivo |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_arquivos_tenant | tenant_id | BTREE | Performance em queries multi-tenant |
| idx_arquivos_documento | documento_id | BTREE | Performance em consultas por documento |
| idx_arquivos_hash | hash_sha256 | BTREE | Busca rapida por hash (deduplicacao) |
| idx_arquivos_status | status_upload, status_processamento | BTREE | Filtro por status |
| idx_arquivos_created | created_at | BTREE | Performance em ordenacao temporal |
| idx_arquivos_mime | mime_type | BTREE | Filtro por tipo de arquivo |
| idx_arquivos_nome | nome_arquivo_sanitizado | BTREE | Busca por nome |
| idx_arquivos_data_upload | data_upload | BTREE | Performance em queries temporais |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_arquivos_upload | PRIMARY KEY | id | Chave primaria |
| fk_arquivos_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_arquivos_documento | FOREIGN KEY | documento_id REFERENCES documentos(id) | Vinculo com documento |
| fk_arquivos_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| fk_arquivos_updated_by | FOREIGN KEY | updated_by REFERENCES users(id) | Auditoria |
| chk_arquivos_tamanho | CHECK | tamanho > 0 AND tamanho <= 52428800 | Tamanho entre 1 byte e 50MB |
| chk_arquivos_mime | CHECK | mime_type IN ('application/pdf', 'image/tiff', 'image/jpeg', 'image/png') | Formatos aceitos |
| chk_arquivos_status_upload | CHECK | status_upload IN ('enviado', 'validado', 'processado', 'erro') | Status validos |
| chk_arquivos_status_proc | CHECK | status_processamento IN ('pendente', 'processando', 'concluido', 'falha') | Status processamento validos |
| chk_arquivos_versao | CHECK | versao_atual > 0 | Versao sempre positiva |

---

### 2.2 Tabela: versoes_arquivo

**Descricao:** Armazena historico de versoes de arquivos substituidos, permitindo rastreabilidade e recuperacao.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| arquivo_id | UUID | NAO | - | FK para arquivos_upload |
| versao | INTEGER | NAO | - | Numero da versao |
| nome_arquivo | VARCHAR(500) | NAO | - | Nome do arquivo nesta versao |
| tamanho | BIGINT | NAO | - | Tamanho em bytes |
| mime_type | VARCHAR(100) | NAO | - | Tipo MIME |
| path_storage | TEXT | NAO | - | Caminho no storage |
| hash_sha256 | VARCHAR(64) | NAO | - | Hash SHA-256 |
| thumbnail_path | TEXT | SIM | NULL | Caminho do thumbnail |
| motivo_substituicao | TEXT | SIM | NULL | Motivo da substituicao |
| data_substituicao | TIMESTAMP | NAO | NOW() | Data/hora da substituicao |
| substituido_por | UUID | NAO | - | Usuario que substituiu |
| ativo | BOOLEAN | NAO | false | Versoes antigas inativas |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_versoes_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_versoes_arquivo | arquivo_id | BTREE | Performance em joins |
| idx_versoes_hash | hash_sha256 | BTREE | Busca por hash |
| idx_versoes_data | data_substituicao | BTREE | Ordenacao temporal |
| idx_versoes_versao | arquivo_id, versao | BTREE | Busca especifica de versao |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_versoes_arquivo | PRIMARY KEY | id | Chave primaria |
| fk_versoes_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_versoes_arquivo | FOREIGN KEY | arquivo_id REFERENCES arquivos_upload(id) | Relacionamento |
| fk_versoes_substituido_by | FOREIGN KEY | substituido_por REFERENCES users(id) | Auditoria |
| fk_versoes_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| uq_versoes_arquivo_versao | UNIQUE | (tenant_id, arquivo_id, versao) | Versao unica por arquivo |
| chk_versoes_versao | CHECK | versao > 0 | Versao sempre positiva |
| chk_versoes_tamanho | CHECK | tamanho > 0 | Tamanho sempre positivo |

---

### 2.3 Tabela: upload_progress

**Descricao:** Armazena progresso de uploads em andamento, permitindo retomada em caso de interrupcao.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| arquivo_id | UUID | SIM | NULL | FK para arquivos_upload (quando completo) |
| session_id | VARCHAR(100) | NAO | - | ID da sessao de upload |
| nome_arquivo | VARCHAR(500) | NAO | - | Nome do arquivo |
| tamanho_total | BIGINT | NAO | - | Tamanho total esperado |
| bytes_enviados | BIGINT | NAO | 0 | Bytes ja enviados |
| porcentagem | DECIMAL(5,2) | NAO | 0.00 | Porcentagem concluida |
| status | VARCHAR(50) | NAO | 'em_progresso' | em_progresso, pausado, concluido, cancelado, erro |
| temp_path | TEXT | SIM | NULL | Caminho temporario |
| chunks_recebidos | TEXT | SIM | NULL | Lista de chunks recebidos (JSON) |
| ultimo_heartbeat | TIMESTAMP | NAO | NOW() | Ultimo sinal de vida |
| erro | TEXT | SIM | NULL | Mensagem de erro |
| ip_origem | VARCHAR(45) | SIM | NULL | IP de origem |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_upload_progress_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_upload_progress_session | session_id | BTREE | Busca rapida por sessao |
| idx_upload_progress_status | status | BTREE | Filtro por status |
| idx_upload_progress_heartbeat | ultimo_heartbeat | BTREE | Limpeza de sessoes expiradas |
| idx_upload_progress_user | created_by | BTREE | Uploads por usuario |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_upload_progress | PRIMARY KEY | id | Chave primaria |
| fk_upload_progress_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_upload_progress_arquivo | FOREIGN KEY | arquivo_id REFERENCES arquivos_upload(id) | Relacionamento |
| fk_upload_progress_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| uq_upload_progress_session | UNIQUE | (tenant_id, session_id) | Sessao unica por tenant |
| chk_upload_progress_tamanho | CHECK | tamanho_total > 0 AND tamanho_total <= 52428800 | Tamanho valido |
| chk_upload_progress_bytes | CHECK | bytes_enviados >= 0 AND bytes_enviados <= tamanho_total | Bytes validos |
| chk_upload_progress_percent | CHECK | porcentagem >= 0 AND porcentagem <= 100 | Porcentagem valida |
| chk_upload_progress_status | CHECK | status IN ('em_progresso', 'pausado', 'concluido', 'cancelado', 'erro') | Status validos |

---

## 3. Relacionamentos

| Tabela Origem | Cardinalidade | Tabela Destino | Descricao |
|---------------|---------------|----------------|-----------|
| tenants | 1:N | arquivos_upload | Tenant possui muitos arquivos |
| documentos | 1:N | arquivos_upload | Documento pode ter multiplos arquivos |
| arquivos_upload | 1:N | versoes_arquivo | Arquivo pode ter multiplas versoes |
| users | 1:N | arquivos_upload | Usuario cria/atualiza arquivos |
| tenants | 1:N | versoes_arquivo | Tenant possui muitas versoes |
| users | 1:N | versoes_arquivo | Usuario substitui arquivos |
| tenants | 1:N | upload_progress | Tenant possui muitos uploads em progresso |
| users | 1:N | upload_progress | Usuario realiza uploads |
| arquivos_upload | 1:1 | upload_progress | Upload completo gera arquivo |

---

## 4. DDL - PostgreSQL

```sql
-- =============================================
-- RF011 - Upload de Arquivo Individual
-- Modelo de Dados
-- Data: 2025-12-01
-- =============================================

-- ---------------------------------------------
-- Tabela: arquivos_upload
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS arquivos_upload (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    documento_id UUID,
    nome_arquivo VARCHAR(500) NOT NULL,
    nome_arquivo_sanitizado VARCHAR(500) NOT NULL,
    tamanho BIGINT NOT NULL,
    mime_type VARCHAR(100) NOT NULL,
    extensao VARCHAR(10) NOT NULL,
    path_storage TEXT NOT NULL,
    hash_sha256 VARCHAR(64) NOT NULL,
    magic_bytes VARCHAR(20),
    formato_validado VARCHAR(50) NOT NULL,
    resolucao_dpi INTEGER,
    paginas INTEGER,
    largura INTEGER,
    altura INTEGER,
    thumbnail_path TEXT,
    ocr_path TEXT,
    status_upload VARCHAR(50) NOT NULL DEFAULT 'enviado',
    status_processamento VARCHAR(50) NOT NULL DEFAULT 'pendente',
    erro_validacao TEXT,
    avisos_validacao TEXT,
    metadata_exif TEXT,
    virus_scan_status VARCHAR(50),
    virus_scan_resultado TEXT,
    data_upload TIMESTAMP NOT NULL DEFAULT NOW(),
    data_validacao TIMESTAMP,
    data_processamento TIMESTAMP,
    ip_origem VARCHAR(45),
    user_agent TEXT,
    versao_atual INTEGER NOT NULL DEFAULT 1,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_arquivos_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_arquivos_documento
        FOREIGN KEY (documento_id) REFERENCES documentos(id),
    CONSTRAINT fk_arquivos_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_arquivos_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_arquivos_tamanho
        CHECK (tamanho > 0 AND tamanho <= 52428800),
    CONSTRAINT chk_arquivos_mime
        CHECK (mime_type IN ('application/pdf', 'image/tiff', 'image/jpeg', 'image/png')),
    CONSTRAINT chk_arquivos_status_upload
        CHECK (status_upload IN ('enviado', 'validado', 'processado', 'erro')),
    CONSTRAINT chk_arquivos_status_proc
        CHECK (status_processamento IN ('pendente', 'processando', 'concluido', 'falha')),
    CONSTRAINT chk_arquivos_versao
        CHECK (versao_atual > 0)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_arquivos_tenant
    ON arquivos_upload(tenant_id);
CREATE INDEX IF NOT EXISTS idx_arquivos_documento
    ON arquivos_upload(documento_id);
CREATE INDEX IF NOT EXISTS idx_arquivos_hash
    ON arquivos_upload(hash_sha256);
CREATE INDEX IF NOT EXISTS idx_arquivos_status
    ON arquivos_upload(status_upload, status_processamento);
CREATE INDEX IF NOT EXISTS idx_arquivos_created
    ON arquivos_upload(created_at);
CREATE INDEX IF NOT EXISTS idx_arquivos_mime
    ON arquivos_upload(mime_type);
CREATE INDEX IF NOT EXISTS idx_arquivos_nome
    ON arquivos_upload(nome_arquivo_sanitizado);
CREATE INDEX IF NOT EXISTS idx_arquivos_data_upload
    ON arquivos_upload(data_upload);

-- Comentarios
COMMENT ON TABLE arquivos_upload IS 'Armazena metadados de arquivos enviados via upload individual';
COMMENT ON COLUMN arquivos_upload.id IS 'Identificador unico do arquivo';
COMMENT ON COLUMN arquivos_upload.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN arquivos_upload.documento_id IS 'Documento associado (se vinculado)';
COMMENT ON COLUMN arquivos_upload.nome_arquivo IS 'Nome original do arquivo enviado';
COMMENT ON COLUMN arquivos_upload.nome_arquivo_sanitizado IS 'Nome sanitizado para armazenamento seguro';
COMMENT ON COLUMN arquivos_upload.tamanho IS 'Tamanho do arquivo em bytes (max 50MB)';
COMMENT ON COLUMN arquivos_upload.mime_type IS 'Tipo MIME validado do arquivo';
COMMENT ON COLUMN arquivos_upload.extensao IS 'Extensao do arquivo';
COMMENT ON COLUMN arquivos_upload.path_storage IS 'Caminho completo no sistema de armazenamento';
COMMENT ON COLUMN arquivos_upload.hash_sha256 IS 'Hash SHA-256 para verificacao de integridade';
COMMENT ON COLUMN arquivos_upload.magic_bytes IS 'Magic bytes verificados no header do arquivo';
COMMENT ON COLUMN arquivos_upload.formato_validado IS 'Formato validado: PDF, TIFF, JPEG, PNG';
COMMENT ON COLUMN arquivos_upload.resolucao_dpi IS 'Resolucao em DPI (minimo 150, recomendado 300)';
COMMENT ON COLUMN arquivos_upload.paginas IS 'Numero de paginas (para arquivos PDF)';
COMMENT ON COLUMN arquivos_upload.thumbnail_path IS 'Caminho do thumbnail gerado';
COMMENT ON COLUMN arquivos_upload.ocr_path IS 'Caminho do texto extraido via OCR';
COMMENT ON COLUMN arquivos_upload.status_upload IS 'Status do upload: enviado, validado, processado, erro';
COMMENT ON COLUMN arquivos_upload.status_processamento IS 'Status do processamento: pendente, processando, concluido, falha';
COMMENT ON COLUMN arquivos_upload.virus_scan_status IS 'Status do scan de antivirus';
COMMENT ON COLUMN arquivos_upload.data_upload IS 'Data e hora do upload';
COMMENT ON COLUMN arquivos_upload.versao_atual IS 'Versao atual do arquivo';


-- ---------------------------------------------
-- Tabela: versoes_arquivo
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS versoes_arquivo (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    arquivo_id UUID NOT NULL,
    versao INTEGER NOT NULL,
    nome_arquivo VARCHAR(500) NOT NULL,
    tamanho BIGINT NOT NULL,
    mime_type VARCHAR(100) NOT NULL,
    path_storage TEXT NOT NULL,
    hash_sha256 VARCHAR(64) NOT NULL,
    thumbnail_path TEXT,
    motivo_substituicao TEXT,
    data_substituicao TIMESTAMP NOT NULL DEFAULT NOW(),
    substituido_por UUID NOT NULL,
    ativo BOOLEAN NOT NULL DEFAULT false,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,

    -- Foreign Keys
    CONSTRAINT fk_versoes_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_versoes_arquivo
        FOREIGN KEY (arquivo_id) REFERENCES arquivos_upload(id),
    CONSTRAINT fk_versoes_substituido_by
        FOREIGN KEY (substituido_por) REFERENCES users(id),
    CONSTRAINT fk_versoes_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_versoes_arquivo_versao
        UNIQUE (tenant_id, arquivo_id, versao),

    -- Check Constraints
    CONSTRAINT chk_versoes_versao
        CHECK (versao > 0),
    CONSTRAINT chk_versoes_tamanho
        CHECK (tamanho > 0)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_versoes_tenant
    ON versoes_arquivo(tenant_id);
CREATE INDEX IF NOT EXISTS idx_versoes_arquivo
    ON versoes_arquivo(arquivo_id);
CREATE INDEX IF NOT EXISTS idx_versoes_hash
    ON versoes_arquivo(hash_sha256);
CREATE INDEX IF NOT EXISTS idx_versoes_data
    ON versoes_arquivo(data_substituicao);
CREATE INDEX IF NOT EXISTS idx_versoes_versao
    ON versoes_arquivo(arquivo_id, versao);

-- Comentarios
COMMENT ON TABLE versoes_arquivo IS 'Historico de versoes de arquivos substituidos';
COMMENT ON COLUMN versoes_arquivo.id IS 'Identificador unico da versao';
COMMENT ON COLUMN versoes_arquivo.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN versoes_arquivo.arquivo_id IS 'Arquivo original';
COMMENT ON COLUMN versoes_arquivo.versao IS 'Numero da versao';
COMMENT ON COLUMN versoes_arquivo.motivo_substituicao IS 'Motivo informado para substituicao';
COMMENT ON COLUMN versoes_arquivo.data_substituicao IS 'Data e hora da substituicao';
COMMENT ON COLUMN versoes_arquivo.substituido_por IS 'Usuario que realizou a substituicao';


-- ---------------------------------------------
-- Tabela: upload_progress
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS upload_progress (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    arquivo_id UUID,
    session_id VARCHAR(100) NOT NULL,
    nome_arquivo VARCHAR(500) NOT NULL,
    tamanho_total BIGINT NOT NULL,
    bytes_enviados BIGINT NOT NULL DEFAULT 0,
    porcentagem DECIMAL(5,2) NOT NULL DEFAULT 0.00,
    status VARCHAR(50) NOT NULL DEFAULT 'em_progresso',
    temp_path TEXT,
    chunks_recebidos TEXT,
    ultimo_heartbeat TIMESTAMP NOT NULL DEFAULT NOW(),
    erro TEXT,
    ip_origem VARCHAR(45),
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,

    -- Foreign Keys
    CONSTRAINT fk_upload_progress_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_upload_progress_arquivo
        FOREIGN KEY (arquivo_id) REFERENCES arquivos_upload(id),
    CONSTRAINT fk_upload_progress_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_upload_progress_session
        UNIQUE (tenant_id, session_id),

    -- Check Constraints
    CONSTRAINT chk_upload_progress_tamanho
        CHECK (tamanho_total > 0 AND tamanho_total <= 52428800),
    CONSTRAINT chk_upload_progress_bytes
        CHECK (bytes_enviados >= 0 AND bytes_enviados <= tamanho_total),
    CONSTRAINT chk_upload_progress_percent
        CHECK (porcentagem >= 0 AND porcentagem <= 100),
    CONSTRAINT chk_upload_progress_status
        CHECK (status IN ('em_progresso', 'pausado', 'concluido', 'cancelado', 'erro'))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_upload_progress_tenant
    ON upload_progress(tenant_id);
CREATE INDEX IF NOT EXISTS idx_upload_progress_session
    ON upload_progress(session_id);
CREATE INDEX IF NOT EXISTS idx_upload_progress_status
    ON upload_progress(status);
CREATE INDEX IF NOT EXISTS idx_upload_progress_heartbeat
    ON upload_progress(ultimo_heartbeat);
CREATE INDEX IF NOT EXISTS idx_upload_progress_user
    ON upload_progress(created_by);

-- Comentarios
COMMENT ON TABLE upload_progress IS 'Progresso de uploads em andamento com suporte a retomada';
COMMENT ON COLUMN upload_progress.id IS 'Identificador unico do progresso';
COMMENT ON COLUMN upload_progress.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN upload_progress.session_id IS 'ID unico da sessao de upload';
COMMENT ON COLUMN upload_progress.tamanho_total IS 'Tamanho total do arquivo em bytes';
COMMENT ON COLUMN upload_progress.bytes_enviados IS 'Bytes ja recebidos pelo servidor';
COMMENT ON COLUMN upload_progress.porcentagem IS 'Porcentagem de conclusao do upload';
COMMENT ON COLUMN upload_progress.status IS 'Status: em_progresso, pausado, concluido, cancelado, erro';
COMMENT ON COLUMN upload_progress.chunks_recebidos IS 'Lista de chunks recebidos (JSON) para upload resumivel';
COMMENT ON COLUMN upload_progress.ultimo_heartbeat IS 'Ultimo sinal de vida da sessao (para timeout)';
```

---

## 5. Dados Iniciais (Seed)

```sql
-- Nao ha dados iniciais necessarios para as tabelas de upload
-- Os dados serao criados dinamicamente conforme uploads sao realizados
```

---

## 6. Observacoes

### 6.1 Decisoes de Modelagem

- **Separacao de Progresso**: A tabela `upload_progress` foi criada separadamente para permitir rastreamento de uploads em andamento sem poluir a tabela principal de arquivos. Isso permite limpeza periodica de sessoes expiradas.

- **Versionamento**: O modelo suporta versionamento completo de arquivos atraves da tabela `versoes_arquivo`, preservando todas as versoes anteriores quando um arquivo e substituido.

- **Hash SHA-256**: Utilizado para garantir integridade do arquivo e permitir deduplicacao. Cada arquivo tem seu hash calculado e armazenado para verificacao posterior.

- **Multi-Tenancy**: Todas as tabelas incluem `tenant_id` para isolamento completo de dados entre diferentes cartorios/tenants.

- **Auditoria Completa**: Campos `created_by`, `updated_by`, `created_at`, `updated_at` em todas as tabelas principais para rastreabilidade completa.

### 6.2 Consideracoes de Performance

- **Indices em Hash**: Indice em `hash_sha256` permite busca rapida para deduplicacao e verificacao de integridade.

- **Indice Composto em Status**: Indice composto `(status_upload, status_processamento)` otimiza queries de monitoramento e processamento em lote.

- **Particionamento Futuro**: A estrutura permite particionamento por `tenant_id` ou `data_upload` para melhor performance em grandes volumes.

- **Limpeza de Progresso**: Indice em `ultimo_heartbeat` permite limpeza eficiente de sessoes de upload expiradas (ex: > 24 horas sem atualizacao).

### 6.3 Seguranca

- **Sanitizacao de Nomes**: Campo `nome_arquivo_sanitizado` previne ataques de path traversal e caracteres especiais maliciosos.

- **Validacao de MIME Type**: Constraint CHECK garante que apenas formatos permitidos (PDF, TIFF, JPEG, PNG) sejam aceitos.

- **Magic Bytes**: Armazenamento de magic bytes permite validacao adicional de que o arquivo realmente e do tipo declarado.

- **Virus Scan**: Campos dedicados para status e resultado de scan de antivirus.

### 6.4 Armazenamento

- **Path Storage**: O caminho completo e armazenado para flexibilidade (storage local, S3, Azure Blob, etc).

- **Estrutura Sugerida**: `/storage/{tenant_id}/{ano}/{mes}/{hash[0:2]}/{hash[2:4]}/{document_id}/`

- **Thumbnails e OCR**: Paths separados para arquivos derivados (thumbnails, texto OCR).

### 6.5 Limites e Validacoes

- **Tamanho Maximo**: 50MB (52.428.800 bytes) validado via constraint CHECK.

- **Formatos Aceitos**: PDF, TIFF, JPEG, PNG validados via constraint CHECK em `mime_type`.

- **Resolucao Minima**: 150 DPI armazenado para validacao (alerta se abaixo do minimo).

### 6.6 Migracao de Dados

- Para migracoes de sistemas legados, considerar:
  - Importacao em lote com validacao de integridade
  - Recalculo de hash SHA-256 para arquivos existentes
  - Extracao de metadados EXIF retroativa
  - Geracao de thumbnails para arquivos existentes

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
