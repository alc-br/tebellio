# Cenarios de Teste - RF072 - Frontend

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF072 - Validacao de Paginacao
**Camada:** Frontend
**Status:** Planejamento

---

## Informacoes Gerais

### Escopo
Validacao da interface de usuario para insercao de paginas, visualizacao de lacunas e correcao de paginacao.

### Tecnologias
- Angular 15+
- Jasmine/Karma
- Angular Testing Library

### Estrategia
Testes mockados (sem backend real), focando em componentes, validacoes de UI e interacoes do usuario.

---

## UC01 - Validar Insercao Simplex (UI)

### CN01-FE - Formulario de Upload Simplex

**Objetivo:** Validar interface de upload para livro Simplex

**Pre-condicoes:**
- Usuario autenticado
- Livro SIMPLEX selecionado
- Componente UploadPaginaComponent carregado

**Passos:**
1. Renderizar componente de upload
2. Verificar que campo "Tipo de Pagina" esta desabilitado
3. Verificar que valor padrao e "FRENTE"
4. Verificar que opcao "VERSO" nao esta disponivel

**Resultado Esperado:**
```html
<form [formGroup]="uploadForm">
  <input type="file" formControlName="imagem" accept="image/*">
  <select formControlName="tipoPagina" [disabled]="true">
    <option value="FRENTE" selected>Frente</option>
    <!-- VERSO nao renderizado para SIMPLEX -->
  </select>
  <button type="submit">Enviar</button>
</form>
```

**Validacoes UI:**
- Campo "Tipo de Pagina" visualmente desabilitado
- Tooltip explicativo: "Livro simples: apenas frente"
- Botao "Enviar" habilitado apenas com imagem valida

---

### CN02-FE - Feedback de Insercao Bem-Sucedida

**Objetivo:** Exibir feedback visual apos insercao com sucesso

**Pre-condicoes:**
- Upload realizado
- Backend retornou sucesso

**Mock Backend:**
```typescript
{
  success: true,
  pagina: {
    numero: 5,
    folha: 5,
    tipo: 'FRENTE'
  }
}
```

**Resultado Esperado:**
- Toast/snackbar verde: "Pagina 5 inserida com sucesso"
- Tabela de paginas atualizada automaticamente
- Formulario limpo para nova insercao

**Componente Angular:**
```typescript
afterUpload(response: any) {
  this.snackBar.open('Pagina 5 inserida com sucesso', 'OK', {
    duration: 3000,
    panelClass: ['success-snackbar']
  });
  this.listarPaginas(); // Refresh
  this.uploadForm.reset();
}
```

---

### CN03-FE - Mensagem de Erro Verso Rejeitado

**Objetivo:** Exibir erro quando backend rejeita verso em Simplex

**Pre-condicoes:**
- Usuario tentou enviar verso (cenario hipotetico, UI deveria prevenir)

**Mock Backend:**
```typescript
{
  success: false,
  error: {
    code: 'INVALID_PAGE_TYPE',
    message: 'Livro simplex nao aceita verso'
  }
}
```

**Resultado Esperado:**
- Toast/snackbar vermelho com mensagem do backend
- Formulario mantem dados (nao limpa)
- Foco retorna ao campo problemático

**UI:**
```html
<mat-error *ngIf="errorMessage">
  {{ errorMessage }}
</mat-error>
```

---

### CN04-FE - Selecao de Numero de Pagina Manual

**Objetivo:** Permitir usuario especificar numero de pagina

**Pre-condicoes:**
- Livro com lacunas (ex: paginas 1, 2, 4, 5)
- Usuario acessando "Inserir em posicao especifica"

**UI:**
```html
<mat-form-field>
  <mat-label>Numero da Pagina</mat-label>
  <input matInput type="number" formControlName="numeroPagina" min="1">
  <mat-hint>Deixe em branco para inserir automaticamente</mat-hint>
</mat-form-field>
```

**Validacoes:**
- Numero deve ser >= 1
- Se deixado em branco, backend calcula proximo disponivel
- Exibir aviso se numero ja existe

