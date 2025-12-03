import { NestFactory, Reflector } from '@nestjs/core';
import { AppModule } from './app.module';
import { ValidationPipe, ClassSerializerInterceptor } from '@nestjs/common';
import helmet from 'helmet';
import * as compression from 'compression';
import { DocumentBuilder, SwaggerModule } from '@nestjs/swagger';
import { json } from 'express';

async function bootstrap() {
  const app = await NestFactory.create(AppModule);

  // 1. Segurança (Substitui Azure WAF/Security Headers)
  // Configuração rígida de CSP (Content Security Policy) para evitar XSS
  app.use(
    helmet({
      contentSecurityPolicy: {
        directives: {
          defaultSrc: ["'self'"],
          scriptSrc: ["'self'", "'unsafe-inline'"], // Ajustar conforme necessidade do Angular
          styleSrc: ["'self'", "'unsafe-inline'"],
          imgSrc: ["'self'", 'data:', 'https:'],
        },
      },
      hidePoweredBy: true, // Remove header "X-Powered-By: Express" (Informação para hackers)
      xssFilter: true, // Ativa filtro XSS do navegador
    }),
  );

  // 2. Performance (Gzip compression)
  app.use(compression());

  // 3. Proteção contra DoS (Limite de payload)
  app.use(json({ limit: '200kb' }));

  // 4. CORS (Fundamental para Angular Fuse)
  // Deve ser restritivo em produção
  app.enableCors({
    origin: process.env.FRONTEND_URL || 'http://localhost:4200',
    methods: 'GET,HEAD,PUT,PATCH,POST,DELETE',
    credentials: true,
  });

  // 5. Validação Global (Substitui APIM Schema Validation)
  app.useGlobalPipes(
    new ValidationPipe({
      whitelist: true, // Remove campos hackers que não estão no DTO (Parameter Pollution)
      forbidNonWhitelisted: true, // Erro se enviar lixo
      transform: true, // Converte tipos automaticamente
      disableErrorMessages: process.env.NODE_ENV === 'production', // Não vazar stack trace em prod
    }),
  );

  // 6. Serialização Global (Protege contra vazamento de dados sensíveis)
  app.useGlobalInterceptors(new ClassSerializerInterceptor(app.get(Reflector)));

  // 7. Documentação (Substitui Azure Developer Portal)
  if (process.env.NODE_ENV !== 'production') {
    const config = new DocumentBuilder()
      .setTitle('GED Notarial SaaS API')
      .setDescription('API documentation for Frontend Consumers')
      .setVersion('1.0')
      .addBearerAuth()
      .build();
    const document = SwaggerModule.createDocument(app, config);
    SwaggerModule.setup('api/docs', app, document);
  }

  const port = process.env.PORT || 3000;
  await app.listen(port);
  console.log(`🚀 Application is running on: http://localhost:${port}`);
  if (process.env.NODE_ENV !== 'production') {
    console.log(`📚 Swagger docs available at: http://localhost:${port}/api/docs`);
  }
}
bootstrap();
