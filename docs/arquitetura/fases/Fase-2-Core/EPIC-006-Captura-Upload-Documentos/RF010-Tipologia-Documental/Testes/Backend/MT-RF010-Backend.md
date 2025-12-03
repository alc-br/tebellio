# Massa de Teste Backend - RF010

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF010 - Tipologia Documental
**TC Relacionado:** TC-RF010-Backend
**Tipo:** Backend (API)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Tipologias Ato de Livro | 5 | MT-TIPO-ATO-01 a MT-TIPO-ATO-05 |
| Tipologias Documento Pasta | 5 | MT-TIPO-PASTA-01 a MT-TIPO-PASTA-05 |
| Metadados | 6 | MT-METADADO-01 a MT-METADADO-06 |
| Competencias | 3 | MT-COMPETENCIA-01 a MT-COMPETENCIA-03 |
| Documentos | 4 | MT-DOC-01 a MT-DOC-04 |
| Usuarios | 2 | MT-USER-ADMIN, MT-USER-OPERADOR |

---

## Tipologias - Ato de Livro

### MT-TIPO-ATO-01 - Ato de Nascimento

| Campo | Valor |
|-------|-------|
| **ID** | MT-TIPO-ATO-01 |
| **UUID** | 650e8400-e29b-41d4-a716-446655440001 |
| **Tenant** | 550e8400-e29b-41d4-a716-446655440000 |
| **Codigo** | ATO_NASCIMENTO |
| **Nome** | Ato de Nascimento |
| **Categoria** | ATO_LIVRO |
| **Ativo** | true |

```sql
INSERT INTO tipologias (id, tenant_id, codigo, nome, categoria, descricao, ativo, created_at)
VALUES (
  '650e8400-e29b-41d4-a716-446655440001',
  '550e8400-e29b-41d4-a716-446655440000',
  'ATO_NASCIMENTO',
  'Ato de Nascimento',
  'ATO_LIVRO',
  'Registro de nascimento civil',
  true,
  NOW()
);
```

---

### MT-TIPO-ATO-02 - Ato de Casamento

| Campo | Valor |
|-------|-------|
| **ID** | MT-TIPO-ATO-02 |
| **UUID** | 650e8400-e29b-41d4-a716-446655440002 |
| **Codigo** | ATO_CASAMENTO |
| **Nome** | Ato de Casamento |
| **Categoria** | ATO_LIVRO |

```sql
INSERT INTO tipologias (id, tenant_id, codigo, nome, categoria, descricao, ativo, created_at)
VALUES (
  '650e8400-e29b-41d4-a716-446655440002',
  '550e8400-e29b-41d4-a716-446655440000',
  'ATO_CASAMENTO',
  'Ato de Casamento',
  'ATO_LIVRO',
  'Registro de casamento civil',
  true,
  NOW()
);
```

---

### MT-TIPO-ATO-03 - Ato de Obito

| Campo | Valor |
|-------|-------|
| **ID** | MT-TIPO-ATO-03 |
| **UUID** | 650e8400-e29b-41d4-a716-446655440003 |
| **Codigo** | ATO_OBITO |
| **Nome** | Ato de Obito |
| **Categoria** | ATO_LIVRO |

```sql
INSERT INTO tipologias (id, tenant_id, codigo, nome, categoria, descricao, ativo, created_at)
VALUES (
  '650e8400-e29b-41d4-a716-446655440003',
  '550e8400-e29b-41d4-a716-446655440000',
  'ATO_OBITO',
  'Ato de Obito',
  'ATO_LIVRO',
  'Registro de obito civil',
  true,
  NOW()
);
```

---

### MT-TIPO-ATO-04 - Escritura Publica

| Campo | Valor |
|-------|-------|
| **ID** | MT-TIPO-ATO-04 |
| **UUID** | 650e8400-e29b-41d4-a716-446655440004 |
| **Codigo** | ESCRITURA_PUBLICA |
| **Nome** | Escritura Publica |
| **Categoria** | ATO_LIVRO |

