# Casos de Teste - RF021 - Backend

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF021 - Indexacao com Metadados
**Camada:** Backend
**Framework:** Jest + Supertest

---

## Indice de Casos

| ID | Caso de Teste | Tipo | Prioridade |
|----|---------------|------|------------|
| TC-BE-001 | POST /api/v1/index - Indexar documento | Unitario | Alta |
| TC-BE-002 | Extracao de metadados com NER | Unitario | Alta |
| TC-BE-003 | Validacao de CPF invalido | Unitario | Alta |
| TC-BE-004 | Indexacao full-text no Elasticsearch | Integracao | Alta |
| TC-BE-005 | Reindexacao apos update de metadados | Integracao | Media |
| TC-BE-006 | GET /api/v1/search - Busca full-text | Integracao | Alta |
| TC-BE-007 | GET /api/v1/search - Busca por metadados | Integracao | Alta |
| TC-BE-008 | Retry de indexacao em falha do Elasticsearch | Unitario | Media |
| TC-BE-009 | Configuracao de schema por tipo | Unitario | Media |
| TC-BE-010 | Validacao de schema customizado | Unitario | Media |
| TC-BE-011 | Indexacao em lote (bulk) | Performance | Media |
| TC-BE-012 | Normalizacao de texto brasileiro | Unitario | Alta |

---

## TC-BE-001: POST /api/v1/index - Indexar Documento

### Descricao
Testa endpoint de indexacao de documento apos OCR.

### Tipo
Teste de Integracao

### Pre-condicoes
- API rodando
- Elasticsearch disponivel
- Documento com OCR concluido

### Entrada
```http
POST /api/v1/index
Content-Type: application/json
Authorization: Bearer {token}

{
  "documento_id": "550e8400-e29b-41d4-a716-446655440000",
  "tenant_id": "tenant-001",
  "tipo": "CERTIDAO_NASCIMENTO",
  "content": "Aos quinze dias do mes de janeiro de dois mil e vinte e cinco...",
  "metadados": {
    "nome_registrado": "Joao da Silva Santos",
    "data_nascimento": "2025-01-15",
    "nome_pai": "Jose Santos",
    "nome_mae": "Maria Oliveira"
  }
}
```

### Codigo do Teste
```typescript
describe('POST /api/v1/index', () => {
  it('deve indexar documento com sucesso', async () => {
    // Arrange
    const documento = {
      documento_id: '550e8400-e29b-41d4-a716-446655440000',
      tenant_id: 'tenant-001',
      tipo: 'CERTIDAO_NASCIMENTO',
      content: 'Aos quinze dias do mes de janeiro...',
      metadados: {
        nome_registrado: 'Joao da Silva Santos',
        data_nascimento: '2025-01-15'
      }
    };

    // Act
    const response = await request(app)
      .post('/api/v1/index')
      .set('Authorization', `Bearer ${validToken}`)
      .send(documento);

    // Assert
    expect(response.status).toBe(201);
    expect(response.body).toMatchObject({
      success: true,
      documento_id: documento.documento_id,
      indexed_at: expect.any(String)
    });

    // Verificar no Elasticsearch
    const esDoc = await elasticsearchClient.get({
      index: 'documentos',
      id: documento.documento_id
    });
    expect(esDoc._source.content).toContain('quinze dias');
  });

  it('deve retornar 400 para dados invalidos', async () => {
    const response = await request(app)
      .post('/api/v1/index')
      .set('Authorization', `Bearer ${validToken}`)
      .send({ documento_id: 'invalid' });

    expect(response.status).toBe(400);
    expect(response.body.error).toBeDefined();
  });

  it('deve retornar 401 sem autenticacao', async () => {
    const response = await request(app)
      .post('/api/v1/index')
      .send({ documento_id: 'uuid' });

    expect(response.status).toBe(401);
  });
});
```

### Resultado Esperado
```json
{
  "success": true,
  "documento_id": "550e8400-e29b-41d4-a716-446655440000",
  "indexed_at": "2025-12-01T14:00:00Z",
  "index": "documentos"
}
```

### Criterios de Aceitacao
- [ ] Status 201 Created
- [ ] Documento inserido no Elasticsearch
- [ ] Timestamp "indexed_at" presente
- [ ] Validacao de payload funciona

---

## TC-BE-002: Extracao de Metadados com NER

