PROMPT DE INICIALIZAÇÃO E CONFIGURAÇÃO DO AMBIENTE

Solicitação de Execução Técnica

Por favor, proceda com a criação e configuração de toda a estrutura do sistema seguindo rigorosamente os padrões definidos no Manual de Arquitetura e Engenharia abaixo.

1. Acesso à Infraestrutura (VPS):

Para obter as credenciais de acesso ao servidor (IP, Usuário, Chaves SSH), leia o conteúdo do arquivo seguro localizado em:
cat /Users/alc/Documents/Projetos/GED/CLAUDE.md

2. Mapeamento de Diretórios Locais:
A estrutura de pastas do projeto já foi inicializada. Utilize os caminhos absolutos abaixo para configurar cada camada:

Backend (NestJS):

Caminho: /Users/alc/Documents/Projetos/GED/system/backend

Ação: Inicializar o framework NestJS e instalar as dependências citadas no manual.

Frontend (Angular + Fuse):

Caminho: /Users/alc/Documents/Projetos/GED/system/frontend

Status Atual: O template Angular Fuse já está instalado neste diretório.

Ação: Executar a limpeza de módulos de demonstração e integração com a API conforme Seção 5.

Banco de Dados & Infra:

Caminho: /Users/alc/Documents/Projetos/GED/system/database

Ação: Criar os arquivos docker-compose.yml e configurações de infraestrutura aqui.

Manual de Arquitetura e Engenharia: Stack SaaS Enterprise

Classificação: Confidencial / Interno
Projeto: SaaS Corporativo (R$ 500k+)
Autor: Anderson Luiz Chipak (Analista de Sistemas)
Revisão Técnica: Arquitetura de Software

1. Visão Geral Executiva

Este documento rege os padrões técnicos para o desenvolvimento da plataforma SaaS. O objetivo é garantir segurança, isolamento de dados (Multi-tenancy) e performance eliminando custos de licenciamento de nuvem (Azure PaaS) através de engenharia de software robusta em código (Code-First).

A Stack Oficial:

Frontend: Angular 17+ (Template Fuse)

Backend: NestJS (Node.js)

Banco de Dados: PostgreSQL 16+

Mensageria/Cache: Redis (BullMQ)

Infraestrutura: Docker & Linux

2. Padrões de Engenharia (Compliance)

Todos os desenvolvedores devem aderir estritamente a estes padrões.

2.1. Estrutura de Pastas (Monorepo Mental)

A organização deve seguir o padrão de Domínio (Domain-Driven Design simplificado).

/src
  /common          # Decorators, Pipes, Guards globais (Substituto do APIM)
  /config          # Validação de variáveis de ambiente (ConfigService)
  /modules
    /auth          # Autenticação e Gestão de Sessão
    /health        # Health Checks (Kubernetes/Docker probe)
    /sales         # Domínio de Vendas
      /dto         # Contratos de Dados (Input/Output)
      /entities    # Entidades do Banco
      /controllers # Rotas
      /services    # Regra de Negócio
  /database        # Configuração do Prisma e Seeds


2.2. Padrão de Commits

Obrigatório o uso de Conventional Commits para automação de changelog.

feat: adicionar login via sso

fix: correção no cálculo de impostos

chore: atualização de dependências

docs: atualização do swagger

3. Manual de Configuração: Infraestrutura e Banco de Dados

3.1. Docker Compose (Ambiente de Desenvolvimento)

O arquivo docker-compose.yml abaixo é a fonte da verdade para o ambiente local. Deve ser salvo em /Users/alc/Documents/Projetos/GED/system/database.

version: '3.8'

services:
  # O "Coração" dos dados
  postgres:
    image: postgres:16-alpine
    container_name: saas_db
    environment:
      POSTGRES_USER: ${DB_USER}
      POSTGRES_PASSWORD: ${DB_PASS}
      POSTGRES_DB: saas_core
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data

  # O "Cérebro" de Cache e Filas (Substitui Service Bus e Cache Azure)
  redis:
    image: redis:7-alpine
    container_name: saas_redis
    command: redis-server --appendonly yes
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data

  # Gestão Visual do Banco (Opcional, mas recomendado)
  pgadmin:
    image: dpage/pgadmin4
    container_name: saas_pgadmin
    environment:
      PGADMIN_DEFAULT_EMAIL: admin@saas.com
      PGADMIN_DEFAULT_PASSWORD: admin
    ports:
      - "5050:80"
    depends_on:
      - postgres