```sql
INSERT INTO tipologias (id, tenant_id, codigo, nome, categoria, descricao, ativo, created_at)
VALUES (
  '650e8400-e29b-41d4-a716-446655440004',
  '550e8400-e29b-41d4-a716-446655440000',
  'ESCRITURA_PUBLICA',
  'Escritura Publica',
  'ATO_LIVRO',
  'Escritura publica de notas',
  true,
  NOW()
);
```

---

### MT-TIPO-ATO-05 - Procuracao

| Campo | Valor |
|-------|-------|
| **ID** | MT-TIPO-ATO-05 |
| **UUID** | 650e8400-e29b-41d4-a716-446655440005 |
| **Codigo** | PROCURACAO |
| **Nome** | Procuracao |
| **Categoria** | ATO_LIVRO |

```sql
INSERT INTO tipologias (id, tenant_id, codigo, nome, categoria, descricao, ativo, created_at)
VALUES (
  '650e8400-e29b-41d4-a716-446655440005',
  '550e8400-e29b-41d4-a716-446655440000',
  'PROCURACAO',
  'Procuracao',
  'ATO_LIVRO',
  'Procuracao publica',
  true,
  NOW()
);
```

---

## Tipologias - Documento de Pasta

### MT-TIPO-PASTA-01 - Documento de Identidade

| Campo | Valor |
|-------|-------|
| **ID** | MT-TIPO-PASTA-01 |
| **UUID** | 650e8400-e29b-41d4-a716-446655440011 |
| **Codigo** | DOC_IDENTIDADE |
| **Nome** | Documento de Identidade |
| **Categoria** | DOCUMENTO_PASTA |
| **Tempo Retencao** | 5 anos |

```sql
INSERT INTO tipologias (id, tenant_id, codigo, nome, categoria, descricao, tempo_retencao_anos, ativo, created_at)
VALUES (
  '650e8400-e29b-41d4-a716-446655440011',
  '550e8400-e29b-41d4-a716-446655440000',
  'DOC_IDENTIDADE',
  'Documento de Identidade',
  'DOCUMENTO_PASTA',
  'RG, CPF, CNH, etc',
  5,
  true,
  NOW()
);
```

---

### MT-TIPO-PASTA-02 - Comprovante de Residencia

| Campo | Valor |
|-------|-------|
| **ID** | MT-TIPO-PASTA-02 |
| **UUID** | 650e8400-e29b-41d4-a716-446655440012 |
| **Codigo** | DOC_COMPROVANTE |
| **Nome** | Comprovante de Residencia |
| **Categoria** | DOCUMENTO_PASTA |

```sql
INSERT INTO tipologias (id, tenant_id, codigo, nome, categoria, descricao, tempo_retencao_anos, ativo, created_at)
VALUES (
  '650e8400-e29b-41d4-a716-446655440012',
  '550e8400-e29b-41d4-a716-446655440000',
  'DOC_COMPROVANTE',
  'Comprovante de Residencia',
  'DOCUMENTO_PASTA',
  'Conta de luz, agua, gas, etc',
  2,
  true,
  NOW()
);
```

---

### MT-TIPO-PASTA-03 - Certidao

| Campo | Valor |
|-------|-------|
| **ID** | MT-TIPO-PASTA-03 |
| **UUID** | 650e8400-e29b-41d4-a716-446655440013 |
| **Codigo** | DOC_CERTIDAO |
| **Nome** | Certidao |
| **Categoria** | DOCUMENTO_PASTA |

```sql
INSERT INTO tipologias (id, tenant_id, codigo, nome, categoria, descricao, tempo_retencao_anos, ativo, created_at)
VALUES (
  '650e8400-e29b-41d4-a716-446655440013',
  '550e8400-e29b-41d4-a716-446655440000',
  'DOC_CERTIDAO',
  'Certidao',
  'DOCUMENTO_PASTA',
  'Certidoes de outros cartorios',
  10,
  true,
  NOW()
);
```

---

### MT-TIPO-PASTA-04 - Correspondencia

| Campo | Valor |
|-------|-------|
| **ID** | MT-TIPO-PASTA-04 |
| **UUID** | 650e8400-e29b-41d4-a716-446655440014 |
| **Codigo** | DOC_CORRESPONDENCIA |
| **Nome** | Correspondencia |
| **Categoria** | DOCUMENTO_PASTA |