**Resultado Esperado:**
- Usuario digita "3"
- Sistema valida disponibilidade
- Upload preenche lacuna

---

### CN05-FE - Indicador Visual de Lacunas

**Objetivo:** Destacar paginas faltantes na listagem

**Pre-condicoes:**
- Livro com paginas: 1, 2, 4, 5 (falta 3)

**Resultado Esperado:**
```html
<table>
  <tr *ngFor="let pagina of paginas">
    <td>{{ pagina.numero }}</td>
    <td>
      <mat-icon *ngIf="pagina.existe" color="primary">check_circle</mat-icon>
      <mat-icon *ngIf="!pagina.existe" color="warn">error</mat-icon>
    </td>
  </tr>
</table>

<!-- Linha 3 aparece como lacuna -->
<tr class="lacuna-row">
  <td>3</td>
  <td>
    <mat-icon color="warn">error</mat-icon>
    <span>Pagina faltante</span>
    <button mat-button (click)="inserirPagina(3)">Inserir</button>
  </td>
</tr>
```

**Estilo CSS:**
```css
.lacuna-row {
  background-color: #fff3cd;
  border-left: 4px solid #ffc107;
}
```

---

## UC02 - Validar Insercao Duplex (UI)

### CN06-FE - Formulario de Upload Duplex

**Objetivo:** Validar interface de upload para livro Duplex

**Pre-condicoes:**
- Livro DUPLEX selecionado

**Resultado Esperado:**
```html
<form [formGroup]="uploadForm">
  <input type="file" formControlName="imagem" accept="image/*">

  <mat-radio-group formControlName="tipoPagina" required>
    <mat-radio-button value="FRENTE">Frente</mat-radio-button>
    <mat-radio-button value="VERSO">Verso</mat-radio-button>
  </mat-radio-group>

  <mat-form-field *ngIf="tipoPagina === 'VERSO'">
    <mat-label>Folha</mat-label>
    <input matInput type="number" formControlName="folha">
  </mat-form-field>

  <mat-checkbox formControlName="versoEmBranco" *ngIf="tipoPagina === 'VERSO'">
    Verso em branco (sem imagem)
  </mat-checkbox>

  <button type="submit" [disabled]="!uploadForm.valid">Enviar</button>
</form>
```

**Validacoes UI:**
- Radio buttons habilitados (ambos FRENTE e VERSO)
- Campo "Folha" aparece apenas se VERSO selecionado
- Checkbox "Verso em branco" desabilita upload de imagem

---

### CN07-FE - Indicador de Folha Parcial

**Objetivo:** Exibir status de folhas (VAZIA, PARCIAL, COMPLETA)

**Pre-condicoes:**
- Livro DUPLEX com folha 1 apenas com frente

**Resultado Esperado:**
```html
<div class="folha-card" [class.parcial]="folha.estado === 'PARCIAL'">
  <h3>Folha 1</h3>
  <div class="paginas">
    <div class="frente">
      <mat-icon color="primary">check</mat-icon>
      Pagina 1 (Frente)
    </div>
    <div class="verso pendente">
      <mat-icon color="warn">schedule</mat-icon>
      Pagina 2 (Verso) - Pendente
    </div>
  </div>
  <button mat-stroked-button (click)="inserirVerso(1)">
    Inserir Verso
  </button>
</div>
```

**Estilo:**
```css
.folha-card.parcial {
  border: 2px solid #ff9800;
}

.verso.pendente {
  opacity: 0.5;
  font-style: italic;
}
```

---

### CN08-FE - Bloqueio de Verso sem Frente (UI)

**Objetivo:** Desabilitar envio de verso se frente nao existe

**Pre-condicoes:**
- Livro DUPLEX
- Folha 1 vazia (sem frente)
- Usuario seleciona "VERSO"

**Resultado Esperado:**
```typescript
// Component
get versoDesabilitado(): boolean {
  const folha = this.uploadForm.get('folha').value;
  return this.tipoPagina === 'VERSO' && !this.folhaTemFrente(folha);
}

folhaTemFrente(folha: number): boolean {
  // Consulta lista de paginas
  return this.paginas.some(p => p.folha === folha && p.tipo === 'FRENTE');
}
```

