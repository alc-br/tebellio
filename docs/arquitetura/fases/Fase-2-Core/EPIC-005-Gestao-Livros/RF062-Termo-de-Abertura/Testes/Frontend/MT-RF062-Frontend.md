# Massa de Teste Frontend - RF062

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF062 - Termo de Abertura
**CN Relacionado:** CN-RF062-Frontend

---

## Resumo da Massa

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Dados Validos (Mocks MSW) | 12 | MT01-MT12 |
| Dados Invalidos (Erros) | 10 | MT13-MT22 |
| Dados de Borda | 6 | MT23-MT28 |
| Dados de Seguranca | 12 | MT29-MT40 |
| Usuarios de Teste | 4 | MT-USER01-MT-USER04 |
| Certificados Digitais | 3 | MT-CERT01-MT-CERT03 |
| **TOTAL** | **47** | - |

---

## Dados Validos (Mocks MSW)

### MT01 - Mock de termo gerado com sucesso

**Usado em:** CN01, CN02, TC-COMP-01, TC-E2E-01

```typescript
// MSW Handler
http.post('/api/livros/:id/termo/gerar', () => {
  return HttpResponse.json({
    id: 'termo-123',
    livroId: 'livro-123',
    status: 'GERADO',
    pdfUrl: 'https://cdn.test/termos/termo-123.pdf',
    geradoEm: '2025-12-01T10:30:00Z',
    geradoPor: 'admin@teste.com',
    modelo: {
      id: 'modelo-123',
      nome: 'Modelo Padrao CNJ'
    }
  }, { status: 201 });
});
```

**Dados:**
| Campo | Valor |
|-------|-------|
| id | termo-123 |
| livroId | livro-123 |
| status | GERADO |
| pdfUrl | https://cdn.test/termos/termo-123.pdf |
| geradoEm | 2025-12-01T10:30:00Z |

---

### MT02 - Mock de termo pendente de assinatura

**Usado em:** CN09, CN10, TC-COMP-07

```typescript
http.get('/api/termos/:id', () => {
  return HttpResponse.json({
    id: 'termo-123',
    livroId: 'livro-123',
    status: 'PENDENTE',
    pdfUrl: 'https://cdn.test/termos/termo-123.pdf',
    geradoEm: '2025-12-01T10:30:00Z',
    assinatura: {
      status: 'PENDENTE',
      requerAssinatura: true
    }
  });
});
```

---

### MT03 - Mock de termo assinado

**Usado em:** CN03, CN11, TC-COMP-10

```typescript
http.get('/api/termos/:id', () => {
  return HttpResponse.json({
    id: 'termo-123',
    livroId: 'livro-123',
    status: 'ASSINADO',
    pdfUrl: 'https://cdn.test/termos/termo-123-assinado.pdf',
    geradoEm: '2025-12-01T10:30:00Z',
    assinatura: {
      status: 'ASSINADO',
      assinadoPor: 'Joao da Silva',
      assinadoEm: '2025-12-01T14:30:00Z',
      certificado: {
        titular: 'Joao da Silva',
        cpf: '123.456.789-00',
        emissor: 'AC Certisign',
        validoDe: '2024-01-01',
        validoAte: '2026-01-01',
        tipo: 'A1'
      }
    }
  });
});
```

---

### MT04 - Mock de template configurado

**Usado em:** CN04, CN05, TC-COMP-04, TC-E2E-02

```typescript
http.get('/api/termos/templates/:competenciaId', () => {
  return HttpResponse.json({
    id: 'template-123',
    competenciaId: 'comp-123',
    template: `TERMO DE ABERTURA

Aos {{DATA_ABERTURA}}, neste {{CARTORIO_NOME}}, da Comarca de
{{COMARCA}}, {{RESPONSAVEL}}, abro o presente {{TIPO_LIVRO}},
numero {{NUMERO_LIVRO}}, pertencente a Serie {{SERIE}}, contendo
{{TOTAL_FOLHAS}} folhas numeradas e rubricadas.

O referido e verdade e dou fe.

{{LOCAL}}, {{DATA_ABERTURA}}.

_____________________________
{{RESPONSAVEL}}
{{CARGO}}`,
    variaveis: [
      'DATA_ABERTURA',
      'CARTORIO_NOME',
      'COMARCA',
      'RESPONSAVEL',
      'TIPO_LIVRO',
      'NUMERO_LIVRO',
      'SERIE',
      'TOTAL_FOLHAS',
      'LOCAL',
      'CARGO'
    ],
    atualizadoEm: '2025-11-30T10:00:00Z'
  });
});
```

---

### MT05 - Mock de variaveis disponiveis