```sql
INSERT INTO tipologias (id, tenant_id, codigo, nome, categoria, descricao, tempo_retencao_anos, ativo, created_at)
VALUES (
  '650e8400-e29b-41d4-a716-446655440014',
  '550e8400-e29b-41d4-a716-446655440000',
  'DOC_CORRESPONDENCIA',
  'Correspondencia',
  'DOCUMENTO_PASTA',
  'Oficios, comunicados',
  3,
  true,
  NOW()
);
```

---

### MT-TIPO-PASTA-05 - Anexo

| Campo | Valor |
|-------|-------|
| **ID** | MT-TIPO-PASTA-05 |
| **UUID** | 650e8400-e29b-41d4-a716-446655440015 |
| **Codigo** | DOC_ANEXO |
| **Nome** | Anexo |
| **Categoria** | DOCUMENTO_PASTA |

```sql
INSERT INTO tipologias (id, tenant_id, codigo, nome, categoria, descricao, tempo_retencao_anos, ativo, created_at)
VALUES (
  '650e8400-e29b-41d4-a716-446655440015',
  '550e8400-e29b-41d4-a716-446655440000',
  'DOC_ANEXO',
  'Anexo',
  'DOCUMENTO_PASTA',
  'Documentos anexos a atos',
  7,
  true,
  NOW()
);
```

---

## Metadados

### MT-METADADO-01 - Numero de Protocolo (Texto)

| Campo | Valor |
|-------|-------|
| **ID** | MT-METADADO-01 |
| **Campo** | numero_protocolo |
| **Tipo** | texto |
| **Obrigatorio** | true |
| **Mascara** | ####/#### |

```json
{
  "campo": "numero_protocolo",
  "tipo": "texto",
  "obrigatorio": true,
  "descricao": "Numero do protocolo de entrada",
  "mascara": "####/####",
  "ordem": 1
}
```

---

### MT-METADADO-02 - Estado Civil (Select)

| Campo | Valor |
|-------|-------|
| **ID** | MT-METADADO-02 |
| **Campo** | estado_civil |
| **Tipo** | select |
| **Opcoes** | ["Solteiro", "Casado", "Divorciado", "Viuvo"] |

```json
{
  "campo": "estado_civil",
  "tipo": "select",
  "obrigatorio": true,
  "descricao": "Estado civil do declarante",
  "opcoes": ["Solteiro", "Casado", "Divorciado", "Viuvo"],
  "ordem": 2
}
```

---

### MT-METADADO-03 - Data de Nascimento (Data)

| Campo | Valor |
|-------|-------|
| **ID** | MT-METADADO-03 |
| **Campo** | data_nascimento |
| **Tipo** | data |
| **Obrigatorio** | true |

```json
{
  "campo": "data_nascimento",
  "tipo": "data",
  "obrigatorio": true,
  "descricao": "Data de nascimento",
  "formato": "DD/MM/YYYY",
  "ordem": 3
}
```

---

### MT-METADADO-04 - CPF (Numero)

| Campo | Valor |
|-------|-------|
| **ID** | MT-METADADO-04 |
| **Campo** | cpf |
| **Tipo** | texto |
| **Mascara** | ###.###.###-## |

```json
{
  "campo": "cpf",
  "tipo": "texto",
  "obrigatorio": false,
  "descricao": "CPF do declarante",
  "mascara": "###.###.###-##",
  "validacao": "cpf",
  "ordem": 4
}
```

---

### MT-METADADO-05 - Testemunhas (Multi-Select)

| Campo | Valor |
|-------|-------|
| **ID** | MT-METADADO-05 |
| **Campo** | testemunhas |
| **Tipo** | multi-select |
| **Minimo** | 2 |

```json
{
  "campo": "testemunhas",
  "tipo": "multi-select",
  "obrigatorio": true,
  "descricao": "Testemunhas do ato",
  "min_selections": 2,
  "max_selections": 5,
  "ordem": 5
}
```

---