volumes:
  postgres_data:
  redis_data:


3.2. Estratégia Multi-tenancy (SaaS)

Regra de Ouro: Nenhuma query ao banco de dados pode ser feita sem o contexto do tenantId.

Configuração do Prisma Schema (schema.prisma):

// Exemplo de modelagem obrigatória
model User {
  id        String   @id @default(uuid())
  email     String   @unique
  tenantId  String   // OBRIGATÓRIO EM TODAS AS TABELAS DE NEGÓCIO
  tenant    Tenant   @relation(fields: [tenantId], references: [id])
  
  @@index([tenantId]) // Performance crítica
}

model Tenant {
  id    String @id @default(uuid())
  name  String
  users User[]
}


4. Manual de Configuração: Backend (NestJS)

Esta seção detalha como implementar a arquitetura que substitui o Azure APIM. O código deve residir em /Users/alc/Documents/Projetos/GED/system/backend.

4.1. Dependências Obrigatórias

Instale estes pacotes antes de iniciar qualquer lógica de negócio:

npm install @nestjs/throttler @nestjs/swagger @nestjs/bullmq bullmq class-validator class-transformer helmet nestjs-cls compression csurf nest-winston winston


4.2. Configuração do main.ts (O "Porteiro")

Este arquivo configura a segurança de borda.

import { NestFactory } from '@nestjs/core';
import { AppModule } from './app.module';
import { ValidationPipe } from '@nestjs/common';
import helmet from 'helmet';
import * as compression from 'compression';
import { DocumentBuilder, SwaggerModule } from '@nestjs/swagger';

async function bootstrap() {
  const app = await NestFactory.create(AppModule);

  // 1. Segurança (Substitui Azure WAF/Security Headers)
  // Configuração rígida de CSP (Content Security Policy) para evitar XSS
  app.use(helmet({
    contentSecurityPolicy: {
      directives: {
        defaultSrc: ["'self'"],
        scriptSrc: ["'self'", "'unsafe-inline'"], // Ajustar conforme necessidade do Angular
        styleSrc: ["'self'", "'unsafe-inline'"],
        imgSrc: ["'self'", 'data:', 'https:'],
      },
    },
    hidePoweredBy: true, // Remove header "X-Powered-By: Express" (Informação para hackers)
    xssFilter: true,     // Ativa filtro XSS do navegador
  }));
  
  // 2. Performance (Gzip compression)
  app.use(compression());

  // 3. CORS (Fundamental para Angular Fuse)
  // Deve ser restritivo em produção
  app.enableCors({
    origin: process.env.FRONTEND_URL || 'http://localhost:4200',
    methods: 'GET,HEAD,PUT,PATCH,POST,DELETE',
    credentials: true,
  });

  // 4. Validação Global (Substitui APIM Schema Validation)
  app.useGlobalPipes(new ValidationPipe({
    whitelist: true, // Remove campos hackers que não estão no DTO (Parameter Pollution)
    forbidNonWhitelisted: true, // Erro se enviar lixo
    transform: true, // Converte tipos automaticamente
    disableErrorMessages: process.env.NODE_ENV === 'production', // Não vazar stack trace em prod
  }));

  // 5. Documentação (Substitui Azure Developer Portal)
  if (process.env.NODE_ENV !== 'production') {
    const config = new DocumentBuilder()
      .setTitle('SaaS Enterprise API')
      .setDescription('API documentation for Frontend Consumers')
      .setVersion('1.0')
      .addBearerAuth()
      .build();
    const document = SwaggerModule.createDocument(app, config);
    SwaggerModule.setup('api/docs', app, document);
  }

  await app.listen(3000);
}
bootstrap();


4.3. Implementação do Multi-tenancy (Middleware)