**UI:**
```html
<button type="submit" [disabled]="versoDesabilitado">
  Enviar
</button>

<mat-error *ngIf="versoDesabilitado">
  A folha {{ folha }} nao possui frente. Insira a frente primeiro.
</mat-error>
```

---

### CN09-FE - Checkbox Verso em Branco

**Objetivo:** Permitir marcar verso como branco sem upload de imagem

**Pre-condicoes:**
- Livro DUPLEX
- Usuario selecionou "VERSO"

**Resultado Esperado:**
```html
<mat-checkbox formControlName="versoEmBranco" (change)="toggleVersoEmBranco($event)">
  Este verso esta em branco (nao possui conteudo)
</mat-checkbox>

<input type="file"
       formControlName="imagem"
       [required]="!versoEmBranco"
       [disabled]="versoEmBranco">
```

**Logica TypeScript:**
```typescript
toggleVersoEmBranco(event: MatCheckboxChange) {
  if (event.checked) {
    this.uploadForm.get('imagem').clearValidators();
    this.uploadForm.get('imagem').setValue(null);
  } else {
    this.uploadForm.get('imagem').setValidators([Validators.required]);
  }
  this.uploadForm.get('imagem').updateValueAndValidity();
}
```

---

### CN10-FE - Visualizacao de Folhas Completas

**Objetivo:** Exibir folhas completas com ambas paginas

**Pre-condicoes:**
- Livro DUPLEX com 3 folhas completas

**Resultado Esperado:**
```html
<div class="folhas-grid">
  <div *ngFor="let folha of folhasCompletas" class="folha-card completa">
    <h3>Folha {{ folha.numero }}</h3>

    <div class="paginas-layout">
      <div class="frente">
        <img [src]="folha.frente.imagemUrl" alt="Pagina {{ folha.frente.numero }}">
        <p>Pagina {{ folha.frente.numero }} (Frente)</p>
      </div>

      <div class="verso">
        <img *ngIf="!folha.verso.emBranco" [src]="folha.verso.imagemUrl" alt="Pagina {{ folha.verso.numero }}">
        <div *ngIf="folha.verso.emBranco" class="verso-branco">
          <mat-icon>insert_drive_file</mat-icon>
          <p>Verso em Branco</p>
        </div>
        <p>Pagina {{ folha.verso.numero }} (Verso)</p>
      </div>
    </div>

    <mat-chip-list>
      <mat-chip color="primary" selected>Completa</mat-chip>
    </mat-chip-list>
  </div>
</div>
```

---

## UC03 - Detectar Lacunas de Paginacao (UI)

### CN11-FE - Dashboard de Integridade

**Objetivo:** Exibir status geral de integridade do livro

**Pre-condicoes:**
- Usuario acessa "Validar Integridade"
- Backend retornou relatorio

**Mock Backend:**
```typescript
{
  livro_id: 'LIV-001',
  status: 'INCONSISTENTE',
  resumo: {
    total_paginas: 45,
    paginas_faltantes: 2,
    duplicidades: 1
  },
  lacunas: [
    { tipo: 'PAGINA_FALTANTE', numero: 15 },
    { tipo: 'PAGINA_FALTANTE', numero: 22 },
    { tipo: 'DUPLICIDADE', numero: 30 }
  ]
}
```