**Usado em:** CN05, TC-COMP-14

```typescript
http.get('/api/termos/templates/variaveis', () => {
  return HttpResponse.json({
    categorias: [
      {
        nome: 'Livro',
        variaveis: [
          { codigo: 'NUMERO_LIVRO', descricao: 'Numero do livro', exemplo: '025' },
          { codigo: 'TIPO_LIVRO', descricao: 'Tipo do livro', exemplo: 'Livro A - Nascimentos' },
          { codigo: 'SERIE', descricao: 'Serie do livro', exemplo: 'SEDE' },
          { codigo: 'TOTAL_FOLHAS', descricao: 'Total de folhas', exemplo: '500 (quinhentas)' }
        ]
      },
      {
        nome: 'Datas',
        variaveis: [
          { codigo: 'DATA_ABERTURA', descricao: 'Data de abertura', exemplo: '30 de novembro de 2025' },
          { codigo: 'DATA_EXTENSO', descricao: 'Data por extenso', exemplo: 'trinta de novembro de dois mil e vinte e cinco' },
          { codigo: 'ANO', descricao: 'Ano', exemplo: '2025' }
        ]
      },
      {
        nome: 'Cartorio',
        variaveis: [
          { codigo: 'CARTORIO_NOME', descricao: 'Nome do cartorio', exemplo: '1o Oficio de Registro Civil' },
          { codigo: 'CNS', descricao: 'Codigo CNS', exemplo: '12345-6' },
          { codigo: 'COMARCA', descricao: 'Comarca', exemplo: 'Sao Paulo/SP' },
          { codigo: 'ENDERECO', descricao: 'Endereco', exemplo: 'Rua ABC, 123' }
        ]
      },
      {
        nome: 'Responsavel',
        variaveis: [
          { codigo: 'RESPONSAVEL', descricao: 'Nome do responsavel', exemplo: 'Joao da Silva' },
          { codigo: 'CARGO', descricao: 'Cargo', exemplo: 'Registrador' },
          { codigo: 'CPF', descricao: 'CPF do responsavel', exemplo: '123.456.789-00' }
        ]
      }
    ]
  });
});
```

---

### MT06 - Mock de preview do template

**Usado em:** CN06, TC-COMP-06

```typescript
http.post('/api/termos/template/preview', async ({ request }) => {
  const { template } = await request.json();

  // Simular substituicao de variaveis
  const previewHtml = template
    .replace(/{{NUMERO_LIVRO}}/g, '025')
    .replace(/{{DATA_ABERTURA}}/g, '01 de dezembro de 2025')
    .replace(/{{CARTORIO_NOME}}/g, '1o Oficio de Registro Civil')
    .replace(/{{COMARCA}}/g, 'Sao Paulo/SP')
    .replace(/{{TIPO_LIVRO}}/g, 'Livro A - Nascimentos')
    .replace(/{{RESPONSAVEL}}/g, 'Joao da Silva')
    .replace(/{{SERIE}}/g, 'SEDE')
    .replace(/{{TOTAL_FOLHAS}}/g, '500 (quinhentas)')
    .replace(/{{LOCAL}}/g, 'Sao Paulo')
    .replace(/{{CARGO}}/g, 'Registrador');

  return HttpResponse.json({
    html: previewHtml,
    pdfUrl: 'data:application/pdf;base64,JVBERi0xLjQK...'
  });
});
```

---

### MT07 - Mock de modelo CNJ padrao

**Usado em:** CN07, TC-COMP-11, TC-E2E-06

```typescript
http.get('/api/termos/templates/cnj', () => {
  return HttpResponse.json({
    template: `TERMO DE ABERTURA

Certifico que, nesta data, foi aberto o presente {{TIPO_LIVRO}}, numero
{{NUMERO_LIVRO}}, Serie {{SERIE}}, contendo {{TOTAL_FOLHAS}} folhas
numeradas e rubricadas, destinado aos atos praticados por este Oficio.

Comarca de {{COMARCA}}, {{DATA_ABERTURA}}.

O Oficial
{{RESPONSAVEL}}`,
    variaveis: [
      'TIPO_LIVRO',
      'NUMERO_LIVRO',
      'SERIE',
      'TOTAL_FOLHAS',
      'COMARCA',
      'DATA_ABERTURA',
      'RESPONSAVEL'
    ],
    fonte: 'Conselho Nacional de Justica - CNJ'
  });
});
```

---

### MT08 - Mock de lista de termos pendentes

**Usado em:** CN42, TC-STATE-05

