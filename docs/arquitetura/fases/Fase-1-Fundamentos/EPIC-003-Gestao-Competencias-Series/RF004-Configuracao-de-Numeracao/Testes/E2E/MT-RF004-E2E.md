# Massa de Teste E2E - RF004

**Versão:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF004 - Configuração de Numeração
**Tipo:** Seeds & Fixtures for E2E Tests

---

## Índice

1. [Seeds do Banco de Dados](#seeds-do-banco-de-dados)
2. [Fixtures Cypress](#fixtures-cypress)
3. [Scripts de Setup](#scripts-de-setup)
4. [Dados de Teste por Cenário](#dados-de-teste-por-cenário)
5. [Scripts de Limpeza](#scripts-de-limpeza)

---

## Seeds do Banco de Dados

### Arquivo: `test/e2e/seeds/01-tenants.sql`

```sql
-- =====================================================
-- E2E SEEDS: Tenants
-- =====================================================

INSERT INTO tenants (id, nome, cnpj, ativo) VALUES
('e2e-tenant-1', 'Cartório E2E - 1º Ofício', '11.111.111/0001-11', true),
('e2e-tenant-2', 'Cartório E2E - 2º Ofício', '22.222.222/0001-22', true);
```

### Arquivo: `test/e2e/seeds/02-usuarios.sql`

```sql
-- =====================================================
-- E2E SEEDS: Usuários
-- =====================================================

INSERT INTO usuarios (id, tenant_id, email, senha_hash, nome, perfil, ativo) VALUES
-- Admin Tenant 1
('e2e-user-admin-1',
 'e2e-tenant-1',
 'admin@cartorio.com',
 '$2b$10$X7wE6KZwH5BvqhX4Y9Z1.eK1YxN5ZqRt3LvPzN8mKqWxYzT1nB2C.',
 'Admin E2E',
 'ADMIN',
 true),

-- Operador Tenant 1
('e2e-user-oper-1',
 'e2e-tenant-1',
 'operador@cartorio.com',
 '$2b$10$X7wE6KZwH5BvqhX4Y9Z1.eK1YxN5ZqRt3LvPzN8mKqWxYzT1nB2C.',
 'Operador E2E',
 'OPERADOR',
 true),

-- Admin Tenant 2
('e2e-user-admin-2',
 'e2e-tenant-2',
 'admin@cartorio2.com',
 '$2b$10$X7wE6KZwH5BvqhX4Y9Z1.eK1YxN5ZqRt3LvPzN8mKqWxYzT1nB2C.',
 'Admin E2E Tenant 2',
 'ADMIN',
 true);

-- Senha de todos: senha123
```

### Arquivo: `test/e2e/seeds/03-competencias.sql`

```sql
-- =====================================================
-- E2E SEEDS: Competências
-- =====================================================

-- Tenant 1
INSERT INTO competencias (id, tenant_id, codigo, nome, descricao, ativo, criado_por) VALUES
('e2e-comp-notas-1',
 'e2e-tenant-1',
 'NOTAS',
 'Tabelionato de Notas',
 'Escrituras públicas e procurações',
 true,
 'e2e-user-admin-1'),

('e2e-comp-civil-1',
 'e2e-tenant-1',
 'REGISTRO_CIVIL',
 'Registro Civil',
 'Nascimentos, casamentos, óbitos',
 true,
 'e2e-user-admin-1'),

('e2e-comp-imoveis-1',
 'e2e-tenant-1',
 'IMOVEIS',
 'Registro de Imóveis',
 'Matrículas e averbações',
 true,
 'e2e-user-admin-1');

-- Tenant 2
INSERT INTO competencias (id, tenant_id, codigo, nome, ativo, criado_por) VALUES
('e2e-comp-notas-2',
 'e2e-tenant-2',
 'NOTAS',
 'Tabelionato de Notas',
 true,
 'e2e-user-admin-2');
```

### Arquivo: `test/e2e/seeds/04-series.sql`

```sql
-- =====================================================
-- E2E SEEDS: Séries (Livros)
-- =====================================================

INSERT INTO series (id, tenant_id, competencia_id, codigo, nome, ordem, ativo) VALUES
-- Séries de Imóveis (Tenant 1)
('e2e-serie-livro2',
 'e2e-tenant-1',
 'e2e-comp-imoveis-1',
 'LIVRO-2',
 'Livro 2 - Registro Geral',
 1,
 true),

('e2e-serie-livro3',
 'e2e-tenant-1',
 'e2e-comp-imoveis-1',
 'LIVRO-3',
 'Livro 3 - Registro Auxiliar',
 2,
 true);
```

### Arquivo: `test/e2e/seeds/05-configuracoes.sql`

```sql
-- =====================================================
-- E2E SEEDS: Configurações de Numeração
-- =====================================================

-- Configuração para testes básicos (Tenant 1 - Notas)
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
  'e2e-config-notas-1',
  'e2e-tenant-1',
  'e2e-comp-notas-1',
  'SEQUENCIAL_SIMPLES',
  'ESC',
  6,
  '-',
  1,
  'e2e-user-admin-1'
);

-- Configuração sequencial por ano (Tenant 1 - Registro Civil)
INSERT INTO configuracao_numeracao (
  id,
  tenant_id,
  competencia_id,
  tipo,
  prefixo,
  digitos,
  separador,
  incluir_ano,
  formato_ano,
  proximo_numero,
  ano_atual,
  criado_por
) VALUES (
  'e2e-config-civil-1',
  'e2e-tenant-1',
  'e2e-comp-civil-1',
  'SEQUENCIAL_ANO',
  'RC',
  5,
  '/',
  true,
  'YYYY',
  1,
  2025,
  'e2e-user-admin-1'
);

-- Configuração por livro (Tenant 1 - Imóveis)
INSERT INTO configuracao_numeracao (
  id,
  tenant_id,
  competencia_id,
  tipo,
  digitos,
  separador,
  incluir_ano,
  formato_ano,
  proximo_numero,
  ano_atual,
  criado_por
) VALUES (
  'e2e-config-imoveis-1',
  'e2e-tenant-1',
  'e2e-comp-imoveis-1',
  'POR_LIVRO',
  4,
  '/',
  true,
  'YYYY',
  1,
  2025,
  'e2e-user-admin-1'
);

-- Configurações de série
INSERT INTO configuracao_numeracao_serie (
  id,
  tenant_id,
  serie_id,
  config_base_id,
  prefixo,
  proximo_numero
) VALUES
('e2e-config-serie-livro2',
 'e2e-tenant-1',
 'e2e-serie-livro2',
 'e2e-config-imoveis-1',
 'MAT',
 1),

('e2e-config-serie-livro3',
 'e2e-tenant-1',
 'e2e-serie-livro3',
 'e2e-config-imoveis-1',
 'AVB',
 1);

-- Configuração para Tenant 2 (isolamento)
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
  'e2e-config-notas-2',
  'e2e-tenant-2',
  'e2e-comp-notas-2',
  'SEQUENCIAL_SIMPLES',
  'ESC',
  6,
  '-',
  1,
  'e2e-user-admin-2'
);
```

---

## Fixtures Cypress

### Arquivo: `cypress/fixtures/usuarios.json`

```json
{
  "admin": {
    "email": "admin@cartorio.com",
    "senha": "senha123",
    "nome": "Admin E2E",
    "perfil": "ADMIN"
  },
  "operador": {
    "email": "operador@cartorio.com",
    "senha": "senha123",
    "nome": "Operador E2E",
    "perfil": "OPERADOR"
  },
  "adminTenant2": {
    "email": "admin@cartorio2.com",
    "senha": "senha123",
    "nome": "Admin E2E Tenant 2",
    "perfil": "ADMIN"
  }
}
```

### Arquivo: `cypress/fixtures/configuracoes-numeracao.json`

```json
{
  "sequencialSimples": {
    "tipo": "SEQUENCIAL_SIMPLES",
    "prefixo": "ESC",
    "sufixo": "",
    "digitos": 6,
    "separador": "-",
    "incluirAno": false,
    "proximoNumero": 1
  },
  "sequencialAno": {
    "tipo": "SEQUENCIAL_ANO",
    "prefixo": "RC",
    "sufixo": "",
    "digitos": 5,
    "separador": "/",
    "incluirAno": true,
    "formatoAno": "YYYY",
    "proximoNumero": 1
  },
  "porLivro": {
    "tipo": "POR_LIVRO",
    "digitos": 4,
    "separador": "/",
    "incluirAno": true,
    "formatoAno": "YYYY",
    "series": [
      {
        "serieId": "e2e-serie-livro2",
        "prefixo": "MAT",
        "proximoNumero": 1
      },
      {
        "serieId": "e2e-serie-livro3",
        "prefixo": "AVB",
        "proximoNumero": 1
      }
    ]
  },
  "manual": {
    "tipo": "MANUAL",
    "digitos": 6
  },
  "comSufixo": {
    "tipo": "SEQUENCIAL_SIMPLES",
    "prefixo": "PROC",
    "sufixo": "BR",
    "digitos": 4,
    "separador": "-",
    "proximoNumero": 1
  }
}
```

### Arquivo: `cypress/fixtures/reservas.json`

```json
{
  "reservaPadrao": {
    "quantidade": 10,
    "motivo": "Trabalho offline - cartório auxiliar",
    "validade": "2025-12-31"
  },
  "reservaPequena": {
    "quantidade": 5,
    "motivo": "Teste de reserva pequena",
    "validade": "2025-12-31"
  },
  "reservaGrande": {
    "quantidade": 100,
    "motivo": "Migração de sistema legado",
    "validade": "2025-12-31"
  }
}
```

### Arquivo: `cypress/fixtures/correcoes.json`

```json
{
  "avancarContador": {
    "tipoCorrecao": "AVANCAR_CONTADOR",
    "valorAtual": 500,
    "novoValor": 600,
    "justificativa": "Migração de sistema legado. Necessário reservar faixa 501-600 para inserção manual de documentos históricos que serão digitalizados.",
    "senha": "senha123"
  },
  "retrocederContador": {
    "tipoCorrecao": "RETROCEDER_CONTADOR",
    "valorAtual": 500,
    "novoValor": 450,
    "justificativa": "Erro de importação detectado. Números 451-500 foram gerados indevidamente e precisam ser removidos conforme autorização judicial.",
    "documentoComprobatorio": "data:application/pdf;base64,JVBERi0xLjQK...",
    "senha": "senha123"
  },
  "preencherLacuna": {
    "tipoCorrecao": "PREENCHER_LACUNA",
    "numeroInicial": 450,
    "numeroFinal": 455,
    "justificativa": "Preencher lacuna identificada no histórico de numeração conforme auditoria interna.",
    "senha": "senha123"
  }
}
```

### Arquivo: `cypress/fixtures/atos.json`

```json
{
  "escrituraCompraVenda": {
    "tipo": "Compra e Venda",
    "outorgante": "João Silva Santos",
    "outorgado": "Maria Oliveira Costa",
    "valor": "450000.00",
    "objeto": "Imóvel residencial situado na Rua das Flores, 123"
  },
  "procuracao": {
    "tipo": "Procuração",
    "outorgante": "Carlos Pereira",
    "outorgado": "Ana Paula Advogados Associados",
    "poderes": "Amplos poderes para representação judicial"
  },
  "matricula": {
    "tipo": "Matrícula",
    "serie": "LIVRO-2",
    "proprietario": "José da Silva",
    "inscricaoImobiliaria": "12.345.678-9",
    "endereco": "Rua Principal, 456"
  },
  "averbacao": {
    "tipo": "Averbação",
    "serie": "LIVRO-3",
    "matriculaVinculada": "MAT/2025/0001",
    "tipoAverbacao": "Mudança de proprietário"
  }
}
```

---

## Scripts de Setup

### Arquivo: `test/e2e/scripts/setup.ts`

```typescript
import { Client } from 'pg';
import * as fs from 'fs';
import * as path from 'path';

export async function setupE2EDatabase() {
  const client = new Client({
    host: process.env.DB_HOST || 'localhost',
    port: parseInt(process.env.DB_PORT || '5432'),
    database: process.env.DB_NAME || 'ged_e2e',
    user: process.env.DB_USER || 'postgres',
    password: process.env.DB_PASSWORD || 'postgres',
  });

  try {
    await client.connect();
    console.log('🔌 Conectado ao banco E2E');

    // Executar seeds em ordem
    const seedFiles = [
      '01-tenants.sql',
      '02-usuarios.sql',
      '03-competencias.sql',
      '04-series.sql',
      '05-configuracoes.sql',
    ];

    for (const file of seedFiles) {
      const filePath = path.join(__dirname, '../seeds', file);
      const sql = fs.readFileSync(filePath, 'utf8');

      console.log(`📥 Executando seed: ${file}`);
      await client.query(sql);
    }

    console.log('✅ Seeds executados com sucesso');
  } catch (error) {
    console.error('❌ Erro ao executar seeds:', error);
    throw error;
  } finally {
    await client.end();
  }
}

export async function resetE2EDatabase() {
  const client = new Client({
    host: process.env.DB_HOST || 'localhost',
    port: parseInt(process.env.DB_PORT || '5432'),
    database: process.env.DB_NAME || 'ged_e2e',
    user: process.env.DB_USER || 'postgres',
    password: process.env.DB_PASSWORD || 'postgres',
  });

  try {
    await client.connect();
    console.log('🗑️  Limpando banco E2E');

    // Limpar em ordem reversa (respeitar foreign keys)
    const cleanupSQL = `
      DELETE FROM auditoria_numeracao WHERE tenant_id LIKE 'e2e-%';
      DELETE FROM correcao_numeracao WHERE tenant_id LIKE 'e2e-%';
      DELETE FROM reserva_numeracao WHERE tenant_id LIKE 'e2e-%';
      DELETE FROM historico_numeracao WHERE tenant_id LIKE 'e2e-%';
      DELETE FROM configuracao_numeracao_serie WHERE tenant_id LIKE 'e2e-%';
      DELETE FROM configuracao_numeracao WHERE tenant_id LIKE 'e2e-%';
      DELETE FROM series WHERE tenant_id LIKE 'e2e-%';
      DELETE FROM competencias WHERE tenant_id LIKE 'e2e-%';
      DELETE FROM usuarios WHERE tenant_id LIKE 'e2e-%';
      DELETE FROM tenants WHERE id LIKE 'e2e-%';
    `;

    await client.query(cleanupSQL);
    console.log('✅ Banco limpo com sucesso');
  } catch (error) {
    console.error('❌ Erro ao limpar banco:', error);
    throw error;
  } finally {
    await client.end();
  }
}

// CLI
if (require.main === module) {
  const command = process.argv[2];

  if (command === 'setup') {
    setupE2EDatabase()
      .then(() => process.exit(0))
      .catch(() => process.exit(1));
  } else if (command === 'reset') {
    resetE2EDatabase()
      .then(() => setupE2EDatabase())
      .then(() => process.exit(0))
      .catch(() => process.exit(1));
  } else if (command === 'clean') {
    resetE2EDatabase()
      .then(() => process.exit(0))
      .catch(() => process.exit(1));
  } else {
    console.log('Uso: npm run e2e:db [setup|reset|clean]');
    process.exit(1);
  }
}
```

### Arquivo: `package.json` (scripts adicionais)

```json
{
  "scripts": {
    "e2e:db:setup": "ts-node test/e2e/scripts/setup.ts setup",
    "e2e:db:reset": "ts-node test/e2e/scripts/setup.ts reset",
    "e2e:db:clean": "ts-node test/e2e/scripts/setup.ts clean",
    "test:e2e": "npm run e2e:db:reset && cypress run",
    "test:e2e:open": "npm run e2e:db:reset && cypress open"
  }
}
```

---

## Dados de Teste por Cenário

### CN-E2E-001: Configurar e Gerar Números

```json
{
  "tenant": "e2e-tenant-1",
  "usuario": "admin@cartorio.com",
  "competencia": "e2e-comp-notas-1",
  "configuracao": {
    "tipo": "SEQUENCIAL_SIMPLES",
    "prefixo": "ESC",
    "digitos": 6,
    "separador": "-",
    "proximoNumero": 1
  },
  "numerosEsperados": [
    "ESC-000001",
    "ESC-000002",
    "ESC-000003"
  ]
}
```

### CN-E2E-002: Virada de Ano

```json
{
  "tenant": "e2e-tenant-1",
  "usuario": "admin@cartorio.com",
  "competencia": "e2e-comp-civil-1",
  "configuracao": {
    "tipo": "SEQUENCIAL_ANO",
    "prefixo": "RC",
    "digitos": 5,
    "incluirAno": true,
    "formatoAno": "YYYY"
  },
  "cenarios": [
    {
      "ano": 2025,
      "numeros": ["RC/2025/00001", "RC/2025/00002", "RC/2025/00003"]
    },
    {
      "ano": 2026,
      "numeros": ["RC/2026/00001", "RC/2026/00002", "RC/2026/00003"]
    }
  ]
}
```

### CN-E2E-007: Concorrência

```json
{
  "tenant": "e2e-tenant-1",
  "competencia": "e2e-comp-notas-1",
  "numeroRequisicoes": 50,
  "numerosEsperados": {
    "min": 1,
    "max": 50,
    "total": 50,
    "duplicatas": 0,
    "lacunas": 0
  }
}
```

### CN-E2E-011: Multi-tenancy

```json
{
  "tenant1": {
    "id": "e2e-tenant-1",
    "competencia": "e2e-comp-notas-1",
    "numeros": ["ESC-000001", "ESC-000002"]
  },
  "tenant2": {
    "id": "e2e-tenant-2",
    "competencia": "e2e-comp-notas-2",
    "numeros": ["ESC-000001", "ESC-000002"]
  },
  "validacao": "mesmos números em tenants diferentes = isolamento correto"
}
```

---

## Scripts de Limpeza

### Arquivo: `test/e2e/scripts/cleanup.sql`

```sql
-- =====================================================
-- LIMPEZA: Remover todos os dados E2E
-- =====================================================

-- Ordem de deleção respeitando foreign keys

DELETE FROM auditoria_numeracao WHERE tenant_id LIKE 'e2e-%';
DELETE FROM correcao_numeracao WHERE tenant_id LIKE 'e2e-%';
DELETE FROM reserva_numeracao WHERE tenant_id LIKE 'e2e-%';
DELETE FROM historico_numeracao WHERE tenant_id LIKE 'e2e-%';
DELETE FROM atos WHERE tenant_id LIKE 'e2e-%';
DELETE FROM configuracao_numeracao_serie WHERE tenant_id LIKE 'e2e-%';
DELETE FROM configuracao_numeracao WHERE tenant_id LIKE 'e2e-%';
DELETE FROM series WHERE tenant_id LIKE 'e2e-%';
DELETE FROM competencias WHERE tenant_id LIKE 'e2e-%';
DELETE FROM usuarios WHERE tenant_id LIKE 'e2e-%';
DELETE FROM tenants WHERE id LIKE 'e2e-%';

-- Verificar limpeza
SELECT 'tenants', COUNT(*) FROM tenants WHERE id LIKE 'e2e-%'
UNION ALL
SELECT 'usuarios', COUNT(*) FROM usuarios WHERE tenant_id LIKE 'e2e-%'
UNION ALL
SELECT 'competencias', COUNT(*) FROM competencias WHERE tenant_id LIKE 'e2e-%'
UNION ALL
SELECT 'configuracoes', COUNT(*) FROM configuracao_numeracao WHERE tenant_id LIKE 'e2e-%';
```

---

## Factory Functions

### Arquivo: `test/e2e/factories/numeracao.factory.ts`

```typescript
import { faker } from '@faker-js/faker';

export class NumeracaoFactory {
  static criarConfiguracaoSequencialSimples(overrides = {}) {
    return {
      tipo: 'SEQUENCIAL_SIMPLES',
      prefixo: faker.string.alpha({ length: 3, casing: 'upper' }),
      digitos: faker.number.int({ min: 4, max: 8 }),
      separador: faker.helpers.arrayElement(['-', '/', '.']),
      proximoNumero: 1,
      ...overrides,
    };
  }

  static criarConfiguracaoSequencialAno(overrides = {}) {
    return {
      tipo: 'SEQUENCIAL_ANO',
      prefixo: faker.string.alpha({ length: 2, casing: 'upper' }),
      digitos: 5,
      separador: '/',
      incluirAno: true,
      formatoAno: faker.helpers.arrayElement(['YYYY', 'YY']),
      proximoNumero: 1,
      ...overrides,
    };
  }

  static criarReserva(overrides = {}) {
    return {
      quantidade: faker.number.int({ min: 1, max: 100 }),
      motivo: faker.lorem.sentence(),
      validade: faker.date.future().toISOString().split('T')[0],
      ...overrides,
    };
  }

  static criarCorrecao(tipoCorrecao: string, overrides = {}) {
    return {
      tipoCorrecao,
      valorAtual: faker.number.int({ min: 100, max: 500 }),
      novoValor: faker.number.int({ min: 501, max: 1000 }),
      justificativa: faker.lorem.paragraph(),
      senha: 'senha123',
      ...overrides,
    };
  }
}
```

---

## Helpers de Validação

### Arquivo: `test/e2e/helpers/validation.helper.ts`

```typescript
export class ValidationHelper {
  static validarFormatoNumero(
    numero: string,
    config: any,
  ): { valido: boolean; erros: string[] } {
    const erros: string[] = [];

    // Validar prefixo
    if (config.prefixo && !numero.startsWith(config.prefixo)) {
      erros.push(`Número deve começar com prefixo "${config.prefixo}"`);
    }

    // Validar sufixo
    if (config.sufixo && !numero.endsWith(config.sufixo)) {
      erros.push(`Número deve terminar com sufixo "${config.sufixo}"`);
    }

    // Validar separador
    if (config.separador && !numero.includes(config.separador)) {
      erros.push(`Número deve conter separador "${config.separador}"`);
    }

    // Validar ano (se aplicável)
    if (config.incluirAno) {
      const anoAtual = new Date().getFullYear().toString();
      const anoFormatado =
        config.formatoAno === 'YY' ? anoAtual.slice(-2) : anoAtual;

      if (!numero.includes(anoFormatado)) {
        erros.push(`Número deve conter ano "${anoFormatado}"`);
      }
    }

    return {
      valido: erros.length === 0,
      erros,
    };
  }

  static validarSequencia(numeros: string[]): {
    valido: boolean;
    duplicatas: string[];
    lacunas: number[];
  } {
    const duplicatas: string[] = [];
    const lacunas: number[] = [];

    // Extrair números sequenciais
    const numerosSeq = numeros
      .map((n) => {
        const match = n.match(/\d+$/);
        return match ? parseInt(match[0]) : 0;
      })
      .sort((a, b) => a - b);

    // Verificar duplicatas
    const seen = new Set();
    for (const num of numerosSeq) {
      if (seen.has(num)) {
        duplicatas.push(num.toString());
      }
      seen.add(num);
    }

    // Verificar lacunas
    for (let i = 1; i < numerosSeq.length; i++) {
      const diff = numerosSeq[i] - numerosSeq[i - 1];
      if (diff > 1) {
        for (let j = 1; j < diff; j++) {
          lacunas.push(numerosSeq[i - 1] + j);
        }
      }
    }

    return {
      valido: duplicatas.length === 0 && lacunas.length === 0,
      duplicatas,
      lacunas,
    };
  }
}
```

---

## Resumo de Massa de Teste

### Seeds Criados
- **Tenants:** 2
- **Usuários:** 3 (2 admins + 1 operador)
- **Competências:** 4
- **Séries:** 2
- **Configurações:** 5 (diversos tipos)

### Fixtures
- **Usuários:** 3 perfis
- **Configurações:** 5 tipos
- **Reservas:** 3 tamanhos
- **Correções:** 3 tipos
- **Atos:** 4 tipos

### Scripts
- **Setup:** Configuração inicial completa
- **Reset:** Limpar e recriar
- **Clean:** Apenas limpar
- **Factories:** Geração de dados dinâmicos
- **Helpers:** Validações automatizadas

### Cobertura
- Todos os cenários E2E
- Isolamento multi-tenant
- Concorrência
- Tipos de numeração
- Operações especiais

---

## Uso nos Testes

### Exemplo: Usar Factory em Teste

```typescript
import { NumeracaoFactory } from '../factories/numeracao.factory';

it('deve criar configuração aleatória', () => {
  const config = NumeracaoFactory.criarConfiguracaoSequencialSimples({
    prefixo: 'TEST',
  });

  cy.criarConfiguracao('comp-uuid', config);
  // ... resto do teste
});
```

### Exemplo: Carregar Fixture

```typescript
it('deve usar dados de fixture', () => {
  cy.fixture('configuracoes-numeracao').then((configs) => {
    cy.criarConfiguracao('comp-uuid', configs.sequencialSimples);
  });
});
```

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Claude Code | Versão inicial |