Não confie no desenvolvedor para filtrar dados. Use nestjs-cls para injetar o tenant automaticamente.

Passo 1: No AppModule, configure o ClsModule:

ClsModule.forRoot({
  global: true,
  middleware: {
    mount: true,
    setup: (cls, req) => {
      // Extrai o tenant do Token JWT e salva no contexto da requisição
      const user = req['user']; // Popula pelo AuthGuard
      if (user) {
         cls.set('TENANT_ID', user.tenantId);
      }
    },
  },
}),


Passo 2: Crie um Service Abstrato ou Extension do Prisma que sempre leia cls.get('TENANT_ID') e aplique no where.

5. Manual de Configuração: Frontend (Angular Fuse)

O template Fuse é poderoso, mas precisa ser "domado" para uso corporativo. O código reside em /Users/alc/Documents/Projetos/GED/system/frontend.

5.1. Limpeza Inicial (The "Purge")

O Fuse vem com demos de E-commerce, Academy, etc.

Vá em src/app/modules.

Delete todas as pastas exceto auth e landing (se for usar).

Remova as rotas correspondentes no arquivo app.routes.ts.

Objetivo: Deixar o build leve e focar apenas no seu negócio.

5.2. Desativando a Mock API

O Fuse intercepta requisições HTTP para simular um backend. Isso deve ser morto imediatamente.

Vá em src/app/core/auth/auth.interceptor.ts.

Remova qualquer lógica que redirecione para a Mock API.

No arquivo app.config.ts (ou module), remova o MockApiModule.

5.3. Integração com a API NestJS

Crie um arquivo src/environments/environment.ts:

export const environment = {
    production: false,
    apiUrl: 'http://localhost:3000'
};


Configure os serviços do Angular para sempre usar essa variável. Nunca faça hardcode de URLs nos componentes.

5.4. Interface Compartilhada

Para garantir a tipagem "Enterprise":

Gere o cliente do Swagger no NestJS.

Use o openapi-generator-cli para criar as interfaces no Angular automaticamente.

Comando: openapi-generator-cli generate -i http://localhost:3000/api/docs-json -g typescript-angular -o src/app/core/api

6. Checklist de "Definition of Done" (DoD)

Para uma funcionalidade ser considerada pronta nesta corporação, ela deve:

[ ] Estar tipada (TypeScript Strict Mode) no Front e no Back.

[ ] Ter DTOs validados com class-validator no NestJS.

[ ] Ter migração de banco de dados (prisma migrate) versionada.

[ ] O código SQL gerado deve filtrar pelo tenantId (SaaS Isolation).

[ ] Estar coberta por Swagger (@ApiProperty).

[ ] Passar no pipeline de CI/CD sem warnings.

7. Manual de Segurança e Proteção Contra Pentests (OWASP Hardening)

Esta seção aborda as proteções exigidas em auditorias de segurança corporativas. A falha em qualquer um destes itens pode bloquear o Go-Live.

7.1. Proteção contra Injection (SQL/NoSQL)

Risco: Hacker injeta código SQL no login.
Solução: O uso obrigatório do Prisma ORM elimina este risco nativamente, pois ele usa Prepared Statements.

Regra: Nunca concatenar strings em queries SQL puras (prisma.$queryRaw). Sempre usar parâmetros tipados.

7.2. Proteção contra Quebra de Autenticação

Risco: Senhas fracas ou vazadas.
Solução no NestJS:

Usar Argon2 (preferencial) ou Bcrypt para hash de senhas. Nunca MD5 ou SHA1.

Implementar Rate Limiting na rota de Login (/auth/login) usando @nestjs/throttler (Ex: máx 5 tentativas por minuto).

Tokens JWT devem ter tempo de expiração curto (ex: 15min) e usar estratégia de Refresh Token rotativo.

7.3. Exposição de Dados Sensíveis

Risco: API retorna o objeto User inteiro, incluindo o hash da senha ou campos internos.
Solução: Usar o ClassSerializerInterceptor globalmente.

No main.ts: app.useGlobalInterceptors(new ClassSerializerInterceptor(app.get(Reflector)));