```typescript
http.get('/api/termos/pendentes', ({ request }) => {
  const url = new URL(request.url);
  const tenantId = request.headers.get('X-Tenant-ID');

  return HttpResponse.json({
    items: [
      {
        id: 'termo-1',
        livroId: 'livro-1',
        livroNumero: '024',
        status: 'PENDENTE',
        geradoEm: '2025-11-30T10:00:00Z'
      },
      {
        id: 'termo-2',
        livroId: 'livro-2',
        livroNumero: '025',
        status: 'PENDENTE',
        geradoEm: '2025-12-01T09:00:00Z'
      }
    ],
    totalCount: 2,
    page: 1,
    pageSize: 10
  });
});
```

---

### MT09 - Mock de assinatura bem-sucedida

**Usado em:** CN10, TC-COMP-08, TC-E2E-03

```typescript
http.post('/api/termos/:id/assinar', async ({ request, params }) => {
  const { pin, certificadoId } = await request.json();

  // Validar PIN
  if (pin === '123456') {
    return HttpResponse.json({
      id: params.id,
      status: 'ASSINADO',
      assinatura: {
        status: 'ASSINADO',
        assinadoPor: 'Joao da Silva',
        assinadoEm: new Date().toISOString(),
        certificado: {
          titular: 'Joao da Silva',
          cpf: '123.456.789-00',
          emissor: 'AC Certisign',
          tipo: 'A1'
        }
      }
    });
  } else {
    return HttpResponse.json(
      { error: 'PIN incorreto', tentativasRestantes: 2 },
      { status: 400 }
    );
  }
});
```

---

### MT10 - Mock de certificados disponiveis

**Usado em:** CN09, TC-COMP-07

```typescript
http.get('/api/certificados/disponiveis', () => {
  return HttpResponse.json({
    certificados: [
      {
        id: 'cert-1',
        tipo: 'A1',
        titular: 'Joao da Silva',
        cpf: '123.456.789-00',
        emissor: 'AC Certisign',
        validoDe: '2024-01-01',
        validoAte: '2026-01-01',
        status: 'VALIDO'
      },
      {
        id: 'cert-2',
        tipo: 'A3',
        titular: 'Joao da Silva',
        cpf: '123.456.789-00',
        emissor: 'AC Serasa',
        validoDe: '2023-06-01',
        validoAte: '2026-06-01',
        status: 'VALIDO'
      }
    ]
  });
});
```

---

### MT11 - Mock de download de PDF

**Usado em:** CN03, TC-COMP-10, TC-E2E-04

```typescript
http.get('/api/termos/:id/download', async ({ params }) => {
  // Gerar PDF mockado
  const pdfContent = new Uint8Array([
    0x25, 0x50, 0x44, 0x46, 0x2d, 0x31, 0x2e, 0x34 // %PDF-1.4
  ]);

  return HttpResponse.arrayBuffer(pdfContent.buffer, {
    headers: {
      'Content-Type': 'application/pdf',
      'Content-Disposition': `attachment; filename="Termo_Abertura_Livro_025.pdf"`,
      'Content-Length': pdfContent.length.toString()
    }
  });
});
```

---

### MT12 - Mock de opcoes de impressao

**Usado em:** CN12, TC-E2E-08

```typescript
http.post('/api/termos/:id/imprimir', async ({ request, params }) => {
  const { incluirQRCode, segundaVia } = await request.json();

  return HttpResponse.json({
    pdfUrl: 'data:application/pdf;base64,JVBERi0xLjQK...',
    configuracoes: {
      incluirQRCode,
      segundaVia,
      marcaDagua: segundaVia ? 'SEGUNDA VIA' : null
    }
  });
});
```

---

## Dados Invalidos (Mocks de Erro)

### MT13 - Mock de variavel invalida no template

**Usado em:** CN13, TC-COMP-05, TC-E2E-07

```typescript
http.post('/api/termos/templates/:competenciaId', async ({ request }) => {
  const { template } = await request.json();

  // Validar variaveis
  const variaveisInvalidas = [];
  const regex = /{{([^}]+)}}/g;
  let match;

  while ((match = regex.exec(template)) !== null) {
    const variavel = match[1];
    const variaveisValidas = [
      'NUMERO_LIVRO', 'TIPO_LIVRO', 'SERIE', 'TOTAL_FOLHAS',
      'DATA_ABERTURA', 'DATA_EXTENSO', 'ANO',
      'CARTORIO_NOME', 'CNS', 'COMARCA', 'ENDERECO',
      'RESPONSAVEL', 'CARGO', 'CPF', 'LOCAL'
    ];

    if (!variaveisValidas.includes(variavel)) {
      variaveisInvalidas.push(variavel);
    }
  }

  if (variaveisInvalidas.length > 0) {
    return HttpResponse.json({
      error: 'Variaveis invalidas encontradas',
      variaveis: variaveisInvalidas,
      sugestoes: 'Variaveis validas: NUMERO_LIVRO, DATA_ABERTURA, CARTORIO_NOME...'
    }, { status: 400 });
  }

  return HttpResponse.json({ success: true });
});
```