### Descricao
Testa extracao automatica de entidades nomeadas usando modelo NER.

### Tipo
Teste Unitario

### Pre-condicoes
- Modelo NER carregado
- Texto OCR disponivel

### Codigo do Teste
```typescript
import { MetadataExtractor } from '../services/MetadataExtractor';

describe('MetadataExtractor', () => {
  let extractor: MetadataExtractor;

  beforeEach(() => {
    extractor = new MetadataExtractor();
  });

  it('deve extrair nome, pai e mae de certidao de nascimento', () => {
    // Arrange
    const texto = `
      Aos quinze dias do mes de janeiro de dois mil e vinte e cinco,
      nasceu JOAO DA SILVA SANTOS, do sexo masculino, filho de
      JOSE SANTOS e MARIA OLIVEIRA, residentes em Sao Paulo - SP.
    `;

    // Act
    const resultado = extractor.extrair(texto, 'CERTIDAO_NASCIMENTO');

    // Assert
    expect(resultado).toMatchObject({
      nome_registrado: {
        valor: 'Joao da Silva Santos',
        confianca: expect.any(Number)
      },
      nome_pai: {
        valor: 'Jose Santos',
        confianca: expect.any(Number)
      },
      nome_mae: {
        valor: 'Maria Oliveira',
        confianca: expect.any(Number)
      }
    });
    expect(resultado.nome_registrado.confianca).toBeGreaterThan(0.8);
  });

  it('deve extrair data de nascimento com regex', () => {
    const texto = 'nasceu no dia 15 de janeiro de 2025';
    const resultado = extractor.extrair(texto, 'CERTIDAO_NASCIMENTO');

    expect(resultado.data_nascimento).toMatchObject({
      valor: '2025-01-15',
      confianca: expect.any(Number),
      fonte: 'REGEX'
    });
  });

  it('deve retornar confianca baixa para texto ilegivel', () => {
    const texto = 'x@#$%^&* abc 123';
    const resultado = extractor.extrair(texto, 'CERTIDAO_NASCIMENTO');

    expect(resultado.nome_registrado.confianca).toBeLessThan(0.5);
  });
});
```

### Resultado Esperado
```typescript
{
  nome_registrado: { valor: 'Joao da Silva Santos', confianca: 0.95 },
  nome_pai: { valor: 'Jose Santos', confianca: 0.88 },
  nome_mae: { valor: 'Maria Oliveira', confianca: 0.92 },
  data_nascimento: { valor: '2025-01-15', confianca: 0.98 }
}
```

### Criterios de Aceitacao
- [ ] Confianca > 0.8 para texto claro
- [ ] Normalizacao de nomes (Title Case)
- [ ] Datas em formato ISO
- [ ] Fonte de extracao identificada

---

## TC-BE-003: Validacao de CPF Invalido

### Descricao
Testa validacao de digito verificador de CPF.

### Tipo
Teste Unitario

### Codigo do Teste
```typescript
import { CpfValidator } from '../validators/CpfValidator';

describe('CpfValidator', () => {
  it('deve validar CPF correto', () => {
    const cpfValido = '123.456.789-09';
    expect(CpfValidator.validar(cpfValido)).toBe(true);
  });

  it('deve rejeitar CPF com digito invalido', () => {
    const cpfInvalido = '123.456.789-00';
    expect(CpfValidator.validar(cpfInvalido)).toBe(false);
  });

  it('deve rejeitar CPF com todos digitos iguais', () => {
    const cpfInvalido = '111.111.111-11';
    expect(CpfValidator.validar(cpfInvalido)).toBe(false);
  });

  it('deve aceitar CPF sem formatacao', () => {
    const cpfSemFormatacao = '12345678909';
    expect(CpfValidator.validar(cpfSemFormatacao)).toBe(true);
  });
});
```

### Criterios de Aceitacao
- [ ] Digito verificador calculado corretamente
- [ ] CPFs conhecidos como invalidos rejeitados
- [ ] Aceita com ou sem formatacao
- [ ] Mensagem de erro clara

---

## TC-BE-004: Indexacao Full-Text no Elasticsearch

### Descricao
Testa indexacao com analyzer brasileiro e stemming.

### Tipo
Teste de Integracao

