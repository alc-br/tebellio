# Massa de Teste Backend - RF005

**Versão:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF005 - Gestão de Séries (Acervos)
**Tipo:** SQL Seeds e Fixtures
**Status:** Planejamento

---

## Estrutura do Banco de Dados

### Tabela: series

```sql
CREATE TABLE series (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  competencia_id UUID NOT NULL REFERENCES competencias(id) ON DELETE CASCADE,
  codigo VARCHAR(20) NOT NULL,
  nome VARCHAR(100) NOT NULL,
  descricao TEXT,
  tipo VARCHAR(20) NOT NULL CHECK (tipo IN ('SEDE', 'DISTRITO', 'ARQUIVO', 'INCORPORADO', 'ESPECIAL')),
  status VARCHAR(20) NOT NULL DEFAULT 'ATIVO' CHECK (status IN ('ATIVO', 'INATIVO')),
  is_padrao BOOLEAN NOT NULL DEFAULT false,
  cor VARCHAR(7),
  responsavel_id UUID REFERENCES usuarios(id) ON DELETE SET NULL,
  metadata JSONB,
  observacoes TEXT,
  criado_em TIMESTAMP NOT NULL DEFAULT NOW(),
  criado_por UUID REFERENCES usuarios(id),
  atualizado_em TIMESTAMP NOT NULL DEFAULT NOW(),
  atualizado_por UUID REFERENCES usuarios(id),
  desativado_em TIMESTAMP,
  desativado_por UUID REFERENCES usuarios(id),
  motivo_desativacao TEXT,
  UNIQUE (competencia_id, codigo),
  CHECK (length(codigo) <= 20),
  CHECK (length(nome) <= 100)
);

CREATE INDEX idx_series_competencia ON series(competencia_id);
CREATE INDEX idx_series_status ON series(status);
CREATE INDEX idx_series_tipo ON series(tipo);
CREATE INDEX idx_series_padrao ON series(competencia_id, is_padrao) WHERE is_padrao = true;
```

### Tabela: series_estatisticas (View Materializada)

```sql
CREATE MATERIALIZED VIEW series_estatisticas AS
SELECT
  s.id as serie_id,
  COUNT(l.id) as total_livros,
  COUNT(l.id) FILTER (WHERE l.status = 'ABERTO') as livros_abertos,
  COUNT(l.id) FILTER (WHERE l.status = 'ENCERRADO') as livros_encerrados,
  MAX(a.data_lavratura) as ultimo_ato
FROM series s
LEFT JOIN livros l ON l.serie_id = s.id
LEFT JOIN atos a ON a.livro_id = l.id
GROUP BY s.id;

CREATE UNIQUE INDEX idx_series_estatisticas_serie ON series_estatisticas(serie_id);

-- Refresh automático via trigger
CREATE OR REPLACE FUNCTION refresh_series_estatisticas()
RETURNS TRIGGER AS $$
BEGIN
  REFRESH MATERIALIZED VIEW CONCURRENTLY series_estatisticas;
  RETURN NULL;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trigger_refresh_estatisticas_after_livro
AFTER INSERT OR UPDATE OR DELETE ON livros
FOR EACH STATEMENT
EXECUTE FUNCTION refresh_series_estatisticas();
```

### Tabela: series_transferencias

```sql
CREATE TABLE series_transferencias (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  serie_origem_id UUID NOT NULL REFERENCES series(id),
  serie_destino_id UUID NOT NULL REFERENCES series(id),
  motivo TEXT NOT NULL,
  opcoes JSONB,
  observacoes TEXT,
  total_livros_transferidos INTEGER NOT NULL,
  realizado_em TIMESTAMP NOT NULL DEFAULT NOW(),
  realizado_por UUID NOT NULL REFERENCES usuarios(id),
  revertido_em TIMESTAMP,
  revertido_por UUID REFERENCES usuarios(id),
  CHECK (serie_origem_id != serie_destino_id)
);

CREATE INDEX idx_transferencias_origem ON series_transferencias(serie_origem_id);
CREATE INDEX idx_transferencias_destino ON series_transferencias(serie_destino_id);
CREATE INDEX idx_transferencias_data ON series_transferencias(realizado_em);
```

### Tabela: livros_historico