Na Entity/DTO: Usar o decorator @Exclude() no campo password.

7.4. Proteção contra XSS (Cross-Site Scripting)

Risco: Hacker injeta script JS malicioso que rouba o Token do usuário.
Solução:

Helmet: Configurado no item 4.2 para bloquear scripts inline não autorizados.

Angular: O framework já sanitiza automaticamente qualquer dado exibido com {{ variavel }}. Nunca usar [innerHTML] sem passar pelo DomSanitizer.

7.5. Proteção contra DoS (Denial of Service)

Risco: Sobrecarga da API para derrubar o sistema.
Solução: O @nestjs/throttler deve estar ativo globalmente.

Configurar limite de payload (tamanho do body JSON) no main.ts para evitar upload de JSONs gigantes: app.use(json({ limit: '200kb' }));

7.6. Auditoria de Dependências (Supply Chain Attacks)

Risco: Usar uma biblioteca npm infectada.
Procedimento: O pipeline de CI/CD (Azure DevOps/GitHub Actions) deve rodar npm audit --production antes do build. Se houver vulnerabilidade "High" ou "Critical", o deploy falha automaticamente.

8. Observabilidade e Logs (Substituto do APIM Analytics)

O Azure APIM fornece gráficos bonitos de uso. Como estamos economizando, precisamos implementar isso via código para não voar às cegas.

8.1. Logs Estruturados (Structured Logging)

Ferramenta: nest-winston
Objetivo: Saber QUEM fez O QUE e QUANDO.
Padrão: Todo log deve conter o tenantId e traceId.

// Exemplo de Log Obrigatório
this.logger.log({
  level: 'info',
  message: 'Relatório Gerado',
  tenantId: cls.get('TENANT_ID'), // Rastreabilidade do SaaS
  userId: user.id,
  duration: '150ms'
});


8.2. Monitoramento de Saúde (Health Checks)

Ferramenta: @nestjs/terminus
Endpoint: /health
Função: O Kubernetes ou serviço de monitoramento deve chamar essa rota a cada 30s. Se o Redis ou o Postgres caírem, a rota retorna 503 e o time de DevOps é alertado imediatamente.

9. DevOps & CI/CD Strategy (Automação Enterprise)

Como não usamos o Azure PaaS, a responsabilidade do Deploy e Migrations é 100% do Pipeline (Azure DevOps / GitHub Actions).

9.1. Fluxo de Git (GitFlow Simplificado)

main: Produção (deploy automático apenas se passar na tag de aprovação).

develop: Staging/Homologação (deploy automático a cada commit).

feat/xyz: Desenvolvimento local (apenas roda testes no Pull Request).

9.2. Estágios do Pipeline (CI)

Toda vez que um Pull Request é aberto, o pipeline executa:

Audit Security: npm audit --production. Se tiver vulnerabilidade crítica, o build QUEBRA.

Lint Check: npm run lint. Se o código estiver feio, o build QUEBRA.

Unit Tests: npm run test. Se a lógica falhar, o build QUEBRA.

Build Docker: Cria a imagem saas-backend:latest e envia para o Docker Hub (ou Azure Container Registry).

9.3. Estágios do Pipeline (CD) - O Deploy Real

Ao aprovar o merge para main, o pipeline acessa o servidor Linux via SSH e executa:

Pull da nova imagem: docker pull saas-backend:latest

Database Migration: O container roda npx prisma migrate deploy.

Nota: Isso garante que o banco de dados muda estrutura ANTES do código novo rodar.

Rolling Update: docker-compose up -d --no-deps --build app

Substitui o container antigo pelo novo com downtime mínimo (< 2s).

9.4. Gestão de Segredos (Vault)

Nunca commitar arquivos .env.

As variáveis (DB_PASS, JWT_SECRET) devem ser injetadas pelo Pipeline como "Environment Variables" na hora de rodar o container.

Aprovação Final:
Este documento serve como guia mestre para a implementação do sistema SaaS de R$ 500k. Qualquer desvio arquitetural deve ser aprovado pela liderança técnica.