### Codigo do Teste
```typescript
import { ElasticsearchService } from '../services/ElasticsearchService';

describe('Elasticsearch Indexacao', () => {
  let esService: ElasticsearchService;

  beforeAll(async () => {
    esService = new ElasticsearchService();
    await esService.connect();
  });

  afterAll(async () => {
    await esService.disconnect();
  });

  it('deve indexar com analyzer brasileiro', async () => {
    const documento = {
      documento_id: 'test-001',
      content: 'Joao nasceu em Sao Paulo'
    };

    await esService.index(documento);

    // Buscar com variacao do verbo
    const resultado = await esService.search('nascer');
    expect(resultado.hits.total.value).toBeGreaterThan(0);
    expect(resultado.hits.hits[0]._source.documento_id).toBe('test-001');
  });

  it('deve aplicar stemming em portugues', async () => {
    const documento = {
      documento_id: 'test-002',
      content: 'Os nascimentos foram registrados'
    };

    await esService.index(documento);

    const resultado = await esService.search('nascimento');
    expect(resultado.hits.total.value).toBeGreaterThan(0);
  });
});
```

### Criterios de Aceitacao
- [ ] Stemming funciona (nascer = nasceu = nascido)
- [ ] Stop words removidas
- [ ] Busca case-insensitive
- [ ] Acentuacao normalizada

---

## TC-BE-005: Reindexacao apos Update

### Descricao
Testa reindexacao automatica quando metadados sao editados.

### Tipo
Teste de Integracao

### Codigo do Teste
```typescript
describe('Reindexacao', () => {
  it('deve reindexar apos update de metadados', async () => {
    // Indexacao inicial
    const docId = 'test-reindex-001';
    await indexService.index({
      documento_id: docId,
      metadados: { nome: 'Joao Silva' }
    });

    // Update
    await metadataService.update(docId, {
      metadados: { nome: 'Joao da Silva Santos' }
    });

    // Verificar reindexacao
    await new Promise(resolve => setTimeout(resolve, 2000));

    const resultado = await esService.search('Santos');
    const doc = resultado.hits.hits.find(h => h._id === docId);
    expect(doc).toBeDefined();
    expect(doc._source.metadados.nome).toBe('Joao da Silva Santos');
  });
});
```

### Criterios de Aceitacao
- [ ] Reindexacao em < 5s
- [ ] Busca reflete novo valor
- [ ] Timestamp updated_at atualizado
- [ ] Log de reindexacao registrado

---

## TC-BE-006: GET /api/v1/search - Busca Full-Text

### Descricao
Testa endpoint de busca full-text com relevancia.

### Tipo
Teste de Integracao

### Codigo do Teste
```typescript
describe('GET /api/v1/search', () => {
  beforeAll(async () => {
    await indexarDocumentosTeste();
  });

  it('deve buscar por termo e retornar ordenado por relevancia', async () => {
    const response = await request(app)
      .get('/api/v1/search')
      .query({ q: 'Joao Silva', limit: 10 })
      .set('Authorization', `Bearer ${validToken}`);

    expect(response.status).toBe(200);
    expect(response.body.total).toBeGreaterThan(0);
    expect(response.body.hits).toBeInstanceOf(Array);
    expect(response.body.hits[0]).toHaveProperty('score');
    expect(response.body.hits[0]).toHaveProperty('highlight');
  });

  it('deve aplicar paginacao', async () => {
    const response = await request(app)
      .get('/api/v1/search')
      .query({ q: 'certidao', limit: 5, offset: 10 });

    expect(response.body.hits.length).toBeLessThanOrEqual(5);
  });
});
```

### Criterios de Aceitacao
- [ ] Resultados ordenados por relevancia
- [ ] Highlight dos termos buscados
- [ ] Paginacao funcional
- [ ] Performance < 200ms

---

## TC-BE-007: GET /api/v1/search - Busca por Metadados

### Descricao
Testa busca estruturada por campos de metadados.

### Tipo
Teste de Integracao