**Resultado Esperado:**
```html
<div class="integridade-dashboard">
  <mat-card>
    <mat-card-header>
      <mat-card-title>Status de Integridade</mat-card-title>
      <mat-icon [color]="statusColor">{{ statusIcon }}</mat-icon>
    </mat-card-header>

    <mat-card-content>
      <div class="resumo">
        <div class="metrica">
          <span class="label">Total de Paginas:</span>
          <span class="valor">45</span>
        </div>
        <div class="metrica alerta">
          <span class="label">Paginas Faltantes:</span>
          <span class="valor">2</span>
        </div>
        <div class="metrica erro">
          <span class="label">Duplicidades:</span>
          <span class="valor">1</span>
        </div>
      </div>

      <mat-divider></mat-divider>

      <h3>Inconsistencias Detectadas:</h3>
      <mat-list>
        <mat-list-item *ngFor="let lacuna of lacunas">
          <mat-icon mat-list-icon [color]="getSeveridadeColor(lacuna)">
            {{ getIconeLacuna(lacuna.tipo) }}
          </mat-icon>
          <div mat-line>{{ getDescricaoLacuna(lacuna) }}</div>
          <button mat-button (click)="corrigirLacuna(lacuna)">Corrigir</button>
        </mat-list-item>
      </mat-list>
    </mat-card-content>
  </mat-card>
</div>
```

---

### CN12-FE - Filtro de Lacunas por Tipo

**Objetivo:** Permitir filtrar lacunas por tipo

**Pre-condicoes:**
- Relatorio de integridade carregado

**Resultado Esperado:**
```html
<mat-button-toggle-group [(ngModel)]="filtroTipo">
  <mat-button-toggle value="TODOS">Todos</mat-button-toggle>
  <mat-button-toggle value="PAGINA_FALTANTE">Faltantes</mat-button-toggle>
  <mat-button-toggle value="VERSO_FALTANTE">Verso Faltante</mat-button-toggle>
  <mat-button-toggle value="DUPLICIDADE">Duplicidades</mat-button-toggle>
</mat-button-toggle-group>

<mat-list>
  <mat-list-item *ngFor="let lacuna of lacunasFiltradas">
    <!-- ... -->
  </mat-list-item>
</mat-list>
```

**TypeScript:**
```typescript
get lacunasFiltradas() {
  if (this.filtroTipo === 'TODOS') {
    return this.lacunas;
  }
  return this.lacunas.filter(l => l.tipo === this.filtroTipo);
}
```

---

### CN13-FE - Visualizacao de Sequencia com Lacunas

**Objetivo:** Exibir linha do tempo visual da paginacao

**Pre-condicoes:**
- Livro com paginas: 1, 2, 4, 5, 7, 8 (faltas: 3, 6)

**Resultado Esperado:**
```html
<div class="sequencia-timeline">
  <div *ngFor="let item of timeline"
       [class]="item.classe"
       [matTooltip]="item.tooltip">
    <span class="numero">{{ item.numero }}</span>
    <mat-icon *ngIf="item.existe">check</mat-icon>
    <mat-icon *ngIf="!item.existe">close</mat-icon>
  </div>
</div>
```

**TypeScript:**
```typescript
gerarTimeline(): any[] {
  const timeline = [];
  const ultimaPagina = Math.max(...this.paginas.map(p => p.numero));

  for (let i = 1; i <= ultimaPagina; i++) {
    const existe = this.paginas.some(p => p.numero === i);
    timeline.push({
      numero: i,
      existe: existe,
      classe: existe ? 'pagina-existente' : 'pagina-faltante',
      tooltip: existe ? `Pagina ${i} - OK` : `Pagina ${i} - FALTANTE`
    });
  }

  return timeline;
}
```

**CSS:**
```css
.sequencia-timeline {
  display: flex;
  gap: 5px;
}

.pagina-existente {
  background-color: #4caf50;
  color: white;
}

.pagina-faltante {
  background-color: #f44336;
  color: white;
}
```

---

### CN14-FE - Exportar Relatorio PDF

**Objetivo:** Permitir exportar relatorio de integridade como PDF

**Pre-condicoes:**
- Relatorio de integridade exibido

**Resultado Esperado:**
```html
<button mat-raised-button color="primary" (click)="exportarPDF()">
  <mat-icon>picture_as_pdf</mat-icon>
  Exportar Relatorio
</button>
```

**TypeScript:**
```typescript
exportarPDF() {
  this.integridadeService.gerarRelatorioPDF(this.livroId).subscribe(blob => {
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `integridade-${this.livroId}.pdf`;
    a.click();
  });
}
```

---

### CN15-FE - Badge de Status no Menu

**Objetivo:** Exibir badge indicando lacunas no menu do livro

