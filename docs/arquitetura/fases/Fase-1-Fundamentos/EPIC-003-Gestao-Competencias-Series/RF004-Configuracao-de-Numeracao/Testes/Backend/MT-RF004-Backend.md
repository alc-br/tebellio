# Massa de Teste Backend - RF004

**Versão:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF004 - Configuração de Numeração
**Tipo:** SQL Scripts & Test Data

---

## Índice

1. [Scripts de Setup](#scripts-de-setup)
2. [Dados de Teste - Tenants](#dados-de-teste---tenants)
3. [Dados de Teste - Competências](#dados-de-teste---competências)
4. [Dados de Teste - Configurações de Numeração](#dados-de-teste---configurações-de-numeração)
5. [Dados de Teste - Séries](#dados-de-teste---séries)
6. [Dados de Teste - Histórico](#dados-de-teste---histórico)
7. [Scripts de Cleanup](#scripts-de-cleanup)

---

## Scripts de Setup

### Arquivo: `test/fixtures/sql/00-setup-schema.sql`

```sql
-- =====================================================
-- SETUP: Criar schema de teste
-- =====================================================

-- Criar extensões necessárias
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pgcrypto";

-- Enums
CREATE TYPE tipo_numeracao AS ENUM (
  'SEQUENCIAL_SIMPLES',
  'SEQUENCIAL_ANO',
  'POR_LIVRO',
  'POR_TIPO_ATO',
  'MANUAL'
);

CREATE TYPE formato_ano AS ENUM ('YYYY', 'YY');

CREATE TYPE status_reserva AS ENUM (
  'ATIVA',
  'UTILIZADA',
  'EXPIRADA',
  'CANCELADA'
);

CREATE TYPE tipo_evento_numeracao AS ENUM (
  'GERACAO_AUTOMATICA',
  'GERACAO_MANUAL',
  'RESERVA',
  'CORRECAO',
  'VIRADA_ANO'
);

-- =====================================================
-- Tabela: tenants
-- =====================================================
CREATE TABLE IF NOT EXISTS tenants (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  nome VARCHAR(200) NOT NULL,
  cnpj VARCHAR(18) UNIQUE NOT NULL,
  ativo BOOLEAN DEFAULT true,
  criado_em TIMESTAMP DEFAULT NOW(),
  atualizado_em TIMESTAMP DEFAULT NOW()
);

-- =====================================================
-- Tabela: usuarios
-- =====================================================
CREATE TABLE IF NOT EXISTS usuarios (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  tenant_id UUID NOT NULL REFERENCES tenants(id),
  email VARCHAR(200) UNIQUE NOT NULL,
  senha_hash TEXT NOT NULL,
  nome VARCHAR(200) NOT NULL,
  perfil VARCHAR(50) NOT NULL,
  ativo BOOLEAN DEFAULT true,
  criado_em TIMESTAMP DEFAULT NOW(),
  CONSTRAINT fk_usuario_tenant FOREIGN KEY (tenant_id) REFERENCES tenants(id)
);

-- =====================================================
-- Tabela: competencias
-- =====================================================
CREATE TABLE IF NOT EXISTS competencias (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  tenant_id UUID NOT NULL REFERENCES tenants(id),
  codigo VARCHAR(50) NOT NULL,
  nome VARCHAR(200) NOT NULL,
  descricao TEXT,
  ativo BOOLEAN DEFAULT true,
  criado_em TIMESTAMP DEFAULT NOW(),
  criado_por UUID REFERENCES usuarios(id),
  CONSTRAINT uk_competencia_tenant_codigo UNIQUE (tenant_id, codigo)
);

-- =====================================================
-- Tabela: series
-- =====================================================
CREATE TABLE IF NOT EXISTS series (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  tenant_id UUID NOT NULL REFERENCES tenants(id),
  competencia_id UUID NOT NULL REFERENCES competencias(id),
  codigo VARCHAR(50) NOT NULL,
  nome VARCHAR(200) NOT NULL,
  descricao TEXT,
  ordem INTEGER DEFAULT 0,
  ativo BOOLEAN DEFAULT true,
  criado_em TIMESTAMP DEFAULT NOW(),
  CONSTRAINT uk_serie_competencia_codigo UNIQUE (competencia_id, codigo)
);

-- =====================================================
-- Tabela: configuracao_numeracao
-- =====================================================
CREATE TABLE IF NOT EXISTS configuracao_numeracao (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  tenant_id UUID NOT NULL REFERENCES tenants(id),
  competencia_id UUID NOT NULL REFERENCES competencias(id),
  tipo tipo_numeracao NOT NULL,
  prefixo VARCHAR(50),
  sufixo VARCHAR(50),
  digitos INTEGER NOT NULL CHECK (digitos BETWEEN 1 AND 10),
  separador VARCHAR(10),
  incluir_ano BOOLEAN DEFAULT false,
  formato_ano formato_ano,
  proximo_numero INTEGER NOT NULL DEFAULT 1 CHECK (proximo_numero > 0),
  ano_atual INTEGER,
  ultimo_numero_gerado INTEGER DEFAULT 0,
  criado_em TIMESTAMP DEFAULT NOW(),
  criado_por UUID REFERENCES usuarios(id),
  atualizado_em TIMESTAMP DEFAULT NOW(),
  atualizado_por UUID REFERENCES usuarios(id),
  CONSTRAINT uk_config_competencia UNIQUE (tenant_id, competencia_id)
);

-- =====================================================
-- Tabela: configuracao_numeracao_serie
-- =====================================================
CREATE TABLE IF NOT EXISTS configuracao_numeracao_serie (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  tenant_id UUID NOT NULL REFERENCES tenants(id),
  serie_id UUID NOT NULL REFERENCES series(id),
  config_base_id UUID REFERENCES configuracao_numeracao(id),
  prefixo VARCHAR(50),
  proximo_numero INTEGER NOT NULL DEFAULT 1,
  ultimo_numero_gerado INTEGER DEFAULT 0,
  usar_config_competencia BOOLEAN DEFAULT false,
  criado_em TIMESTAMP DEFAULT NOW(),
  atualizado_em TIMESTAMP DEFAULT NOW(),
  CONSTRAINT uk_config_serie UNIQUE (tenant_id, serie_id)
);

-- =====================================================
-- Tabela: historico_numeracao
-- =====================================================
CREATE TABLE IF NOT EXISTS historico_numeracao (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  tenant_id UUID NOT NULL REFERENCES tenants(id),
  competencia_id UUID NOT NULL REFERENCES competencias(id),
  serie_id UUID REFERENCES series(id),
  numero_formatado VARCHAR(200) NOT NULL,
  numero_sequencial INTEGER NOT NULL,
  ano INTEGER,
  tipo tipo_evento_numeracao NOT NULL,
  ato_id UUID,
  reserva_id UUID,
  gerado_em TIMESTAMP DEFAULT NOW(),
  gerado_por UUID REFERENCES usuarios(id),
  CONSTRAINT uk_numero_tenant_competencia UNIQUE (tenant_id, competencia_id, numero_formatado)
);

-- Índice para performance em consultas de histórico
CREATE INDEX idx_historico_competencia_data ON historico_numeracao(competencia_id, gerado_em DESC);
CREATE INDEX idx_historico_tenant_data ON historico_numeracao(tenant_id, gerado_em DESC);

-- =====================================================
-- Tabela: reserva_numeracao
-- =====================================================
CREATE TABLE IF NOT EXISTS reserva_numeracao (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  tenant_id UUID NOT NULL REFERENCES tenants(id),
  competencia_id UUID NOT NULL REFERENCES competencias(id),
  serie_id UUID REFERENCES series(id),
  numero_inicial INTEGER NOT NULL,
  numero_final INTEGER NOT NULL,
  quantidade INTEGER NOT NULL CHECK (quantidade BETWEEN 1 AND 100),
  motivo TEXT NOT NULL,
  validade DATE NOT NULL,
  status status_reserva DEFAULT 'ATIVA',
  numeros_utilizados INTEGER DEFAULT 0,
  reservado_em TIMESTAMP DEFAULT NOW(),
  reservado_por UUID REFERENCES usuarios(id),
  cancelado_em TIMESTAMP,
  cancelado_por UUID REFERENCES usuarios(id),
  CONSTRAINT chk_faixa_valida CHECK (numero_final >= numero_inicial)
);

-- =====================================================
-- Tabela: correcao_numeracao
-- =====================================================
CREATE TABLE IF NOT EXISTS correcao_numeracao (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  tenant_id UUID NOT NULL REFERENCES tenants(id),
  competencia_id UUID NOT NULL REFERENCES competencias(id),
  tipo_correcao VARCHAR(50) NOT NULL,
  valor_anterior INTEGER NOT NULL,
  valor_novo INTEGER NOT NULL,
  justificativa TEXT NOT NULL,
  documento_comprobatorio TEXT,
  risco VARCHAR(20),
  backup_id UUID,
  executado_em TIMESTAMP DEFAULT NOW(),
  executado_por UUID REFERENCES usuarios(id),
  aprovado_por UUID REFERENCES usuarios(id)
);

-- =====================================================
-- Tabela: auditoria_numeracao
-- =====================================================
CREATE TABLE IF NOT EXISTS auditoria_numeracao (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  tenant_id UUID NOT NULL REFERENCES tenants(id),
  entidade VARCHAR(100) NOT NULL,
  entidade_id UUID NOT NULL,
  acao VARCHAR(50) NOT NULL,
  dados_anteriores JSONB,
  dados_novos JSONB,
  nivel VARCHAR(20) DEFAULT 'INFO',
  usuario_id UUID REFERENCES usuarios(id),
  criado_em TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_auditoria_tenant_data ON auditoria_numeracao(tenant_id, criado_em DESC);
CREATE INDEX idx_auditoria_nivel ON auditoria_numeracao(nivel, criado_em DESC);
```

---

## Dados de Teste - Tenants

### Arquivo: `test/fixtures/sql/01-insert-tenants.sql`

```sql
-- =====================================================
-- MASSA DE TESTE: Tenants
-- =====================================================

-- Tenant 1: Cartório Principal
INSERT INTO tenants (id, nome, cnpj, ativo) VALUES
('11111111-1111-1111-1111-111111111111', 'Cartório de Notas e Registro 1º Ofício', '12.345.678/0001-90', true);

-- Tenant 2: Cartório Secundário
INSERT INTO tenants (id, nome, cnpj, ativo) VALUES
('22222222-2222-2222-2222-222222222222', 'Cartório de Registro de Imóveis 2º Ofício', '98.765.432/0001-10', true);

-- Tenant 3: Cartório de Teste (isolamento)
INSERT INTO tenants (id, nome, cnpj, ativo) VALUES
('33333333-3333-3333-3333-333333333333', 'Cartório de Teste - Isolamento', '11.222.333/0001-44', true);

-- =====================================================
-- Usuários
-- =====================================================

-- Usuário Admin - Tenant 1
INSERT INTO usuarios (id, tenant_id, email, senha_hash, nome, perfil, ativo) VALUES
('aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa',
 '11111111-1111-1111-1111-111111111111',
 'admin@cartorio1.com',
 crypt('senha123', gen_salt('bf')),
 'Administrador Principal',
 'ADMIN',
 true);

-- Usuário Operador - Tenant 1
INSERT INTO usuarios (id, tenant_id, email, senha_hash, nome, perfil, ativo) VALUES
('bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb',
 '11111111-1111-1111-1111-111111111111',
 'operador@cartorio1.com',
 crypt('senha123', gen_salt('bf')),
 'João Operador Silva',
 'OPERADOR',
 true);

-- Usuário Admin - Tenant 2
INSERT INTO usuarios (id, tenant_id, email, senha_hash, nome, perfil, ativo) VALUES
('cccccccc-cccc-cccc-cccc-cccccccccccc',
 '22222222-2222-2222-2222-222222222222',
 'admin@cartorio2.com',
 crypt('senha123', gen_salt('bf')),
 'Administrador Secundário',
 'ADMIN',
 true);
```

---

## Dados de Teste - Competências

### Arquivo: `test/fixtures/sql/02-insert-competencias.sql`

```sql
-- =====================================================
-- MASSA DE TESTE: Competências
-- =====================================================

-- Competência: NOTAS (Tenant 1)
INSERT INTO competencias (id, tenant_id, codigo, nome, descricao, ativo, criado_por) VALUES
('c0000001-0000-0000-0000-000000000001',
 '11111111-1111-1111-1111-111111111111',
 'NOTAS',
 'Tabelionato de Notas',
 'Lavraturas de escrituras públicas e procurações',
 true,
 'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa');

-- Competência: REGISTRO CIVIL (Tenant 1)
INSERT INTO competencias (id, tenant_id, codigo, nome, descricao, ativo, criado_por) VALUES
('c0000002-0000-0000-0000-000000000002',
 '11111111-1111-1111-1111-111111111111',
 'REGISTRO_CIVIL',
 'Registro Civil de Pessoas Naturais',
 'Nascimentos, casamentos, óbitos',
 true,
 'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa');

-- Competência: IMÓVEIS (Tenant 1)
INSERT INTO competencias (id, tenant_id, codigo, nome, descricao, ativo, criado_por) VALUES
('c0000003-0000-0000-0000-000000000003',
 '11111111-1111-1111-1111-111111111111',
 'IMOVEIS',
 'Registro de Imóveis',
 'Matrículas, averbações e registros imobiliários',
 true,
 'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa');

-- Competência: NOTAS (Tenant 2 - para teste de isolamento)
INSERT INTO competencias (id, tenant_id, codigo, nome, descricao, ativo, criado_por) VALUES
('c0000004-0000-0000-0000-000000000004',
 '22222222-2222-2222-2222-222222222222',
 'NOTAS',
 'Tabelionato de Notas',
 'Lavraturas de escrituras públicas',
 true,
 'cccccccc-cccc-cccc-cccc-cccccccccccc');
```

---

## Dados de Teste - Configurações de Numeração

### Arquivo: `test/fixtures/sql/03-insert-configuracoes.sql`

```sql
-- =====================================================
-- MASSA DE TESTE: Configurações de Numeração
-- =====================================================

-- Config 1: Sequencial Simples (NOTAS - Tenant 1)
INSERT INTO configuracao_numeracao (
  id,
  tenant_id,
  competencia_id,
  tipo,
  prefixo,
  sufixo,
  digitos,
  separador,
  incluir_ano,
  proximo_numero,
  ultimo_numero_gerado,
  criado_por
) VALUES (
  'cfg00001-0000-0000-0000-000000000001',
  '11111111-1111-1111-1111-111111111111',
  'c0000001-0000-0000-0000-000000000001',
  'SEQUENCIAL_SIMPLES',
  'ESC',
  '',
  6,
  '-',
  false,
  1,
  0,
  'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa'
);

-- Config 2: Sequencial Por Ano (REGISTRO CIVIL - Tenant 1)
INSERT INTO configuracao_numeracao (
  id,
  tenant_id,
  competencia_id,
  tipo,
  prefixo,
  sufixo,
  digitos,
  separador,
  incluir_ano,
  formato_ano,
  proximo_numero,
  ano_atual,
  ultimo_numero_gerado,
  criado_por
) VALUES (
  'cfg00002-0000-0000-0000-000000000002',
  '11111111-1111-1111-1111-111111111111',
  'c0000002-0000-0000-0000-000000000002',
  'SEQUENCIAL_ANO',
  'RC',
  '',
  5,
  '/',
  true,
  'YYYY',
  1,
  2025,
  0,
  'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa'
);

-- Config 3: Por Livro (IMÓVEIS - Tenant 1)
INSERT INTO configuracao_numeracao (
  id,
  tenant_id,
  competencia_id,
  tipo,
  prefixo,
  sufixo,
  digitos,
  separador,
  incluir_ano,
  formato_ano,
  proximo_numero,
  ano_atual,
  criado_por
) VALUES (
  'cfg00003-0000-0000-0000-000000000003',
  '11111111-1111-1111-1111-111111111111',
  'c0000003-0000-0000-0000-000000000003',
  'POR_LIVRO',
  '',
  '',
  4,
  '/',
  true,
  'YYYY',
  1,
  2025,
  'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa'
);

-- Config 4: Sequencial Simples (NOTAS - Tenant 2 - Isolamento)
INSERT INTO configuracao_numeracao (
  id,
  tenant_id,
  competencia_id,
  tipo,
  prefixo,
  digitos,
  separador,
  proximo_numero,
  criado_por
) VALUES (
  'cfg00004-0000-0000-0000-000000000004',
  '22222222-2222-2222-2222-222222222222',
  'c0000004-0000-0000-0000-000000000004',
  'SEQUENCIAL_SIMPLES',
  'DOC',
  6,
  '-',
  1,
  'cccccccc-cccc-cccc-cccc-cccccccccccc'
);

-- Config 5: Manual (Para testes específicos)
INSERT INTO configuracao_numeracao (
  id,
  tenant_id,
  competencia_id,
  tipo,
  digitos,
  proximo_numero,
  criado_por
) VALUES (
  'cfg00005-0000-0000-0000-000000000005',
  '11111111-1111-1111-1111-111111111111',
  'c0000001-0000-0000-0000-000000000001',
  'MANUAL',
  6,
  1,
  'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa'
);

-- Config 6: Com sufixo (Para testes de formatação)
INSERT INTO configuracao_numeracao (
  id,
  tenant_id,
  competencia_id,
  tipo,
  prefixo,
  sufixo,
  digitos,
  separador,
  proximo_numero,
  criado_por
) VALUES (
  'cfg00006-0000-0000-0000-000000000006',
  '11111111-1111-1111-1111-111111111111',
  'c0000002-0000-0000-0000-000000000002',
  'SEQUENCIAL_SIMPLES',
  'PROC',
  'BR',
  4,
  '-',
  1,
  'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa'
);
```

---

## Dados de Teste - Séries

### Arquivo: `test/fixtures/sql/04-insert-series.sql`

```sql
-- =====================================================
-- MASSA DE TESTE: Séries (Livros)
-- =====================================================

-- Séries da competência IMÓVEIS (Tenant 1)
INSERT INTO series (id, tenant_id, competencia_id, codigo, nome, descricao, ordem, ativo) VALUES
('s0000001-0000-0000-0000-000000000001',
 '11111111-1111-1111-1111-111111111111',
 'c0000003-0000-0000-0000-000000000003',
 'LIV-2',
 'Livro 2 - Registro Geral',
 'Registro de matrículas imobiliárias',
 1,
 true);

INSERT INTO series (id, tenant_id, competencia_id, codigo, nome, descricao, ordem, ativo) VALUES
('s0000002-0000-0000-0000-000000000002',
 '11111111-1111-1111-1111-111111111111',
 'c0000003-0000-0000-0000-000000000003',
 'LIV-3',
 'Livro 3 - Registro Auxiliar',
 'Registro de documentos e averbações',
 2,
 true);

INSERT INTO series (id, tenant_id, competencia_id, codigo, nome, descricao, ordem, ativo) VALUES
('s0000003-0000-0000-0000-000000000003',
 '11111111-1111-1111-1111-111111111111',
 'c0000003-0000-0000-0000-000000000003',
 'LIV-4',
 'Livro 4 - Indicador Pessoal',
 'Índice alfabético de proprietários',
 3,
 true);

-- Séries da competência NOTAS (Tenant 1)
INSERT INTO series (id, tenant_id, competencia_id, codigo, nome, ordem, ativo) VALUES
('s0000004-0000-0000-0000-000000000004',
 '11111111-1111-1111-1111-111111111111',
 'c0000001-0000-0000-0000-000000000001',
 'LN',
 'Livro de Notas',
 1,
 true);

INSERT INTO series (id, tenant_id, competencia_id, codigo, nome, ordem, ativo) VALUES
('s0000005-0000-0000-0000-000000000005',
 '11111111-1111-1111-1111-111111111111',
 'c0000001-0000-0000-0000-000000000001',
 'LP',
 'Livro de Procurações',
 2,
 true);

-- =====================================================
-- Configurações de numeração por série
-- =====================================================

-- Config série: Livro 2 (Imóveis)
INSERT INTO configuracao_numeracao_serie (
  id,
  tenant_id,
  serie_id,
  config_base_id,
  prefixo,
  proximo_numero,
  ultimo_numero_gerado
) VALUES (
  'cfgs0001-0000-0000-0000-000000000001',
  '11111111-1111-1111-1111-111111111111',
  's0000001-0000-0000-0000-000000000001',
  'cfg00003-0000-0000-0000-000000000003',
  'MAT',
  1,
  0
);

-- Config série: Livro 3 (Imóveis)
INSERT INTO configuracao_numeracao_serie (
  id,
  tenant_id,
  serie_id,
  config_base_id,
  prefixo,
  proximo_numero,
  ultimo_numero_gerado
) VALUES (
  'cfgs0002-0000-0000-0000-000000000002',
  '11111111-1111-1111-1111-111111111111',
  's0000002-0000-0000-0000-000000000002',
  'cfg00003-0000-0000-0000-000000000003',
  'AVB',
  1,
  0
);

-- Config série: Livro de Notas
INSERT INTO configuracao_numeracao_serie (
  id,
  tenant_id,
  serie_id,
  config_base_id,
  prefixo,
  proximo_numero,
  ultimo_numero_gerado
) VALUES (
  'cfgs0003-0000-0000-0000-000000000003',
  '11111111-1111-1111-1111-111111111111',
  's0000004-0000-0000-0000-000000000004',
  'cfg00003-0000-0000-0000-000000000003',
  'LN',
  523,
  522
);

-- Config série: Livro de Procurações
INSERT INTO configuracao_numeracao_serie (
  id,
  tenant_id,
  serie_id,
  config_base_id,
  prefixo,
  proximo_numero,
  ultimo_numero_gerado
) VALUES (
  'cfgs0004-0000-0000-0000-000000000004',
  '11111111-1111-1111-1111-111111111111',
  's0000005-0000-0000-0000-000000000005',
  'cfg00003-0000-0000-0000-000000000003',
  'LP',
  89,
  88
);
```

---

## Dados de Teste - Histórico

### Arquivo: `test/fixtures/sql/05-insert-historico.sql`

```sql
-- =====================================================
-- MASSA DE TESTE: Histórico de Numeração
-- =====================================================

-- Histórico: Sequencial Simples (NOTAS)
INSERT INTO historico_numeracao (
  tenant_id,
  competencia_id,
  numero_formatado,
  numero_sequencial,
  tipo,
  gerado_por
) VALUES
('11111111-1111-1111-1111-111111111111', 'c0000001-0000-0000-0000-000000000001', 'ESC-000001', 1, 'GERACAO_AUTOMATICA', 'bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb'),
('11111111-1111-1111-1111-111111111111', 'c0000001-0000-0000-0000-000000000001', 'ESC-000002', 2, 'GERACAO_AUTOMATICA', 'bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb'),
('11111111-1111-1111-1111-111111111111', 'c0000001-0000-0000-0000-000000000001', 'ESC-000003', 3, 'GERACAO_AUTOMATICA', 'bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb'),
-- Lacuna intencional (4 pulado)
('11111111-1111-1111-1111-111111111111', 'c0000001-0000-0000-0000-000000000001', 'ESC-000005', 5, 'GERACAO_AUTOMATICA', 'bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb'),
('11111111-1111-1111-1111-111111111111', 'c0000001-0000-0000-0000-000000000001', 'ESC-000006', 6, 'GERACAO_AUTOMATICA', 'bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb');

-- Histórico: Sequencial Por Ano (REGISTRO CIVIL)
INSERT INTO historico_numeracao (
  tenant_id,
  competencia_id,
  numero_formatado,
  numero_sequencial,
  ano,
  tipo,
  gerado_por
) VALUES
('11111111-1111-1111-1111-111111111111', 'c0000002-0000-0000-0000-000000000002', 'RC/2025/00001', 1, 2025, 'GERACAO_AUTOMATICA', 'bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb'),
('11111111-1111-1111-1111-111111111111', 'c0000002-0000-0000-0000-000000000002', 'RC/2025/00002', 2, 2025, 'GERACAO_AUTOMATICA', 'bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb'),
('11111111-1111-1111-1111-111111111111', 'c0000002-0000-0000-0000-000000000002', 'RC/2025/00003', 3, 2025, 'GERACAO_AUTOMATICA', 'bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb');

-- Histórico: Por Livro (IMÓVEIS - Livro 2)
INSERT INTO historico_numeracao (
  tenant_id,
  competencia_id,
  serie_id,
  numero_formatado,
  numero_sequencial,
  ano,
  tipo,
  gerado_por
) VALUES
('11111111-1111-1111-1111-111111111111', 'c0000003-0000-0000-0000-000000000003', 's0000001-0000-0000-0000-000000000001', 'MAT/2025/0001', 1, 2025, 'GERACAO_AUTOMATICA', 'bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb'),
('11111111-1111-1111-1111-111111111111', 'c0000003-0000-0000-0000-000000000003', 's0000001-0000-0000-0000-000000000001', 'MAT/2025/0002', 2, 2025, 'GERACAO_AUTOMATICA', 'bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb'),
('11111111-1111-1111-1111-111111111111', 'c0000003-0000-0000-0000-000000000003', 's0000001-0000-0000-0000-000000000001', 'MAT/2025/0003', 3, 2025, 'GERACAO_AUTOMATICA', 'bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb');

-- Histórico: Por Livro (IMÓVEIS - Livro 3)
INSERT INTO historico_numeracao (
  tenant_id,
  competencia_id,
  serie_id,
  numero_formatado,
  numero_sequencial,
  ano,
  tipo,
  gerado_por
) VALUES
('11111111-1111-1111-1111-111111111111', 'c0000003-0000-0000-0000-000000000003', 's0000002-0000-0000-0000-000000000002', 'AVB/2025/0001', 1, 2025, 'GERACAO_AUTOMATICA', 'bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb'),
('11111111-1111-1111-1111-111111111111', 'c0000003-0000-0000-0000-000000000003', 's0000002-0000-0000-0000-000000000002', 'AVB/2025/0002', 2, 2025, 'GERACAO_AUTOMATICA', 'bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb');

-- =====================================================
-- Reservas de Numeração
-- =====================================================

-- Reserva Ativa
INSERT INTO reserva_numeracao (
  id,
  tenant_id,
  competencia_id,
  numero_inicial,
  numero_final,
  quantidade,
  motivo,
  validade,
  status,
  numeros_utilizados,
  reservado_por
) VALUES (
  'res00001-0000-0000-0000-000000000001',
  '11111111-1111-1111-1111-111111111111',
  'c0000001-0000-0000-0000-000000000001',
  10,
  19,
  10,
  'Trabalho offline - cartório auxiliar',
  '2025-12-31',
  'ATIVA',
  3,
  'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa'
);

-- Reserva Expirada (motivo da lacuna no histórico)
INSERT INTO reserva_numeracao (
  id,
  tenant_id,
  competencia_id,
  numero_inicial,
  numero_final,
  quantidade,
  motivo,
  validade,
  status,
  numeros_utilizados,
  reservado_por
) VALUES (
  'res00002-0000-0000-0000-000000000002',
  '11111111-1111-1111-1111-111111111111',
  'c0000001-0000-0000-0000-000000000001',
  4,
  4,
  1,
  'Reserva para processo específico',
  '2025-11-30',
  'EXPIRADA',
  0,
  'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa'
);

-- Registrar números da reserva no histórico
INSERT INTO historico_numeracao (
  tenant_id,
  competencia_id,
  numero_formatado,
  numero_sequencial,
  tipo,
  reserva_id,
  gerado_por
) VALUES
('11111111-1111-1111-1111-111111111111', 'c0000001-0000-0000-0000-000000000001', 'ESC-000010', 10, 'RESERVA', 'res00001-0000-0000-0000-000000000001', 'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa'),
('11111111-1111-1111-1111-111111111111', 'c0000001-0000-0000-0000-000000000001', 'ESC-000011', 11, 'RESERVA', 'res00001-0000-0000-0000-000000000001', 'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa'),
('11111111-1111-1111-1111-111111111111', 'c0000001-0000-0000-0000-000000000001', 'ESC-000012', 12, 'RESERVA', 'res00001-0000-0000-0000-000000000001', 'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa');

-- =====================================================
-- Correções de Numeração
-- =====================================================

-- Correção: Avançar contador
INSERT INTO correcao_numeracao (
  id,
  tenant_id,
  competencia_id,
  tipo_correcao,
  valor_anterior,
  valor_novo,
  justificativa,
  risco,
  executado_por
) VALUES (
  'cor00001-0000-0000-0000-000000000001',
  '11111111-1111-1111-1111-111111111111',
  'c0000002-0000-0000-0000-000000000002',
  'AVANCAR_CONTADOR',
  500,
  600,
  'Migração de sistema legado - reservar faixa 501-600 para uso manual',
  'BAIXO',
  'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa'
);

-- Registrar correção na auditoria
INSERT INTO auditoria_numeracao (
  tenant_id,
  entidade,
  entidade_id,
  acao,
  dados_anteriores,
  dados_novos,
  nivel,
  usuario_id
) VALUES (
  '11111111-1111-1111-1111-111111111111',
  'configuracao_numeracao',
  'cfg00002-0000-0000-0000-000000000002',
  'CORRECAO_NUMERACAO',
  '{"proximo_numero": 500}',
  '{"proximo_numero": 600, "motivo": "Migração de sistema legado"}',
  'CRITICO',
  'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa'
);
```

---

## Scripts de Cleanup

### Arquivo: `test/fixtures/sql/99-cleanup.sql`

```sql
-- =====================================================
-- CLEANUP: Limpar dados de teste
-- =====================================================

-- Ordem de deleção respeitando foreign keys

DELETE FROM auditoria_numeracao;
DELETE FROM correcao_numeracao;
DELETE FROM reserva_numeracao;
DELETE FROM historico_numeracao;
DELETE FROM configuracao_numeracao_serie;
DELETE FROM configuracao_numeracao;
DELETE FROM series;
DELETE FROM competencias;
DELETE FROM usuarios;
DELETE FROM tenants;

-- Reset sequences (se aplicável)
-- ALTER SEQUENCE ... RESTART WITH 1;
```

---

## Scripts Utilitários

### Arquivo: `test/fixtures/sql/utils-queries.sql`

```sql
-- =====================================================
-- QUERIES ÚTEIS PARA TESTES
-- =====================================================

-- Verificar isolamento de tenants
SELECT
  t.nome AS tenant,
  c.nome AS competencia,
  COUNT(h.id) AS total_numeros
FROM tenants t
JOIN competencias c ON c.tenant_id = t.id
LEFT JOIN historico_numeracao h ON h.competencia_id = c.id
GROUP BY t.id, t.nome, c.id, c.nome
ORDER BY t.nome, c.nome;

-- Identificar lacunas na numeração
WITH numeros AS (
  SELECT
    competencia_id,
    numero_sequencial,
    LAG(numero_sequencial) OVER (PARTITION BY competencia_id ORDER BY numero_sequencial) AS numero_anterior
  FROM historico_numeracao
  WHERE tenant_id = '11111111-1111-1111-1111-111111111111'
)
SELECT
  competencia_id,
  numero_anterior + 1 AS lacuna_inicio,
  numero_sequencial - 1 AS lacuna_fim
FROM numeros
WHERE numero_sequencial - numero_anterior > 1
ORDER BY competencia_id, lacuna_inicio;

-- Verificar performance de lock
EXPLAIN ANALYZE
SELECT * FROM configuracao_numeracao
WHERE tenant_id = '11111111-1111-1111-1111-111111111111'
  AND competencia_id = 'c0000001-0000-0000-0000-000000000001'
FOR UPDATE;

-- Verificar unicidade de números
SELECT
  tenant_id,
  competencia_id,
  numero_formatado,
  COUNT(*) AS total
FROM historico_numeracao
GROUP BY tenant_id, competencia_id, numero_formatado
HAVING COUNT(*) > 1;

-- Estatísticas de reservas
SELECT
  status,
  COUNT(*) AS total,
  SUM(quantidade) AS total_numeros,
  SUM(numeros_utilizados) AS numeros_usados
FROM reserva_numeracao
WHERE tenant_id = '11111111-1111-1111-1111-111111111111'
GROUP BY status;

-- Auditoria de correções
SELECT
  c.tipo_correcao,
  c.valor_anterior,
  c.valor_novo,
  c.justificativa,
  u.nome AS executado_por,
  c.executado_em
FROM correcao_numeracao c
JOIN usuarios u ON u.id = c.executado_por
WHERE c.tenant_id = '11111111-1111-1111-1111-111111111111'
ORDER BY c.executado_em DESC;
```

---

## TypeScript Fixtures

### Arquivo: `test/fixtures/data/numeracao.fixture.ts`

```typescript
export const TenantsFixture = {
  tenant1: {
    id: '11111111-1111-1111-1111-111111111111',
    nome: 'Cartório de Notas e Registro 1º Ofício',
    cnpj: '12.345.678/0001-90',
    ativo: true,
  },
  tenant2: {
    id: '22222222-2222-2222-2222-222222222222',
    nome: 'Cartório de Registro de Imóveis 2º Ofício',
    cnpj: '98.765.432/0001-10',
    ativo: true,
  },
};

export const UsuariosFixture = {
  adminTenant1: {
    id: 'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa',
    tenantId: '11111111-1111-1111-1111-111111111111',
    email: 'admin@cartorio1.com',
    nome: 'Administrador Principal',
    perfil: 'ADMIN',
  },
  operadorTenant1: {
    id: 'bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb',
    tenantId: '11111111-1111-1111-1111-111111111111',
    email: 'operador@cartorio1.com',
    nome: 'João Operador Silva',
    perfil: 'OPERADOR',
  },
};

export const CompetenciasFixture = {
  notas: {
    id: 'c0000001-0000-0000-0000-000000000001',
    tenantId: '11111111-1111-1111-1111-111111111111',
    codigo: 'NOTAS',
    nome: 'Tabelionato de Notas',
  },
  registroCivil: {
    id: 'c0000002-0000-0000-0000-000000000002',
    tenantId: '11111111-1111-1111-1111-111111111111',
    codigo: 'REGISTRO_CIVIL',
    nome: 'Registro Civil de Pessoas Naturais',
  },
  imoveis: {
    id: 'c0000003-0000-0000-0000-000000000003',
    tenantId: '11111111-1111-1111-1111-111111111111',
    codigo: 'IMOVEIS',
    nome: 'Registro de Imóveis',
  },
};

export const ConfiguracoesNumeracaoFixture = {
  sequencialSimples: {
    id: 'cfg00001-0000-0000-0000-000000000001',
    tenantId: '11111111-1111-1111-1111-111111111111',
    competenciaId: 'c0000001-0000-0000-0000-000000000001',
    tipo: 'SEQUENCIAL_SIMPLES',
    prefixo: 'ESC',
    digitos: 6,
    separador: '-',
    proximoNumero: 1,
  },
  sequencialAno: {
    id: 'cfg00002-0000-0000-0000-000000000002',
    tenantId: '11111111-1111-1111-1111-111111111111',
    competenciaId: 'c0000002-0000-0000-0000-000000000002',
    tipo: 'SEQUENCIAL_ANO',
    prefixo: 'RC',
    digitos: 5,
    separador: '/',
    incluirAno: true,
    formatoAno: 'YYYY',
    anoAtual: 2025,
    proximoNumero: 1,
  },
  porLivro: {
    id: 'cfg00003-0000-0000-0000-000000000003',
    tenantId: '11111111-1111-1111-1111-111111111111',
    competenciaId: 'c0000003-0000-0000-0000-000000000003',
    tipo: 'POR_LIVRO',
    digitos: 4,
    separador: '/',
    incluirAno: true,
    formatoAno: 'YYYY',
    proximoNumero: 1,
  },
};
```

---

## Resumo de Massa de Teste

### Dados Criados
- **Tenants:** 3 (2 produtivos + 1 teste)
- **Usuários:** 3 (2 admins + 1 operador)
- **Competências:** 4 (3 em tenant1 + 1 em tenant2)
- **Configurações:** 6 tipos diferentes
- **Séries:** 5 livros diferentes
- **Histórico:** ~20 registros com lacunas intencionais
- **Reservas:** 2 (1 ativa + 1 expirada)
- **Correções:** 1 exemplo

### Cobertura de Cenários
- Sequencial simples
- Sequencial por ano
- Por livro/série
- Manual
- Com prefixo/sufixo
- Isolamento multi-tenant
- Lacunas na numeração
- Reservas ativas e expiradas
- Correções auditadas

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Claude Code | Versão inicial |