---

### MT14 - Mock de template sem variaveis obrigatorias

**Usado em:** CN14

```typescript
http.post('/api/termos/templates/:competenciaId', async ({ request }) => {
  const { template } = await request.json();

  const obrigatorias = ['NUMERO_LIVRO', 'DATA_ABERTURA'];
  const faltando = obrigatorias.filter(v => !template.includes(`{{${v}}}`));

  if (faltando.length > 0) {
    return HttpResponse.json({
      error: 'Template deve conter variaveis obrigatorias',
      variaveisObrigatorias: obrigatorias,
      variaveisFaltando: faltando
    }, { status: 400 });
  }

  return HttpResponse.json({ success: true });
});
```

---

### MT15 - Mock de erro - modelo nao configurado

**Usado em:** CN15, TC-COMP-03

```typescript
http.post('/api/livros/:id/termo/gerar', () => {
  return HttpResponse.json({
    error: 'Modelo nao configurado',
    message: 'Nenhum modelo de termo foi configurado para esta competencia',
    action: 'CONFIGURAR_MODELO',
    competenciaId: 'comp-123'
  }, { status: 400 });
});
```

---

### MT16 - Mock de erro na geracao do PDF

**Usado em:** CN16, TC-E2E-12

```typescript
let tentativas = 0;

http.post('/api/livros/:id/termo/gerar', () => {
  tentativas++;

  if (tentativas === 1) {
    return HttpResponse.json({
      error: 'Erro ao gerar PDF',
      message: 'Falha temporaria no servico de geracao de documentos',
      retry: true
    }, { status: 500 });
  }

  // Segunda tentativa com sucesso
  return HttpResponse.json({
    id: 'termo-123',
    status: 'GERADO',
    pdfUrl: 'https://cdn.test/termos/termo-123.pdf'
  }, { status: 201 });
});
```

---

### MT17 - Mock de erro - sem certificado configurado

**Usado em:** CN17

```typescript
http.get('/api/certificados/disponiveis', () => {
  return HttpResponse.json({
    certificados: [],
    message: 'Nenhum certificado digital encontrado',
    helpUrl: 'https://ajuda.ged.com/certificados'
  });
});
```

---

### MT18 - Mock de certificado expirado

**Usado em:** CN18, TC-COMP-12

```typescript
http.post('/api/termos/:id/assinar', () => {
  return HttpResponse.json({
    error: 'Certificado expirado',
    message: 'O certificado digital esta expirado',
    dataExpiracao: '2025-11-01',
    certificado: {
      titular: 'Joao da Silva',
      emissor: 'AC Certisign'
    }
  }, { status: 400 });
});
```

---

### MT19 - Mock de PIN incorreto

**Usado em:** CN19, TC-COMP-09, TC-E2E-05

```typescript
http.post('/api/termos/:id/assinar', async ({ request }) => {
  const { pin } = await request.json();

  if (pin !== '123456') {
    return HttpResponse.json({
      error: 'PIN incorreto',
      message: 'A senha do certificado esta incorreta',
      tentativasRestantes: 2,
      bloqueioApos: 3
    }, { status: 400 });
  }

  return HttpResponse.json({ status: 'ASSINADO' });
});
```

---

### MT20 - Mock de PIN bloqueado

**Usado em:** CN20

```typescript
let tentativasPIN = 0;

http.post('/api/termos/:id/assinar', async ({ request }) => {
  const { pin } = await request.json();
  tentativasPIN++;

  if (tentativasPIN >= 3) {
    return HttpResponse.json({
      error: 'Certificado bloqueado',
      message: 'Certificado bloqueado apos 3 tentativas incorretas',
      instrucoes: 'Entre em contato com a AC emissora para desbloquear'
    }, { status: 403 });
  }

  return HttpResponse.json({
    error: 'PIN incorreto',
    tentativasRestantes: 3 - tentativasPIN
  }, { status: 400 });
});
```

---

### MT21 - Mock de acesso sem permissao

**Usado em:** CN21, CN22, TC-E2E-10

```typescript
http.get('/api/termos/templates/:competenciaId', ({ request }) => {
  const userRole = request.headers.get('X-User-Role');

  if (userRole !== 'ADMIN') {
    return HttpResponse.json({
      error: 'Acesso negado',
      message: 'Voce nao tem permissao para acessar modelos de termo',
      requiredRole: 'ADMIN'
    }, { status: 403 });
  }

  return HttpResponse.json({ template: '...' });
});
```