### Codigo do Teste
```typescript
describe('Busca por Metadados', () => {
  it('deve buscar por tipo de documento', async () => {
    const response = await request(app)
      .get('/api/v1/search')
      .query({ tipo: 'CERTIDAO_NASCIMENTO' });

    expect(response.status).toBe(200);
    response.body.hits.forEach(hit => {
      expect(hit._source.tipo).toBe('CERTIDAO_NASCIMENTO');
    });
  });

  it('deve buscar por range de data', async () => {
    const response = await request(app)
      .get('/api/v1/search')
      .query({
        'data_nascimento[gte]': '2025-01-01',
        'data_nascimento[lte]': '2025-12-31'
      });

    expect(response.status).toBe(200);
    response.body.hits.forEach(hit => {
      const data = new Date(hit._source.metadados.data_nascimento);
      expect(data.getFullYear()).toBe(2025);
    });
  });
});
```

### Criterios de Aceitacao
- [ ] Filtro por tipo preciso
- [ ] Range de data funciona
- [ ] Multiplos filtros combinados (AND)
- [ ] Performance aceitavel

---

## TC-BE-008: Retry de Indexacao em Falha

### Descricao
Testa mecanismo de retry com backoff exponencial.

### Tipo
Teste Unitario (com mock)

### Codigo do Teste
```typescript
import { IndexRetryService } from '../services/IndexRetryService';

describe('IndexRetryService', () => {
  it('deve fazer retry com backoff exponencial', async () => {
    const mockElasticsearch = jest.fn()
      .mockRejectedValueOnce(new Error('Connection failed'))
      .mockRejectedValueOnce(new Error('Connection failed'))
      .mockResolvedValueOnce({ result: 'created' });

    const retryService = new IndexRetryService({
      maxRetries: 5,
      initialDelay: 100
    });

    const resultado = await retryService.indexWithRetry(
      { documento_id: 'test' },
      mockElasticsearch
    );

    expect(mockElasticsearch).toHaveBeenCalledTimes(3);
    expect(resultado.result).toBe('created');
  });

  it('deve falhar apos maximo de tentativas', async () => {
    const mockElasticsearch = jest.fn()
      .mockRejectedValue(new Error('Connection failed'));

    const retryService = new IndexRetryService({
      maxRetries: 3,
      initialDelay: 10
    });

    await expect(
      retryService.indexWithRetry({ documento_id: 'test' }, mockElasticsearch)
    ).rejects.toThrow('Max retries exceeded');

    expect(mockElasticsearch).toHaveBeenCalledTimes(3);
  });
});
```

### Criterios de Aceitacao
- [ ] Backoff exponencial aplicado
- [ ] Maximo de tentativas respeitado
- [ ] Log de cada tentativa
- [ ] Alerta apos falha final

---

## TC-BE-009: Configuracao de Schema por Tipo

### Descricao
Testa criacao e aplicacao de schema customizado.

### Tipo
Teste Unitario

### Codigo do Teste
```typescript
import { SchemaService } from '../services/SchemaService';

describe('SchemaService', () => {
  it('deve criar schema para tipo de documento', () => {
    const schema = {
      tipo: 'CERTIDAO_NASCIMENTO',
      campos: [
        { nome: 'nome_registrado', tipo: 'text', obrigatorio: true },
        { nome: 'data_nascimento', tipo: 'date', obrigatorio: true }
      ]
    };

    const schemaService = new SchemaService();
    const resultado = schemaService.criar(schema);

    expect(resultado.id).toBeDefined();
    expect(resultado.tipo).toBe('CERTIDAO_NASCIMENTO');
  });

  it('deve validar dados conforme schema', () => {
    const schema = {
      tipo: 'CERTIDAO_NASCIMENTO',
      campos: [
        { nome: 'nome_registrado', tipo: 'text', obrigatorio: true }
      ]
    };

    const schemaService = new SchemaService();
    schemaService.criar(schema);

    const dados = { tipo: 'CERTIDAO_NASCIMENTO', metadados: {} };
    const validacao = schemaService.validar(dados);

    expect(validacao.valido).toBe(false);
    expect(validacao.erros).toContainEqual(
      expect.objectContaining({ campo: 'nome_registrado' })
    );
  });
});
```

### Criterios de Aceitacao
- [ ] Schema salvo com ID unico
- [ ] Validacao conforme schema
- [ ] Campos obrigatorios verificados
- [ ] Schema versionado

---

## TC-BE-010: Validacao de Schema Customizado

### Descricao
Testa validacao de tipos de campo customizados.

### Tipo
Teste Unitario