```sql
CREATE TABLE livros_historico (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  livro_id UUID NOT NULL REFERENCES livros(id) ON DELETE CASCADE,
  tipo_evento VARCHAR(50) NOT NULL,
  serie_anterior_id UUID REFERENCES series(id),
  serie_nova_id UUID REFERENCES series(id),
  transferencia_id UUID REFERENCES series_transferencias(id),
  dados_anteriores JSONB,
  dados_novos JSONB,
  motivo TEXT,
  realizado_em TIMESTAMP NOT NULL DEFAULT NOW(),
  realizado_por UUID NOT NULL REFERENCES usuarios(id)
);

CREATE INDEX idx_livros_historico_livro ON livros_historico(livro_id);
CREATE INDEX idx_livros_historico_tipo ON livros_historico(tipo_evento);
CREATE INDEX idx_livros_historico_data ON livros_historico(realizado_em);
```

---

## Massa de Dados Base

### Script 01: Usuários de Teste

```sql
-- Limpar dados existentes
TRUNCATE usuarios CASCADE;

-- Administrador do sistema
INSERT INTO usuarios (id, nome, email, senha, role, status, criado_em) VALUES
('usr-admin-001', 'João Silva', 'joao.silva@cartorio.com.br', '$2b$10$XYZ...', 'ADMIN', 'ATIVO', NOW()),
('usr-user-002', 'Maria Santos', 'maria.santos@cartorio.com.br', '$2b$10$ABC...', 'USER', 'ATIVO', NOW()),
('usr-user-003', 'Pedro Oliveira', 'pedro.oliveira@cartorio.com.br', '$2b$10$DEF...', 'USER', 'ATIVO', NOW()),
('usr-escrev-004', 'Ana Costa', 'ana.costa@cartorio.com.br', '$2b$10$GHI...', 'ESCREVENTE', 'ATIVO', NOW());
```

### Script 02: Competências de Teste

```sql
-- Limpar dados existentes
TRUNCATE competencias CASCADE;

-- Competências básicas
INSERT INTO competencias (id, codigo, nome, tipo, status, cns, uf, municipio, criado_em, criado_por) VALUES
('comp-notas-001', 'NOTAS', 'Tabelionato de Notas', 'NOTAS', 'ATIVO', '123456', 'SP', 'São Paulo', NOW(), 'usr-admin-001'),
('comp-civil-001', 'CIVIL', 'Registro Civil', 'CIVIL', 'ATIVO', '789012', 'SP', 'São Paulo', NOW(), 'usr-admin-001'),
('comp-imoveis-001', 'IMOVEIS', 'Registro de Imóveis', 'IMOVEIS', 'ATIVO', '345678', 'SP', 'São Paulo', NOW(), 'usr-admin-001');
```

### Script 03: Séries Completas para Testes