### MT-METADADO-06 - Observacoes (Textarea)

| Campo | Valor |
|-------|-------|
| **ID** | MT-METADADO-06 |
| **Campo** | observacoes |
| **Tipo** | texto |
| **Obrigatorio** | false |

```json
{
  "campo": "observacoes",
  "tipo": "texto",
  "obrigatorio": false,
  "descricao": "Observacoes adicionais",
  "multiline": true,
  "max_length": 500,
  "ordem": 6
}
```

---

## Competencias

### MT-COMPETENCIA-01 - Registro Civil

| Campo | Valor |
|-------|-------|
| **ID** | MT-COMPETENCIA-01 |
| **UUID** | 750e8400-e29b-41d4-a716-446655440001 |
| **Nome** | Registro Civil |
| **Codigo** | REGISTRO_CIVIL |

```sql
INSERT INTO competencias (id, tenant_id, nome, codigo, ativo, created_at)
VALUES (
  '750e8400-e29b-41d4-a716-446655440001',
  '550e8400-e29b-41d4-a716-446655440000',
  'Registro Civil',
  'REGISTRO_CIVIL',
  true,
  NOW()
);
```

---

### MT-COMPETENCIA-02 - Notas

| Campo | Valor |
|-------|-------|
| **ID** | MT-COMPETENCIA-02 |
| **UUID** | 750e8400-e29b-41d4-a716-446655440002 |
| **Nome** | Notas |
| **Codigo** | NOTAS |

```sql
INSERT INTO competencias (id, tenant_id, nome, codigo, ativo, created_at)
VALUES (
  '750e8400-e29b-41d4-a716-446655440002',
  '550e8400-e29b-41d4-a716-446655440000',
  'Notas',
  'NOTAS',
  true,
  NOW()
);
```

---

### MT-COMPETENCIA-03 - Protesto

| Campo | Valor |
|-------|-------|
| **ID** | MT-COMPETENCIA-03 |
| **UUID** | 750e8400-e29b-41d4-a716-446655440003 |
| **Nome** | Protesto |
| **Codigo** | PROTESTO |

```sql
INSERT INTO competencias (id, tenant_id, nome, codigo, ativo, created_at)
VALUES (
  '750e8400-e29b-41d4-a716-446655440003',
  '550e8400-e29b-41d4-a716-446655440000',
  'Protesto',
  'PROTESTO',
  true,
  NOW()
);
```

---

## Associacoes Tipologia-Competencia

```sql
-- Ato de Nascimento -> Registro Civil
INSERT INTO tipologia_competencia (tipologia_id, competencia_id, created_at)
VALUES (
  '650e8400-e29b-41d4-a716-446655440001',
  '750e8400-e29b-41d4-a716-446655440001',
  NOW()
);

-- Ato de Casamento -> Registro Civil
INSERT INTO tipologia_competencia (tipologia_id, competencia_id, created_at)
VALUES (
  '650e8400-e29b-41d4-a716-446655440002',
  '750e8400-e29b-41d4-a716-446655440001',
  NOW()
);

-- Escritura Publica -> Notas
INSERT INTO tipologia_competencia (tipologia_id, competencia_id, created_at)
VALUES (
  '650e8400-e29b-41d4-a716-446655440004',
  '750e8400-e29b-41d4-a716-446655440002',
  NOW()
);

-- Procuracao -> Notas
INSERT INTO tipologia_competencia (tipologia_id, competencia_id, created_at)
VALUES (
  '650e8400-e29b-41d4-a716-446655440005',
  '750e8400-e29b-41d4-a716-446655440002',
  NOW()
);
```

---

## Metadados Associados a Tipologias

