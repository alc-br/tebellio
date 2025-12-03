# Cenarios de Teste E2E - RF031

**Versao:** 1.0 | **Data:** 2025-12-01 | **RF:** RF031

---

## Resumo: 12 cenarios | Framework: Cypress

---

## Happy Path

### CN-E2E-01 - Aplicar filtro e visualizar resultados

- **Fluxo:**
  1. Navegar para /busca
  2. Abrir painel de filtros
  3. Selecionar "Nascimento"
  4. Clicar em "Aplicar Filtros"
  5. Verificar lista filtrada
  6. Verificar tag "Nascimento"

### CN-E2E-02 - Filtro de data predefinido

- **Fluxo:**
  1. Abrir painel de filtros
  2. Selecionar "Ultimo mes"
  3. Aplicar filtros
  4. Verificar resultados do ultimo mes

### CN-E2E-03 - Filtro de data personalizado

- **Fluxo:**
  1. Abrir painel de filtros
  2. Selecionar "Personalizado"
  3. Definir data inicio: 01/01/2024
  4. Definir data fim: 31/12/2024
  5. Aplicar filtros
  6. Verificar resultados de 2024

---

## Filtros Combinados

### CN-E2E-04 - Multiplos filtros aplicados

- **Fluxo:**
  1. Selecionar "Nascimento" + "Casamento"
  2. Selecionar "Ultimo mes"
  3. Aplicar filtros
  4. Verificar resultados combinados

### CN-E2E-05 - Remover filtro individual via tag

- **Fluxo:**
  1. Aplicar 3 filtros
  2. Clicar X na tag "Nascimento"
  3. Verificar filtro removido
  4. Verificar resultados atualizados

### CN-E2E-06 - Limpar todos filtros

- **Fluxo:**
  1. Aplicar multiplos filtros
  2. Clicar "Limpar Filtros"
  3. Verificar todos filtros removidos
  4. Verificar resultados completos

---

## Facetas e Agregacoes

### CN-E2E-07 - Contadores de facetas exibidos

- **Fluxo:**
  1. Abrir painel de filtros
  2. Verificar contadores ao lado de cada opcao
  3. Exemplo: "Nascimento (150)"

### CN-E2E-08 - Facetas atualizam com filtros

- **Fluxo:**
  1. Aplicar filtro "Ano: 2024"
  2. Verificar contadores atualizados
  3. Contadores refletem apenas 2024

---

## Persistencia

### CN-E2E-09 - Filtros persistem na URL

- **Fluxo:**
  1. Aplicar filtros
  2. Verificar URL: ?tipo=NASCIMENTO&periodo=ultimo_mes
  3. Recarregar pagina
  4. Verificar filtros mantidos

### CN-E2E-10 - Compartilhar link com filtros

- **Fluxo:**
  1. Aplicar filtros
  2. Copiar URL
  3. Abrir em nova aba
  4. Verificar mesmos filtros aplicados

---

## Performance

### CN-E2E-11 - Filtros aplicam em < 2s

- **Fluxo:**
  1. Aplicar filtros complexos
  2. Medir tempo ate resultados
  3. Verificar < 2 segundos

### CN-E2E-12 - Facetas carregam rapido

- **Fluxo:**
  1. Abrir painel de filtros
  2. Medir tempo ate contadores
  3. Verificar < 1 segundo

---

## Historico

| Versao | Data | Autor |
|--------|------|-------|
| 1.0 | 2025-12-01 | Agente Architect |