```sql
-- Limpar dados existentes
TRUNCATE series CASCADE;

-- ==============================================
-- COMPETÊNCIA NOTAS - Cenário Completo
-- ==============================================

-- Série SEDE (Padrão)
INSERT INTO series (
  id, competencia_id, codigo, nome, descricao, tipo, status, is_padrao, cor, responsavel_id,
  criado_em, criado_por, atualizado_em
) VALUES (
  'serie-notas-sede',
  'comp-notas-001',
  'SEDE',
  'Série Principal',
  'Acervo principal do cartório de notas',
  'SEDE',
  'ATIVO',
  true,
  '#4CAF50',
  'usr-admin-001',
  '2024-01-15 10:00:00',
  'usr-admin-001',
  '2024-01-15 10:00:00'
);

-- Série DISTRITO
INSERT INTO series (
  id, competencia_id, codigo, nome, descricao, tipo, status, is_padrao, cor, responsavel_id,
  metadata,
  criado_em, criado_por, atualizado_em
) VALUES (
  'serie-notas-distrito',
  'comp-notas-001',
  'DIST-VILA-NOVA',
  'Distrito de Vila Nova',
  'Acervo do distrito anexado em 2010',
  'DISTRITO',
  'ATIVO',
  false,
  '#2196F3',
  'usr-user-002',
  '{"nomeDistrito": "Vila Nova", "dataAnexacao": "2010-05-20", "portaria": "Portaria CNJ 123/2010"}'::jsonb,
  '2024-03-10 11:00:00',
  'usr-admin-001',
  '2024-03-10 11:00:00'
);

-- Série ARQUIVO (Inativa)
INSERT INTO series (
  id, competencia_id, codigo, nome, descricao, tipo, status, is_padrao, cor,
  criado_em, criado_por, atualizado_em, desativado_em, desativado_por, motivo_desativacao
) VALUES (
  'serie-notas-arquivo',
  'comp-notas-001',
  'ARQUIVO',
  'Arquivo Histórico',
  'Livros arquivados e findos antes de 2000',
  'ARQUIVO',
  'INATIVO',
  false,
  '#9E9E9E',
  '2024-01-15 10:30:00',
  'usr-admin-001',
  '2024-12-31 10:00:00',
  '2024-12-31 10:00:00',
  'usr-admin-001',
  'Arquivamento permanente de acervo histórico'
);

-- Série INCORPORADO
INSERT INTO series (
  id, competencia_id, codigo, nome, descricao, tipo, status, is_padrao, cor, responsavel_id,
  metadata,
  criado_em, criado_por, atualizado_em
) VALUES (
  'serie-notas-inc2of',
  'comp-notas-001',
  'INC-2OFICIO',
  'Incorporação 2º Ofício',
  'Acervo incorporado do 2º Ofício de Notas extinto',
  'INCORPORADO',
  'ATIVO',
  false,
  '#FF9800',
  'usr-escrev-004',
  '{"cartorioOrigem": "2º Ofício de Notas de São Paulo", "cnsOrigem": "654321", "dataIncorporacao": "2022-08-15", "motivo": "Extinção por aposentadoria do titular"}'::jsonb,
  '2022-08-20 09:00:00',
  'usr-admin-001',
  '2022-08-20 09:00:00'
);

-- Série ESPECIAL
INSERT INTO series (
  id, competencia_id, codigo, nome, descricao, tipo, status, is_padrao, cor,
  criado_em, criado_por, atualizado_em
) VALUES (
  'serie-notas-especial',
  'comp-notas-001',
  'ESPECIAL-VISTOS',
  'Livro Especial de Vistos',
  'Livro especial para registro de vistos consulares',
  'ESPECIAL',
  'ATIVO',
  false,
  '#9C27B0',
  '2024-06-01 14:00:00',
  'usr-admin-001',
  '2024-06-01 14:00:00'
);

-- ==============================================
-- COMPETÊNCIA CIVIL - Cenário Básico
-- ==============================================

INSERT INTO series (
  id, competencia_id, codigo, nome, descricao, tipo, status, is_padrao, cor,
  criado_em, criado_por
) VALUES
(
  'serie-civil-sede',
  'comp-civil-001',
  'SEDE',
  'Sede Principal',
  'Sede do Registro Civil',
  'SEDE',
  'ATIVO',
  true,
  '#4CAF50',
  NOW(),
  'usr-admin-001'
),
(
  'serie-civil-distrito',
  'comp-civil-001',
  'DIST-CENTRO',
  'Distrito Centro',
  'Distrito do centro da cidade',
  'DISTRITO',
  'ATIVO',
  false,
  '#2196F3',
  NOW(),
  'usr-admin-001'
);

-- ==============================================
-- COMPETÊNCIA IMÓVEIS - Cenário Mínimo
-- ==============================================

INSERT INTO series (
  id, competencia_id, codigo, nome, descricao, tipo, status, is_padrao, cor,
  criado_em, criado_por
) VALUES (
  'serie-imoveis-sede',
  'comp-imoveis-001',
  'SEDE',
  'Sede Principal',
  'Sede do Registro de Imóveis',
  'SEDE',
  'ATIVO',
  true,
  '#4CAF50',
  NOW(),
  'usr-admin-001'
);
```

### Script 04: Livros para Testes