---

### MT22 - Mock de token expirado

**Usado em:** CN35

```typescript
http.post('/api/termos/:id/assinar', ({ request }) => {
  const token = request.headers.get('Authorization');

  if (!token || token === 'Bearer expired-token') {
    return HttpResponse.json({
      error: 'Token expirado',
      message: 'Sua sessao expirou. Faca login novamente'
    }, { status: 401 });
  }

  return HttpResponse.json({ status: 'ASSINADO' });
});
```

---

## Dados de Borda

### MT23 - Mock de template no limite maximo

**Usado em:** CN23, TC-COMP-13

```typescript
const templateLimite = 'A'.repeat(10000);

http.post('/api/termos/templates/:competenciaId', async ({ request }) => {
  const { template } = await request.json();

  if (template.length <= 10000) {
    return HttpResponse.json({ success: true });
  }

  return HttpResponse.json({
    error: 'Template muito grande',
    tamanhoAtual: template.length,
    tamanhoMaximo: 10000
  }, { status: 400 });
});
```

---

### MT24 - Mock de template excedendo limite

**Usado em:** CN24, TC-COMP-13

```typescript
const templateExcedido = 'A'.repeat(10001);

http.post('/api/termos/templates/:competenciaId', async ({ request }) => {
  const { template } = await request.json();

  if (template.length > 10000) {
    return HttpResponse.json({
      error: 'Template excede limite',
      message: 'Template nao pode exceder 10.000 caracteres',
      tamanhoAtual: template.length,
      tamanhoMaximo: 10000
    }, { status: 400 });
  }

  return HttpResponse.json({ success: true });
});
```

---

### MT25 - Mock de termo muito longo (multiplas paginas)

**Usado em:** CN25

```typescript
http.get('/api/termos/:id', () => {
  return HttpResponse.json({
    id: 'termo-123',
    status: 'GERADO',
    pdfUrl: 'https://cdn.test/termos/termo-longo.pdf',
    totalPaginas: 5,
    tamanhoBytes: 524288 // 512KB
  });
});
```

---

### MT26 - Mock de nome de arquivo longo

**Usado em:** CN26

```typescript
http.get('/api/termos/:id/download', () => {
  const nomeLongo = 'Termo_Abertura_Livro_025_Serie_SEDE_Comarca_Sao_Paulo_Data_01_12_2025'.substring(0, 100);

  return HttpResponse.arrayBuffer(new ArrayBuffer(0), {
    headers: {
      'Content-Type': 'application/pdf',
      'Content-Disposition': `attachment; filename="${nomeLongo}.pdf"`
    }
  });
});
```

---

### MT27 - Mock de template com todas as variaveis

**Usado em:** CN27

```typescript
const templateCompleto = `
TERMO DE ABERTURA

{{NUMERO_LIVRO}} - {{TIPO_LIVRO}} - {{SERIE}}
{{TOTAL_FOLHAS}} folhas

Data: {{DATA_ABERTURA}} ({{DATA_EXTENSO}})
Ano: {{ANO}}

Cartorio: {{CARTORIO_NOME}}
CNS: {{CNS}}
Comarca: {{COMARCA}}
Endereco: {{ENDERECO}}

Responsavel: {{RESPONSAVEL}}
Cargo: {{CARGO}}
CPF: {{CPF}}

Local: {{LOCAL}}
`;

http.post('/api/termos/template/preview', async () => {
  return HttpResponse.json({
    html: templateCompleto
      .replace(/{{NUMERO_LIVRO}}/g, '025')
      .replace(/{{TIPO_LIVRO}}/g, 'Livro A')
      .replace(/{{SERIE}}/g, 'SEDE')
      // ... todas as substituicoes
  });
});
```

---

### MT28 - Mock de variavel repetida

**Usado em:** CN28

```typescript
const templateRepetido = `
Livro {{NUMERO_LIVRO}}
Numero: {{NUMERO_LIVRO}}
Referencia: Livro {{NUMERO_LIVRO}}
`;

http.post('/api/termos/template/preview', () => {
  return HttpResponse.json({
    html: templateRepetido.replace(/{{NUMERO_LIVRO}}/g, '025')
  });
});
```

---

## Dados de Seguranca

### MT29 - Mock de acesso sem autenticacao

**Usado em:** CN29, TC-E2E-09

```typescript
http.get('/api/termos/:id', ({ request }) => {
  const token = request.headers.get('Authorization');

  if (!token) {
    return HttpResponse.json({
      error: 'Nao autenticado',
      message: 'Token de autenticacao nao fornecido'
    }, { status: 401 });
  }

  return HttpResponse.json({ id: 'termo-123' });
});
```