**Pre-condicoes:**
- Livro com lacunas detectadas

**Resultado Esperado:**
```html
<button mat-menu-item [routerLink]="['/livros', livro.id]">
  {{ livro.codigo }}
  <mat-icon matBadge="3" matBadgeColor="warn" *ngIf="livro.totalLacunas > 0">
    warning
  </mat-icon>
</button>
```

---

## UC04 - Corrigir Sequencia de Paginas (UI)

### CN16-FE - Wizard de Correcao

**Objetivo:** Guiar usuario atraves de correcao de lacuna

**Pre-condicoes:**
- Usuario clicou em "Corrigir" em uma lacuna

**Resultado Esperado:**
```html
<mat-horizontal-stepper>
  <!-- Passo 1: Tipo de Correcao -->
  <mat-step label="Tipo de Correcao">
    <h3>Como deseja corrigir a pagina {{ paginaFaltante }}?</h3>
    <mat-radio-group [(ngModel)]="tipoCorrecao">
      <mat-radio-button value="INSERIR_PAGINA">
        Inserir imagem da pagina
      </mat-radio-button>
      <mat-radio-button value="MARCAR_BRANCO">
        Marcar como pagina em branco
      </mat-radio-button>
      <mat-radio-button value="RENUMERAR">
        Renumerar paginas subsequentes
      </mat-radio-button>
    </mat-radio-group>
    <button mat-button matStepperNext>Proximo</button>
  </mat-step>

  <!-- Passo 2: Dados -->
  <mat-step label="Dados">
    <div *ngIf="tipoCorrecao === 'INSERIR_PAGINA'">
      <input type="file" (change)="onFileSelect($event)">
    </div>
    <div *ngIf="tipoCorrecao === 'MARCAR_BRANCO'">
      <mat-form-field>
        <mat-label>Justificativa</mat-label>
        <textarea matInput [(ngModel)]="justificativa"></textarea>
      </mat-form-field>
    </div>
    <button mat-button matStepperPrevious>Voltar</button>
    <button mat-button matStepperNext>Proximo</button>
  </mat-step>

  <!-- Passo 3: Confirmacao -->
  <mat-step label="Confirmacao">
    <p>Confirmar correcao:</p>
    <ul>
      <li>Tipo: {{ tipoCorrecao }}</li>
      <li>Pagina: {{ paginaFaltante }}</li>
    </ul>
    <button mat-button matStepperPrevious>Voltar</button>
    <button mat-raised-button color="primary" (click)="aplicarCorrecao()">
      Aplicar Correcao
    </button>
  </mat-step>
</mat-horizontal-stepper>
```

---

### CN17-FE - Confirmacao de Renumeracao

**Objetivo:** Solicitar confirmacao antes de renumerar

**Pre-condicoes:**
- Usuario selecionou "Renumerar"

**Resultado Esperado:**
```html
<mat-dialog>
  <h2 mat-dialog-title>Atencao: Renumeracao</h2>
  <mat-dialog-content>
    <p>Esta operacao ira renumerar <strong>{{ paginasAfetadas }}</strong> paginas.</p>
    <p>Paginas 11-20 serao renumeradas para 10-19.</p>
    <mat-divider></mat-divider>
    <p><strong>Esta acao nao pode ser desfeita.</strong></p>
  </mat-dialog-content>
  <mat-dialog-actions>
    <button mat-button mat-dialog-close>Cancelar</button>
    <button mat-raised-button color="warn" (click)="confirmarRenumeracao()">
      Confirmar Renumeracao
    </button>
  </mat-dialog-actions>
</mat-dialog>
```

---

### CN18-FE - Historico de Auditorias

**Objetivo:** Exibir historico de correcoes realizadas

**Pre-condicoes:**
- Livro com correcoes auditadas