```sql
-- Limpar dados existentes
TRUNCATE livros CASCADE;

-- Livros da SÉRIE SEDE (NOTAS)
INSERT INTO livros (id, serie_id, numero, tipo, folhas_total, folhas_utilizadas, status, data_abertura, criado_em) VALUES
('livro-001', 'serie-notas-sede', '001', 'Notas', 100, 45, 'ABERTO', '2024-01-15', NOW()),
('livro-002', 'serie-notas-sede', '002', 'Notas', 100, 89, 'ABERTO', '2024-06-10', NOW()),
('livro-003', 'serie-notas-sede', '001', 'Procurações', 100, 67, 'ABERTO', '2024-01-20', NOW()),
('livro-004', 'serie-notas-sede', '001', 'Autenticações', 200, 123, 'ABERTO', '2024-02-01', NOW()),
('livro-005', 'serie-notas-sede', '000', 'Notas', 100, 100, 'ENCERRADO', '2023-01-10', NOW());

-- Livros da SÉRIE DISTRITO
INSERT INTO livros (id, serie_id, numero, tipo, folhas_total, folhas_utilizadas, status, data_abertura, criado_em) VALUES
('livro-010', 'serie-notas-distrito', '001', 'Notas', 100, 32, 'ABERTO', '2024-03-15', NOW()),
('livro-011', 'serie-notas-distrito', '001', 'Procurações', 100, 18, 'ABERTO', '2024-03-20', NOW());

-- Livros da SÉRIE ARQUIVO (Inativa)
INSERT INTO livros (id, serie_id, numero, tipo, folhas_total, folhas_utilizadas, status, data_abertura, data_encerramento, criado_em) VALUES
('livro-020', 'serie-notas-arquivo', '001', 'Notas', 100, 100, 'ENCERRADO', '1950-01-01', '1960-12-31', NOW()),
('livro-021', 'serie-notas-arquivo', '002', 'Notas', 100, 100, 'ENCERRADO', '1961-01-01', '1970-12-31', NOW()),
('livro-022', 'serie-notas-arquivo', '003', 'Notas', 100, 100, 'ENCERRADO', '1971-01-01', '1980-12-31', NOW());

-- Livros da SÉRIE INCORPORADO
INSERT INTO livros (id, serie_id, numero, tipo, folhas_total, folhas_utilizadas, status, data_abertura, criado_em, observacoes) VALUES
('livro-030', 'serie-notas-inc2of', '001', 'Notas', 100, 55, 'ABERTO', '2022-09-01', NOW(), 'Livro do antigo 2º Ofício'),
('livro-031', 'serie-notas-inc2of', '015', 'Notas', 100, 100, 'ENCERRADO', '2020-01-01', NOW(), 'Livro histórico do 2º Ofício');
```

### Script 05: Atos para Estatísticas

```sql
-- Limpar dados existentes
TRUNCATE atos CASCADE;

-- Atos no Livro 001 (SEDE)
INSERT INTO atos (id, livro_id, numero, tipo, data_lavratura, folha_inicio, folha_fim, valor, parte_1, status, criado_em) VALUES
('ato-001', 'livro-001', '001', 'ESCRITURA_COMPRA_VENDA', '2024-01-16 10:00:00', 1, 2, 250000.00, 'João Comprador', 'LAVRADO', NOW()),
('ato-002', 'livro-001', '002', 'PROCURACAO', '2024-01-17 11:30:00', 3, 3, 150.00, 'Maria Outorgante', 'LAVRADO', NOW()),
('ato-003', 'livro-001', '003', 'ESCRITURA_COMPRA_VENDA', '2025-11-30 14:30:00', 4, 5, 180000.00, 'Pedro Silva', 'LAVRADO', NOW());

-- Atos no Livro 010 (DISTRITO)
INSERT INTO atos (id, livro_id, numero, tipo, data_lavratura, folha_inicio, folha_fim, valor, parte_1, status, criado_em) VALUES
('ato-010', 'livro-010', '001', 'ESCRITURA_COMPRA_VENDA', '2024-03-16 09:00:00', 1, 2, 120000.00, 'Ana Compradora', 'LAVRADO', NOW()),
('ato-011', 'livro-010', '002', 'PROCURACAO', '2025-11-25 09:15:00', 3, 3, 150.00, 'Carlos Outorgante', 'LAVRADO', NOW());

-- Atualizar view materializada
REFRESH MATERIALIZED VIEW CONCURRENTLY series_estatisticas;
```

---

## Cenários Específicos

### Cenário 01: Teste de Criação com Código Duplicado

```sql
-- Série existente
INSERT INTO series (id, competencia_id, codigo, nome, tipo, criado_em, criado_por) VALUES
('serie-dup-test', 'comp-notas-001', 'DUPLICADO', 'Série Original', 'SEDE', NOW(), 'usr-admin-001');

-- Tentativa de criar com mesmo código (deve falhar)
-- INSERT INTO series (id, competencia_id, codigo, nome, tipo, criado_em, criado_por) VALUES
-- ('serie-dup-test-2', 'comp-notas-001', 'DUPLICADO', 'Série Nova', 'SEDE', NOW(), 'usr-admin-001');
-- Erro esperado: duplicate key value violates unique constraint "series_competencia_id_codigo_key"
```