---

### MT30 - Mock de acesso a termo de outro tenant

**Usado em:** CN30

```typescript
http.get('/api/termos/:id', ({ request, params }) => {
  const tenantId = request.headers.get('X-Tenant-ID');

  // Simular que termo pertence a outro tenant
  const termoTenantId = 'tenant-B';

  if (tenantId !== termoTenantId) {
    return HttpResponse.json({
      error: 'Nao encontrado'
    }, { status: 404 });
  }

  return HttpResponse.json({ id: params.id });
});
```

---

### MT31 - Mock de XSS no template

**Usado em:** CN31, TC-COMP-15

```typescript
const templateXSS = 'Livro <script>alert("XSS")</script> {{NUMERO_LIVRO}}';

http.post('/api/termos/template/preview', async ({ request }) => {
  const { template } = await request.json();

  // Backend deve sanitizar
  const sanitized = template
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/{{NUMERO_LIVRO}}/g, '025');

  return HttpResponse.json({
    html: sanitized,
    warnings: ['HTML tags foram escapados por seguranca']
  });
});
```

---

### MT32 - Mock de HTML injection

**Usado em:** CN32

```typescript
const templateHTML = 'Livro <img src=x onerror=alert(1)> {{NUMERO_LIVRO}}';

http.post('/api/termos/template/preview', async ({ request }) => {
  const { template } = await request.json();

  const sanitized = template
    .replace(/<[^>]*>/g, '') // Remove tags HTML
    .replace(/{{NUMERO_LIVRO}}/g, '025');

  return HttpResponse.json({
    html: sanitized,
    warnings: ['Tags HTML foram removidos']
  });
});
```

---

### MT33 - Mock de path traversal

**Usado em:** CN33

```typescript
http.get('/api/termos/:id/download', ({ params }) => {
  const id = params.id as string;

  // Verificar path traversal
  if (id.includes('..') || id.includes('/') || id.includes('\\')) {
    return HttpResponse.json({
      error: 'ID invalido'
    }, { status: 400 });
  }

  return HttpResponse.arrayBuffer(new ArrayBuffer(0), {
    headers: { 'Content-Type': 'application/pdf' }
  });
});
```

---

### MT34 - Mock de manipulacao de ID

**Usado em:** CN34

```typescript
http.get('/api/termos/:id', ({ params }) => {
  const id = params.id as string;

  // Validar formato UUID
  const uuidRegex = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

  if (!uuidRegex.test(id)) {
    return HttpResponse.json({
      error: 'ID invalido',
      message: 'Formato de ID nao reconhecido'
    }, { status: 400 });
  }

  return HttpResponse.json({ id });
});
```

---

### MT35 - Mock de SQL injection (frontend validation)

**Usado em:** CN37

```typescript
http.get('/api/termos/templates', ({ request }) => {
  const url = new URL(request.url);
  const busca = url.searchParams.get('q');

  // Qualquer input e tratado como texto literal
  return HttpResponse.json({
    items: [],
    query: busca, // Retorna como foi recebido (sanitizado no backend)
    totalCount: 0
  });
});
```

---

### MT36 - Mock de CORS violation

**Usado em:** CN36

```typescript
http.get('/api/termos/:id', ({ request }) => {
  const origin = request.headers.get('Origin');

  const allowedOrigins = ['http://localhost:4200', 'https://app.ged.com'];

  if (origin && !allowedOrigins.includes(origin)) {
    // MSW nao pode realmente bloquear CORS, mas pode simular erro
    return new HttpResponse(null, { status: 0 }); // Network error
  }

  return HttpResponse.json({ id: 'termo-123' });
});
```

---

### MT37 - Mock de validacao de certificado

**Usado em:** CN39

```typescript
http.post('/api/certificados/validar', async ({ request }) => {
  const { certificadoData } = await request.json();

  const validacoes = {
    formatoValido: certificadoData && certificadoData.length > 0,
    naoExpirado: true, // Simular validacao
    naoRevogado: true,
    icpBrasil: true
  };

  const todasValidas = Object.values(validacoes).every(v => v === true);

  if (!todasValidas) {
    return HttpResponse.json({
      valido: false,
      validacoes,
      erros: ['Certificado nao atende aos requisitos']
    }, { status: 400 });
  }

  return HttpResponse.json({
    valido: true,
    validacoes
  });
});
```

---

### MT38 - Mock de rate limiting

**Usado em:** CN40