```sql
-- Metadados para Ato de Nascimento
UPDATE tipologias
SET metadados_config = '[
  {
    "campo": "nome_nascido",
    "tipo": "texto",
    "obrigatorio": true,
    "descricao": "Nome completo do nascido"
  },
  {
    "campo": "data_nascimento",
    "tipo": "data",
    "obrigatorio": true,
    "descricao": "Data de nascimento"
  },
  {
    "campo": "nome_mae",
    "tipo": "texto",
    "obrigatorio": true,
    "descricao": "Nome completo da mae"
  },
  {
    "campo": "nome_pai",
    "tipo": "texto",
    "obrigatorio": false,
    "descricao": "Nome completo do pai"
  }
]'::jsonb
WHERE id = '650e8400-e29b-41d4-a716-446655440001';

-- Metadados para Ato de Casamento
UPDATE tipologias
SET metadados_config = '[
  {
    "campo": "nome_nubente1",
    "tipo": "texto",
    "obrigatorio": true,
    "descricao": "Nome do primeiro nubente"
  },
  {
    "campo": "nome_nubente2",
    "tipo": "texto",
    "obrigatorio": true,
    "descricao": "Nome do segundo nubente"
  },
  {
    "campo": "regime_bens",
    "tipo": "select",
    "obrigatorio": true,
    "opcoes": ["Comunhao Parcial", "Comunhao Universal", "Separacao Total", "Participacao Final"],
    "descricao": "Regime de bens"
  }
]'::jsonb
WHERE id = '650e8400-e29b-41d4-a716-446655440002';
```

---

## Documentos de Teste

### MT-DOC-01 - Documento de Pasta

| Campo | Valor |
|-------|-------|
| **ID** | MT-DOC-01 |
| **UUID** | 850e8400-e29b-41d4-a716-446655440001 |
| **Tipologia** | MT-TIPO-PASTA-02 (Comprovante) |
| **Status** | Ativo |

```sql
INSERT INTO documentos (id, tenant_id, tipologia_id, nome, status, created_at)
VALUES (
  '850e8400-e29b-41d4-a716-446655440001',
  '550e8400-e29b-41d4-a716-446655440000',
  '650e8400-e29b-41d4-a716-446655440012',
  'Comprovante de Residencia - Joao Silva',
  'ATIVO',
  NOW()
);
```

---

### MT-DOC-02 - Ato Assinado (Nao Conversivel)

| Campo | Valor |
|-------|-------|
| **ID** | MT-DOC-02 |
| **UUID** | 850e8400-e29b-41d4-a716-446655440002 |
| **Tipologia** | MT-TIPO-ATO-01 (Nascimento) |
| **Assinado** | true |

```sql
INSERT INTO documentos (id, tenant_id, tipologia_id, nome, status, assinado, created_at)
VALUES (
  '850e8400-e29b-41d4-a716-446655440002',
  '550e8400-e29b-41d4-a716-446655440000',
  '650e8400-e29b-41d4-a716-446655440001',
  'Ato de Nascimento - Maria Santos',
  'ATIVO',
  true,
  NOW()
);
```

---

## Scripts de Setup

### Script Completo de Setup