### Cenário 02: Teste de Série Padrão Única

```sql
-- Criar competência isolada
INSERT INTO competencias (id, codigo, nome, tipo, status, criado_em, criado_por) VALUES
('comp-test-padrao', 'TEST-PADRAO', 'Teste Série Padrão', 'NOTAS', 'ATIVO', NOW(), 'usr-admin-001');

-- Primeira série padrão
INSERT INTO series (id, competencia_id, codigo, nome, tipo, is_padrao, criado_em, criado_por) VALUES
('serie-padrao-1', 'comp-test-padrao', 'S1', 'Primeira Padrão', 'SEDE', true, NOW(), 'usr-admin-001');

-- Segunda série padrão (deve desmarcar a primeira)
INSERT INTO series (id, competencia_id, codigo, nome, tipo, is_padrao, criado_em, criado_por) VALUES
('serie-padrao-2', 'comp-test-padrao', 'S2', 'Segunda Padrão', 'SEDE', true, NOW(), 'usr-admin-001');

-- Verificar que apenas uma é padrão
-- SELECT COUNT(*) FROM series WHERE competencia_id = 'comp-test-padrao' AND is_padrao = true;
-- Deve retornar: 1 (implementar via trigger ou na aplicação)
```

### Cenário 03: Desativar Série com Livros Abertos

```sql
-- Série com livros abertos
INSERT INTO series (id, competencia_id, codigo, nome, tipo, status, criado_em, criado_por) VALUES
('serie-com-livros', 'comp-notas-001', 'COM-LIVROS', 'Série com Livros Abertos', 'SEDE', 'ATIVO', NOW(), 'usr-admin-001');

INSERT INTO livros (id, serie_id, numero, tipo, folhas_total, folhas_utilizadas, status, data_abertura, criado_em) VALUES
('livro-aberto-1', 'serie-com-livros', '001', 'Notas', 100, 50, 'ABERTO', NOW(), NOW()),
('livro-aberto-2', 'serie-com-livros', '002', 'Notas', 100, 30, 'ABERTO', NOW(), NOW());

-- Query para validar antes de desativar
SELECT
  s.id,
  s.codigo,
  COUNT(l.id) as total_livros_abertos
FROM series s
LEFT JOIN livros l ON l.serie_id = s.id AND l.status = 'ABERTO'
WHERE s.id = 'serie-com-livros'
GROUP BY s.id, s.codigo;
-- Se COUNT > 0, bloquear desativação
```

### Cenário 04: Transferência de Livros

```sql
-- Preparar séries para transferência
INSERT INTO series (id, competencia_id, codigo, nome, tipo, status, criado_em, criado_por) VALUES
('serie-origem-transf', 'comp-notas-001', 'ORIGEM-T', 'Série Origem Transfer', 'SEDE', 'ATIVO', NOW(), 'usr-admin-001'),
('serie-destino-transf', 'comp-notas-001', 'DESTINO-T', 'Série Destino Transfer', 'DISTRITO', 'ATIVO', NOW(), 'usr-admin-001');

-- Livros para transferir
INSERT INTO livros (id, serie_id, numero, tipo, folhas_total, folhas_utilizadas, status, data_abertura, criado_em) VALUES
('livro-transf-1', 'serie-origem-transf', '010', 'Notas', 100, 40, 'ABERTO', NOW(), NOW()),
('livro-transf-2', 'serie-origem-transf', '011', 'Notas', 100, 25, 'ABERTO', NOW(), NOW());

-- Executar transferência (na aplicação)
BEGIN;

-- 1. Criar registro de transferência
INSERT INTO series_transferencias (
  id, serie_origem_id, serie_destino_id, motivo, total_livros_transferidos,
  realizado_em, realizado_por
) VALUES (
  'transf-001',
  'serie-origem-transf',
  'serie-destino-transf',
  'Reorganização do acervo',
  2,
  NOW(),
  'usr-admin-001'
);

-- 2. Atualizar série dos livros
UPDATE livros
SET serie_id = 'serie-destino-transf'
WHERE id IN ('livro-transf-1', 'livro-transf-2');

-- 3. Registrar histórico para cada livro
INSERT INTO livros_historico (livro_id, tipo_evento, serie_anterior_id, serie_nova_id, transferencia_id, motivo, realizado_em, realizado_por)
SELECT
  id as livro_id,
  'TRANSFERENCIA' as tipo_evento,
  'serie-origem-transf' as serie_anterior_id,
  'serie-destino-transf' as serie_nova_id,
  'transf-001' as transferencia_id,
  'Reorganização do acervo' as motivo,
  NOW() as realizado_em,
  'usr-admin-001' as realizado_por
FROM livros
WHERE id IN ('livro-transf-1', 'livro-transf-2');

-- 4. Atualizar estatísticas
REFRESH MATERIALIZED VIEW CONCURRENTLY series_estatisticas;

COMMIT;
```