### Codigo do Teste
```typescript
describe('Schema Validation', () => {
  it('deve validar campo tipo CPF', () => {
    const validator = new SchemaValidator({
      campos: [{ nome: 'cpf', tipo: 'cpf', obrigatorio: true }]
    });

    expect(validator.validar({ cpf: '123.456.789-09' }).valido).toBe(true);
    expect(validator.validar({ cpf: '123.456.789-00' }).valido).toBe(false);
  });

  it('deve validar campo tipo date com range', () => {
    const validator = new SchemaValidator({
      campos: [{
        nome: 'data',
        tipo: 'date',
        min: '2020-01-01',
        max: '2025-12-31'
      }]
    });

    expect(validator.validar({ data: '2023-06-15' }).valido).toBe(true);
    expect(validator.validar({ data: '2030-01-01' }).valido).toBe(false);
  });
});
```

### Criterios de Aceitacao
- [ ] Tipos customizados validados
- [ ] Ranges funcionam
- [ ] Mensagens de erro claras
- [ ] Validacao extensivel

---

## TC-BE-011: Indexacao em Lote (Bulk)

### Descricao
Testa performance de indexacao em massa usando bulk API.

### Tipo
Teste de Performance

### Codigo do Teste
```typescript
describe('Bulk Indexing Performance', () => {
  it('deve indexar 1000 documentos em menos de 30 segundos', async () => {
    const documentos = Array.from({ length: 1000 }, (_, i) => ({
      documento_id: `bulk-test-${i}`,
      content: `Documento de teste numero ${i}`,
      tipo: 'CERTIDAO_NASCIMENTO'
    }));

    const inicio = Date.now();
    const resultado = await bulkIndexService.indexar(documentos);
    const duracao = Date.now() - inicio;

    expect(duracao).toBeLessThan(30000); // 30 segundos
    expect(resultado.sucesso).toBe(1000);
    expect(resultado.erros).toBe(0);
  });

  it('deve processar em paralelo com workers', async () => {
    const documentos = gerarDocumentosTeste(500);

    const resultado = await bulkIndexService.indexar(documentos, {
      workers: 10,
      batchSize: 50
    });

    expect(resultado.sucesso).toBe(500);
  });
});
```

### Criterios de Aceitacao
- [ ] Throughput > 200 docs/min
- [ ] Uso de bulk API
- [ ] Paralelizacao com workers
- [ ] Taxa de erro < 1%

---

## TC-BE-012: Normalizacao de Texto Brasileiro

### Descricao
Testa normalizacao de texto com acentuacao e caracteres especiais.

### Tipo
Teste Unitario

### Codigo do Teste
```typescript
import { TextNormalizer } from '../utils/TextNormalizer';

describe('TextNormalizer', () => {
  it('deve remover acentuacao', () => {
    const texto = 'João da Silva Açúcar';
    const normalizado = TextNormalizer.normalize(texto);
    expect(normalizado).toBe('joao da silva acucar');
  });

  it('deve converter para lowercase', () => {
    const texto = 'JOAO DA SILVA';
    const normalizado = TextNormalizer.normalize(texto);
    expect(normalizado).toBe('joao da silva');
  });

  it('deve remover pontuacao', () => {
    const texto = 'Joao, da Silva.';
    const normalizado = TextNormalizer.normalize(texto);
    expect(normalizado).toBe('joao da silva');
  });
});
```

### Criterios de Aceitacao
- [ ] Acentuacao removida
- [ ] Lowercase aplicado
- [ ] Pontuacao tratada
- [ ] Espacos normalizados

---

## Configuracao de Ambiente

```typescript
// jest.config.js
module.exports = {
  preset: 'ts-jest',
  testEnvironment: 'node',
  setupFilesAfterEnv: ['<rootDir>/tests/setup.ts'],
  testMatch: ['**/*.test.ts'],
  collectCoverageFrom: [
    'src/**/*.ts',
    '!src/**/*.d.ts'
  ],
  coverageThreshold: {
    global: {
      branches: 80,
      functions: 80,
      lines: 80,
      statements: 80
    }
  }
};
```

---

## Metricas de Qualidade

| Metrica | Meta Atual | Observacao |
|---------|------------|------------|
| Cobertura | > 80% | Backend indexacao |
| Tempo Execucao | < 5min | Suite completa |
| Testes Passando | 100% | CI/CD |
| Flakiness | < 1% | Testes estaveis |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente QA | Versao inicial dos casos |