```sql
-- ================================================
-- MASSA DE TESTE - RF010 Backend
-- ================================================

-- Limpar dados existentes
DELETE FROM tipologia_competencia WHERE tipologia_id IN (
  SELECT id FROM tipologias WHERE tenant_id = '550e8400-e29b-41d4-a716-446655440000'
);
DELETE FROM documentos WHERE tenant_id = '550e8400-e29b-41d4-a716-446655440000';
DELETE FROM tipologias WHERE tenant_id = '550e8400-e29b-41d4-a716-446655440000';
DELETE FROM competencias WHERE tenant_id = '550e8400-e29b-41d4-a716-446655440000';

-- Inserir Competencias
INSERT INTO competencias (id, tenant_id, nome, codigo, ativo, created_at) VALUES
('750e8400-e29b-41d4-a716-446655440001', '550e8400-e29b-41d4-a716-446655440000', 'Registro Civil', 'REGISTRO_CIVIL', true, NOW()),
('750e8400-e29b-41d4-a716-446655440002', '550e8400-e29b-41d4-a716-446655440000', 'Notas', 'NOTAS', true, NOW()),
('750e8400-e29b-41d4-a716-446655440003', '550e8400-e29b-41d4-a716-446655440000', 'Protesto', 'PROTESTO', true, NOW());

-- Inserir Tipologias Ato de Livro
INSERT INTO tipologias (id, tenant_id, codigo, nome, categoria, descricao, ativo, created_at) VALUES
('650e8400-e29b-41d4-a716-446655440001', '550e8400-e29b-41d4-a716-446655440000', 'ATO_NASCIMENTO', 'Ato de Nascimento', 'ATO_LIVRO', 'Registro de nascimento civil', true, NOW()),
('650e8400-e29b-41d4-a716-446655440002', '550e8400-e29b-41d4-a716-446655440000', 'ATO_CASAMENTO', 'Ato de Casamento', 'ATO_LIVRO', 'Registro de casamento civil', true, NOW()),
('650e8400-e29b-41d4-a716-446655440003', '550e8400-e29b-41d4-a716-446655440000', 'ATO_OBITO', 'Ato de Obito', 'ATO_LIVRO', 'Registro de obito civil', true, NOW()),
('650e8400-e29b-41d4-a716-446655440004', '550e8400-e29b-41d4-a716-446655440000', 'ESCRITURA_PUBLICA', 'Escritura Publica', 'ATO_LIVRO', 'Escritura publica de notas', true, NOW()),
('650e8400-e29b-41d4-a716-446655440005', '550e8400-e29b-41d4-a716-446655440000', 'PROCURACAO', 'Procuracao', 'ATO_LIVRO', 'Procuracao publica', true, NOW());

-- Inserir Tipologias Documento Pasta
INSERT INTO tipologias (id, tenant_id, codigo, nome, categoria, descricao, tempo_retencao_anos, ativo, created_at) VALUES
('650e8400-e29b-41d4-a716-446655440011', '550e8400-e29b-41d4-a716-446655440000', 'DOC_IDENTIDADE', 'Documento de Identidade', 'DOCUMENTO_PASTA', 'RG, CPF, CNH, etc', 5, true, NOW()),
('650e8400-e29b-41d4-a716-446655440012', '550e8400-e29b-41d4-a716-446655440000', 'DOC_COMPROVANTE', 'Comprovante de Residencia', 'DOCUMENTO_PASTA', 'Conta de luz, agua, gas, etc', 2, true, NOW()),
('650e8400-e29b-41d4-a716-446655440013', '550e8400-e29b-41d4-a716-446655440000', 'DOC_CERTIDAO', 'Certidao', 'DOCUMENTO_PASTA', 'Certidoes de outros cartorios', 10, true, NOW()),
('650e8400-e29b-41d4-a716-446655440014', '550e8400-e29b-41d4-a716-446655440000', 'DOC_CORRESPONDENCIA', 'Correspondencia', 'DOCUMENTO_PASTA', 'Oficios, comunicados', 3, true, NOW()),
('650e8400-e29b-41d4-a716-446655440015', '550e8400-e29b-41d4-a716-446655440000', 'DOC_ANEXO', 'Anexo', 'DOCUMENTO_PASTA', 'Documentos anexos a atos', 7, true, NOW());

-- Associar Tipologias a Competencias
INSERT INTO tipologia_competencia (tipologia_id, competencia_id, created_at) VALUES
('650e8400-e29b-41d4-a716-446655440001', '750e8400-e29b-41d4-a716-446655440001', NOW()),
('650e8400-e29b-41d4-a716-446655440002', '750e8400-e29b-41d4-a716-446655440001', NOW()),
('650e8400-e29b-41d4-a716-446655440004', '750e8400-e29b-41d4-a716-446655440002', NOW()),
('650e8400-e29b-41d4-a716-446655440005', '750e8400-e29b-41d4-a716-446655440002', NOW());
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-TIPO-ATO-01 | TC-BE-01, TC-BE-04 | Tipologia principal de testes |
| MT-TIPO-PASTA-01 | TC-BE-06, TC-BE-07 | Documento de pasta |
| MT-METADADO-01 | TC-BE-13 | Metadado texto |
| MT-METADADO-02 | TC-BE-14 | Metadado select |
| MT-COMPETENCIA-02 | TC-BE-19 | Associacao com tipologia |
| MT-DOC-01 | TC-BE-23 | Conversao de tipo |
| MT-DOC-02 | TC-BE-24 | Ato assinado (nao conversivel) |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