### Cenário 05: Última Série Ativa

```sql
-- Competência com apenas uma série ativa
INSERT INTO competencias (id, codigo, nome, tipo, status, criado_em, criado_por) VALUES
('comp-unica-serie', 'UNICA', 'Competência Única Série', 'NOTAS', 'ATIVO', NOW(), 'usr-admin-001');

INSERT INTO series (id, competencia_id, codigo, nome, tipo, status, criado_em, criado_por) VALUES
('serie-unica-ativa', 'comp-unica-serie', 'UNICA', 'Única Série Ativa', 'SEDE', 'ATIVO', NOW(), 'usr-admin-001'),
('serie-inativa-1', 'comp-unica-serie', 'INATIVA-1', 'Série Inativa 1', 'ARQUIVO', 'INATIVO', NOW(), 'usr-admin-001');

-- Query para validar antes de desativar
SELECT COUNT(*) as total_ativas
FROM series
WHERE competencia_id = 'comp-unica-serie'
  AND status = 'ATIVO'
  AND id != 'serie-unica-ativa';
-- Se total_ativas = 0, bloquear desativação
```

---

## Fixtures para Testes Unitários

### Fixture 01: Serie Básica

```typescript
export const serieBasicaFixture = {
  id: 'serie-fixture-001',
  competenciaId: 'comp-notas-001',
  codigo: 'FIXTURE-BASICA',
  nome: 'Série Fixture Básica',
  descricao: 'Descrição da série de teste',
  tipo: 'SEDE',
  status: 'ATIVO',
  isPadrao: false,
  cor: '#4CAF50',
  responsavelId: null,
  metadata: null,
  observacoes: null,
  criadoEm: new Date('2024-01-15T10:00:00Z'),
  criadoPor: 'usr-admin-001',
  atualizadoEm: new Date('2024-01-15T10:00:00Z'),
  atualizadoPor: null,
  desativadoEm: null,
  desativadoPor: null,
  motivoDesativacao: null
};
```

### Fixture 02: Série com Metadata

```typescript
export const serieDistritoFixture = {
  id: 'serie-fixture-distrito',
  competenciaId: 'comp-notas-001',
  codigo: 'FIXTURE-DISTRITO',
  nome: 'Distrito Fixture',
  tipo: 'DISTRITO',
  status: 'ATIVO',
  isPadrao: false,
  metadata: {
    nomeDistrito: 'Distrito Teste',
    dataAnexacao: '2020-01-01',
    portaria: 'Portaria Teste 001/2020'
  },
  criadoEm: new Date('2024-01-15T10:00:00Z'),
  criadoPor: 'usr-admin-001'
};

export const serieIncorporadoFixture = {
  id: 'serie-fixture-incorporado',
  competenciaId: 'comp-notas-001',
  codigo: 'FIXTURE-INC',
  nome: 'Incorporado Fixture',
  tipo: 'INCORPORADO',
  status: 'ATIVO',
  isPadrao: false,
  metadata: {
    cartorioOrigem: 'Cartório Teste',
    cnsOrigem: '999999',
    dataIncorporacao: '2022-01-01',
    motivo: 'Extinção para testes'
  },
  criadoEm: new Date('2024-01-15T10:00:00Z'),
  criadoPor: 'usr-admin-001'
};
```

### Fixture 03: Série com Estatísticas

```typescript
export const serieComEstatisticasFixture = {
  ...serieBasicaFixture,
  id: 'serie-fixture-stats',
  estatisticas: {
    totalLivros: 10,
    livrosAbertos: 3,
    livrosEncerrados: 7,
    ultimoAto: new Date('2025-11-30T14:30:00Z')
  }
};
```

### Fixture 04: Série Inativa