```typescript
let requestCount = 0;
let lastRequestTime = Date.now();

http.post('/api/livros/:id/termo/gerar', () => {
  const now = Date.now();

  // Reset contador a cada minuto
  if (now - lastRequestTime > 60000) {
    requestCount = 0;
    lastRequestTime = now;
  }

  requestCount++;

  if (requestCount > 5) {
    return HttpResponse.json({
      error: 'Muitas requisicoes',
      message: 'Limite de 5 requisicoes por minuto excedido',
      retryAfter: 60
    }, { status: 429 });
  }

  return HttpResponse.json({ id: 'termo-123', status: 'GERADO' });
});
```

---

### MT39 - Mock de caracteres especiais

**Usado em:** Seguranca geral

```typescript
const templateEspecial = `Termo com 'aspas' e "aspas duplas" e <tags>`;

http.post('/api/termos/template/preview', async ({ request }) => {
  const { template } = await request.json();

  // Escapar caracteres especiais
  const escaped = template
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');

  return HttpResponse.json({ html: escaped });
});
```

---

### MT40 - Mock de unicode e emojis

**Usado em:** Seguranca geral

```typescript
const templateUnicode = 'Texto com acentuacao: aeiou e emoji: 😀';

http.post('/api/termos/templates/:competenciaId', async ({ request }) => {
  const { template } = await request.json();

  // Aceitar unicode mas remover emojis
  const semEmojis = template.replace(/[\u{1F600}-\u{1F64F}]/gu, '');

  return HttpResponse.json({
    template: semEmojis,
    warnings: semEmojis !== template ? ['Emojis foram removidos'] : []
  });
});
```

---

## Usuarios de Teste

### MT-USER01 - Admin com todas permissoes

**Usado em:** TC-E2E-01, TC-E2E-02, TC-E2E-11

```typescript
{
  id: 'user-admin-123',
  email: 'admin@teste.com',
  senha: 'Admin@123',
  nome: 'Administrador Teste',
  tenantId: 'tenant-teste-123',
  roles: ['ADMIN', 'RESPONSAVEL'],
  permissoes: [
    'termos:ler',
    'termos:criar',
    'termos:assinar',
    'templates:ler',
    'templates:editar',
    'templates:configurar'
  ]
}

// Mock de login
http.post('/api/auth/login', async ({ request }) => {
  const { email, password } = await request.json();

  if (email === 'admin@teste.com' && password === 'Admin@123') {
    return HttpResponse.json({
      token: 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...',
      user: {
        id: 'user-admin-123',
        email: 'admin@teste.com',
        nome: 'Administrador Teste',
        roles: ['ADMIN', 'RESPONSAVEL']
      }
    });
  }

  return HttpResponse.json({ error: 'Credenciais invalidas' }, { status: 401 });
});
```

---

### MT-USER02 - Usuario com permissao de leitura

**Usado em:** CN21, TC-E2E-10

```typescript
{
  id: 'user-leitor-123',
  email: 'leitor@teste.com',
  senha: 'Leitor@123',
  nome: 'Usuario Leitor',
  tenantId: 'tenant-teste-123',
  roles: ['VIEWER'],
  permissoes: [
    'termos:ler'
  ]
}
```

---

### MT-USER03 - Responsavel com permissao de assinatura

**Usado em:** CN09, CN10, TC-E2E-03

```typescript
{
  id: 'user-resp-123',
  email: 'responsavel@teste.com',
  senha: 'Resp@123',
  nome: 'Joao da Silva',
  cpf: '123.456.789-00',
  tenantId: 'tenant-teste-123',
  roles: ['RESPONSAVEL'],
  permissoes: [
    'termos:ler',
    'termos:assinar'
  ]
}
```

---

### MT-USER04 - Usuario de outro tenant

**Usado em:** CN30

```typescript
{
  id: 'user-outro-123',
  email: 'outro@teste.com',
  senha: 'Outro@123',
  nome: 'Usuario Outro Tenant',
  tenantId: 'tenant-outro-123', // Tenant diferente!
  roles: ['ADMIN'],
  permissoes: ['*']
}
```

---

## Certificados Digitais (Mocks)

### MT-CERT01 - Certificado A1 valido

**Usado em:** CN10, MT09

```typescript
{
  id: 'cert-a1-123',
  tipo: 'A1',
  titular: 'Joao da Silva',
  cpf: '123.456.789-00',
  cnpj: null,
  emissor: 'AC Certisign',
  emissora: 'AC Certisign - G7',
  validoDe: '2024-01-01T00:00:00Z',
  validoAte: '2026-01-01T23:59:59Z',
  status: 'VALIDO',
  serialNumber: '1234567890ABCDEF',
  icpBrasil: true,
  nivelSeguranca: 'A1',
  usos: ['ASSINATURA_DIGITAL', 'AUTENTICACAO']
}
```