**Resultado Esperado:**
```html
<mat-expansion-panel>
  <mat-expansion-panel-header>
    <mat-panel-title>Historico de Correcoes</mat-panel-title>
  </mat-expansion-panel-header>

  <mat-list>
    <mat-list-item *ngFor="let auditoria of auditorias">
      <mat-icon mat-list-icon>history</mat-icon>
      <div mat-line>
        <strong>{{ auditoria.tipo_correcao }}</strong> - Pagina {{ auditoria.pagina_afetada }}
      </div>
      <div mat-line>{{ auditoria.data | date:'dd/MM/yyyy HH:mm' }} - {{ auditoria.usuario }}</div>
      <div mat-line class="justificativa">{{ auditoria.justificativa }}</div>
    </mat-list-item>
  </mat-list>
</mat-expansion-panel>
```

---

### CN19-FE - Feedback de Erro em Correcao

**Objetivo:** Exibir erro quando correcao e invalida

**Pre-condicoes:**
- Usuario tentou correcao que cria nova inconsistencia

**Mock Backend:**
```typescript
{
  success: false,
  error: {
    code: 'INVALID_CORRECTION',
    message: 'Correcao criaria nova inconsistencia',
    details: {
      conflito: 'Pagina 4 ja existe'
    }
  }
}
```

**Resultado Esperado:**
```html
<mat-error class="correcao-erro">
  <mat-icon>error</mat-icon>
  <div>
    <strong>Correcao Invalida</strong>
    <p>{{ erro.message }}</p>
    <p class="detalhes">{{ erro.details.conflito }}</p>
  </div>
</mat-error>
```

---

### CN20-FE - Progresso de Correcao em Lote

**Objetivo:** Exibir progresso ao corrigir multiplas lacunas

**Pre-condicoes:**
- Usuario selecionou correcao em lote

**Resultado Esperado:**
```html
<mat-progress-bar mode="determinate" [value]="progressoCorrecao"></mat-progress-bar>

<div class="correcao-status">
  <p>Corrigindo {{ correcaoAtual }} de {{ totalCorrecoes }}</p>
  <mat-list>
    <mat-list-item *ngFor="let item of correcoes">
      <mat-icon mat-list-icon [color]="getStatusColor(item.status)">
        {{ getStatusIcon(item.status) }}
      </mat-icon>
      <div mat-line>Pagina {{ item.numero }}</div>
      <div mat-line>{{ item.statusTexto }}</div>
    </mat-list-item>
  </mat-list>
</div>
```

**TypeScript:**
```typescript
async corrigirEmLote(lacunas: Lacuna[]) {
  this.totalCorrecoes = lacunas.length;

  for (let i = 0; i < lacunas.length; i++) {
    this.correcaoAtual = i + 1;
    this.progressoCorrecao = (this.correcaoAtual / this.totalCorrecoes) * 100;

    try {
      await this.corrigirLacuna(lacunas[i]);
      this.correcoes[i].status = 'SUCESSO';
    } catch (error) {
      this.correcoes[i].status = 'ERRO';
      this.correcoes[i].statusTexto = error.message;
    }
  }
}
```

---

## Cenarios de Responsividade

### CN21-FE - Layout Mobile

**Objetivo:** Validar adaptacao para dispositivos moveis

**Pre-condicoes:**
- Viewport < 768px

**Resultado Esperado:**
```css
@media (max-width: 768px) {
  .folhas-grid {
    grid-template-columns: 1fr; /* coluna unica */
  }

  .sequencia-timeline {
    flex-wrap: wrap;
  }

  .integridade-dashboard {
    padding: 10px;
  }
}
```

**Validacoes:**
- Cards de folhas em coluna unica
- Botoes de acao em tamanho touch-friendly (min 44px)
- Timeline quebra em multiplas linhas

---

## Matriz de Cobertura

| Caso de Uso | Cenarios Frontend | Componentes Testados |
|-------------|-------------------|----------------------|
| UC01 | CN01-CN05 | UploadPaginaComponent, PaginaListComponent |
| UC02 | CN06-CN10 | UploadPaginaDuplexComponent, FolhaCardComponent |
| UC03 | CN11-CN15 | IntegridadeDashboardComponent, TimelineComponent |
| UC04 | CN16-CN20 | CorrecaoWizardComponent, AuditoriaListComponent |
| Responsivo | CN21 | Todos |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