```typescript
export const serieInativaFixture = {
  ...serieBasicaFixture,
  id: 'serie-fixture-inativa',
  codigo: 'FIXTURE-INATIVA',
  status: 'INATIVO',
  desativadoEm: new Date('2024-12-01T10:00:00Z'),
  desativadoPor: 'usr-admin-001',
  motivoDesativacao: 'Teste de desativação'
};
```

---

## Queries Úteis para Testes

### Query 01: Verificar Integridade da Série Padrão

```sql
-- Deve retornar apenas 1 linha por competência
SELECT
  competencia_id,
  COUNT(*) as total_series_padrao
FROM series
WHERE is_padrao = true
GROUP BY competencia_id
HAVING COUNT(*) > 1;
-- Se retornar linhas, há problema de integridade
```

### Query 02: Estatísticas Completas de Séries

```sql
SELECT
  s.id,
  s.codigo,
  s.nome,
  s.tipo,
  s.status,
  s.is_padrao,
  COALESCE(e.total_livros, 0) as total_livros,
  COALESCE(e.livros_abertos, 0) as livros_abertos,
  COALESCE(e.livros_encerrados, 0) as livros_encerrados,
  e.ultimo_ato
FROM series s
LEFT JOIN series_estatisticas e ON e.serie_id = s.id
WHERE s.competencia_id = 'comp-notas-001'
ORDER BY s.codigo;
```

### Query 03: Histórico de Transferências

```sql
SELECT
  t.id,
  t.realizado_em,
  so.codigo as serie_origem_codigo,
  so.nome as serie_origem_nome,
  sd.codigo as serie_destino_codigo,
  sd.nome as serie_destino_nome,
  t.total_livros_transferidos,
  t.motivo,
  u.nome as realizado_por_nome
FROM series_transferencias t
JOIN series so ON so.id = t.serie_origem_id
JOIN series sd ON sd.id = t.serie_destino_id
JOIN usuarios u ON u.id = t.realizado_por
ORDER BY t.realizado_em DESC;
```

### Query 04: Livros Órfãos (sem série válida)

```sql
-- Não deve retornar nenhuma linha
SELECT
  l.id,
  l.numero,
  l.tipo,
  l.serie_id
FROM livros l
LEFT JOIN series s ON s.id = l.serie_id
WHERE s.id IS NULL;
```

### Query 05: Séries Candidatas a Desativação

```sql
-- Séries sem livros abertos
SELECT
  s.id,
  s.codigo,
  s.nome,
  s.status,
  COUNT(l.id) FILTER (WHERE l.status = 'ABERTO') as livros_abertos
FROM series s
LEFT JOIN livros l ON l.serie_id = s.id
WHERE s.status = 'ATIVO'
GROUP BY s.id, s.codigo, s.nome, s.status
HAVING COUNT(l.id) FILTER (WHERE l.status = 'ABERTO') = 0;
```

---

## Scripts de Limpeza

### Limpar Todos os Dados de Teste

```sql
-- Ordem importa por causa das foreign keys
TRUNCATE atos CASCADE;
TRUNCATE livros_historico CASCADE;
TRUNCATE series_transferencias CASCADE;
TRUNCATE livros CASCADE;
TRUNCATE series CASCADE;
TRUNCATE competencias CASCADE;
TRUNCATE usuarios CASCADE;

-- Resetar sequences (se houver)
-- ALTER SEQUENCE series_id_seq RESTART WITH 1;
```

### Limpar Apenas Séries de uma Competência

```sql
DELETE FROM series WHERE competencia_id = 'comp-notas-001';
-- Cascade vai deletar livros, atos, transferências relacionadas
```

---

## Performance e Índices

### Análise de Performance

```sql
-- Verificar uso de índices
EXPLAIN ANALYZE
SELECT * FROM series
WHERE competencia_id = 'comp-notas-001'
  AND status = 'ATIVO';

-- Deve usar: idx_series_competencia
```

### Estatísticas das Tabelas

```sql
-- Atualizar estatísticas
ANALYZE series;
ANALYZE livros;
ANALYZE series_transferencias;

-- Verificar tamanho das tabelas
SELECT
  schemaname,
  tablename,
  pg_size_pretty(pg_total_relation_size(schemaname||'.'||tablename)) AS size
FROM pg_tables
WHERE tablename IN ('series', 'livros', 'atos', 'series_transferencias')
ORDER BY pg_total_relation_size(schemaname||'.'||tablename) DESC;
```

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Testing | Versão inicial |