---

### MT-CERT02 - Certificado A3 valido

**Usado em:** CN09

```typescript
{
  id: 'cert-a3-123',
  tipo: 'A3',
  titular: 'Joao da Silva',
  cpf: '123.456.789-00',
  cnpj: null,
  emissor: 'AC Serasa',
  emissora: 'AC Serasa NFe - G3',
  validoDe: '2023-06-01T00:00:00Z',
  validoAte: '2026-06-01T23:59:59Z',
  status: 'VALIDO',
  serialNumber: 'FEDCBA0987654321',
  icpBrasil: true,
  nivelSeguranca: 'A3',
  usos: ['ASSINATURA_DIGITAL', 'AUTENTICACAO'],
  dispositivoFisico: true,
  dispositivoTipo: 'TOKEN_USB'
}
```

---

### MT-CERT03 - Certificado expirado

**Usado em:** CN18, MT18

```typescript
{
  id: 'cert-expirado-123',
  tipo: 'A1',
  titular: 'Joao da Silva',
  cpf: '123.456.789-00',
  emissor: 'AC Certisign',
  validoDe: '2023-01-01T00:00:00Z',
  validoAte: '2025-11-01T23:59:59Z', // Expirado!
  status: 'EXPIRADO',
  serialNumber: 'ABCD1234EXPIRED',
  icpBrasil: true
}
```

---

## Scripts de Setup MSW

### Script de configuracao global

```typescript
// src/test/msw/setup.ts
import { setupServer } from 'msw/node';
import { handlers } from './handlers';

export const server = setupServer(...handlers);

export function setupMSW() {
  beforeAll(() => server.listen({ onUnhandledRequest: 'warn' }));
  afterEach(() => server.resetHandlers());
  afterAll(() => server.close());

  return server;
}
```

---

### Handlers consolidados

```typescript
// src/test/msw/handlers/termo.handlers.ts
import { http, HttpResponse } from 'msw';

export const termoHandlers = [
  // MT01 - Gerar termo
  http.post('/api/livros/:id/termo/gerar', () => {
    return HttpResponse.json({
      id: 'termo-123',
      status: 'GERADO',
      pdfUrl: 'https://cdn.test/termos/termo-123.pdf'
    }, { status: 201 });
  }),

  // MT02 - Visualizar termo
  http.get('/api/termos/:id', () => {
    return HttpResponse.json({
      id: 'termo-123',
      status: 'PENDENTE'
    });
  }),

  // MT09 - Assinar termo
  http.post('/api/termos/:id/assinar', async ({ request }) => {
    const { pin } = await request.json();

    if (pin === '123456') {
      return HttpResponse.json({ status: 'ASSINADO' });
    }

    return HttpResponse.json(
      { error: 'PIN incorreto', tentativasRestantes: 2 },
      { status: 400 }
    );
  })
];
```

---

## Mapeamento Cenario x Massa

| Cenario | Massa de Teste | Tipo | Observacao |
|---------|----------------|------|------------|
| CN01 | MT01 | Mock Sucesso | Geracao de termo |
| CN02 | MT02, MT03 | Mock Sucesso | Visualizacao |
| CN03 | MT11 | Mock Download | Download PDF |
| CN04 | MT04 | Mock Sucesso | Template |
| CN05 | MT04, MT05 | Mock Sucesso | Edicao template |
| CN06 | MT06 | Mock Sucesso | Preview |
| CN07 | MT07 | Mock Sucesso | Modelo CNJ |
| CN09 | MT09, MT10 | Mock Sucesso | Assinatura |
| CN10 | MT09 | Mock Sucesso | Assinar A1 |
| CN13 | MT13 | Mock Erro | Variavel invalida |
| CN14 | MT14 | Mock Erro | Sem obrigatorias |
| CN15 | MT15 | Mock Erro | Sem modelo |
| CN16 | MT16 | Mock Erro | Erro geracao |
| CN17 | MT17 | Mock Erro | Sem certificado |
| CN18 | MT18 | Mock Erro | Cert expirado |
| CN19 | MT19 | Mock Erro | PIN incorreto |
| CN20 | MT20 | Mock Erro | PIN bloqueado |
| CN21 | MT21 | Mock Erro | Sem permissao |
| CN23 | MT23 | Mock Borda | Limite maximo |
| CN24 | MT24 | Mock Borda | Excede limite |
| CN29 | MT29 | Mock Seguranca | Sem auth |
| CN30 | MT30 | Mock Seguranca | Outro tenant |
| CN31 | MT31 | Mock Seguranca | XSS |
| CN35 | MT22 | Mock Seguranca | Token expirado |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
