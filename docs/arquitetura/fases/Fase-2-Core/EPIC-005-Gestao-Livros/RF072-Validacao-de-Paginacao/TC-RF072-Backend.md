# Casos de Teste - RF072 - Backend

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF072 - Validacao de Paginacao
**Camada:** Backend
**Status:** Planejamento

---

## Informacoes Gerais

### Objetivo
Casos de teste executaveis para validacao de paginacao no backend.

### Ferramenta
- Pytest
- Pytest-mock
- Factory Boy (fixtures)

### Cobertura Esperada
- Minima: 80%
- Alvo: 90%

---

## Configuracao de Testes

### Fixtures Comuns

```python
# conftest.py

import pytest
from factories import LivroFactory, PaginaFactory

@pytest.fixture
def livro_simplex(db):
    """Livro configurado como SIMPLEX"""
    return LivroFactory.create(
        codigo='LIV-001',
        tipo='REGISTRO',
        modo_paginacao='SIMPLEX'
    )

@pytest.fixture
def livro_duplex(db):
    """Livro configurado como DUPLEX"""
    return LivroFactory.create(
        codigo='LIV-002',
        tipo='REGISTRO',
        modo_paginacao='DUPLEX'
    )

@pytest.fixture
def livro_simplex_com_paginas(livro_simplex):
    """Livro SIMPLEX com paginas 1, 2, 4, 5"""
    PaginaFactory.create(livro=livro_simplex, numero=1, folha=1)
    PaginaFactory.create(livro=livro_simplex, numero=2, folha=2)
    PaginaFactory.create(livro=livro_simplex, numero=4, folha=4)
    PaginaFactory.create(livro=livro_simplex, numero=5, folha=5)
    return livro_simplex

@pytest.fixture
def livro_duplex_com_folhas(livro_duplex):
    """Livro DUPLEX com 2 folhas completas"""
    # Folha 1
    PaginaFactory.create(livro=livro_duplex, numero=1, folha=1, tipo='FRENTE')
    PaginaFactory.create(livro=livro_duplex, numero=2, folha=1, tipo='VERSO')
    # Folha 2
    PaginaFactory.create(livro=livro_duplex, numero=3, folha=2, tipo='FRENTE')
    PaginaFactory.create(livro=livro_duplex, numero=4, folha=2, tipo='VERSO')
    return livro_duplex
```

---

## TC01 - Validacao Simplex

### TC01.01 - Inserir Primeira Pagina Simplex

```python
def test_inserir_primeira_pagina_simplex(client, livro_simplex):
    """
    Cenario: CN01-BE
    Dado um livro SIMPLEX vazio
    Quando inserir primeira pagina
    Entao deve criar pagina 1
    """
    # Arrange
    payload = {
        'imagem': 'base64_image_data',
        'tipo_pagina': 'FRENTE'
    }

    # Act
    response = client.post(
        f'/api/v1/livros/{livro_simplex.id}/paginas',
        json=payload
    )

    # Assert
    assert response.status_code == 201
    data = response.json()
    assert data['success'] is True
    assert data['pagina']['numero'] == 1
    assert data['pagina']['folha'] == 1
    assert data['pagina']['tipo'] == 'FRENTE'

    # Verificar no banco
    pagina = Pagina.objects.get(livro=livro_simplex, numero=1)
    assert pagina is not None
```

---

### TC01.02 - Inserir Multiplas Paginas Sequenciais

```python
def test_inserir_paginas_sequenciais_simplex(client, livro_simplex):
    """
    Cenario: CN02-BE
    Dado um livro SIMPLEX
    Quando inserir 5 paginas sequenciais
    Entao deve criar paginas 1 a 5
    """
    # Arrange & Act
    for i in range(1, 6):
        response = client.post(
            f'/api/v1/livros/{livro_simplex.id}/paginas',
            json={'imagem': f'image_{i}', 'tipo_pagina': 'FRENTE'}
        )
        assert response.status_code == 201
        assert response.json()['pagina']['numero'] == i

    # Assert
    assert Pagina.objects.filter(livro=livro_simplex).count() == 5
    assert livro_simplex.ultima_pagina() == 5
```

---

### TC01.03 - Rejeitar Verso em Simplex

```python
def test_rejeitar_verso_em_simplex(client, livro_simplex):
    """
    Cenario: CN03-BE
    Dado um livro SIMPLEX
    Quando tentar inserir verso
    Entao deve retornar erro 400
    """
    # Arrange
    payload = {
        'imagem': 'base64_image',
        'tipo_pagina': 'VERSO'
    }

    # Act
    response = client.post(
        f'/api/v1/livros/{livro_simplex.id}/paginas',
        json=payload
    )

    # Assert
    assert response.status_code == 400
    data = response.json()
    assert data['success'] is False
    assert data['error']['code'] == 'INVALID_PAGE_TYPE'
    assert 'simplex nao aceita verso' in data['error']['message'].lower()
    assert Pagina.objects.filter(livro=livro_simplex).count() == 0
```

---

### TC01.04 - Inserir Pagina em Posicao Especifica

```python
def test_inserir_pagina_posicao_especifica(client, livro_simplex_com_paginas):
    """
    Cenario: CN04-BE
    Dado livro com paginas 1, 2, 4, 5
    Quando inserir pagina 3
    Entao deve preencher lacuna
    """
    # Arrange
    payload = {
        'imagem': 'image_3',
        'numero_pagina': 3,
        'tipo_pagina': 'FRENTE'
    }

    # Act
    response = client.post(
        f'/api/v1/livros/{livro_simplex_com_paginas.id}/paginas',
        json=payload
    )

    # Assert
    assert response.status_code == 201
    assert response.json()['pagina']['numero'] == 3

    # Verificar sequencia completa
    numeros = list(
        Pagina.objects.filter(livro=livro_simplex_com_paginas)
        .values_list('numero', flat=True)
        .order_by('numero')
    )
    assert numeros == [1, 2, 3, 4, 5]
```

---

### TC01.05 - Rejeitar Pagina Duplicada

```python
def test_rejeitar_pagina_duplicada_simplex(client, livro_simplex_com_paginas):
    """
    Cenario: CN05-BE
    Dado livro com pagina 2
    Quando tentar inserir pagina 2 novamente
    Entao deve retornar erro 409
    """
    # Arrange
    payload = {
        'imagem': 'new_image',
        'numero_pagina': 2,
        'tipo_pagina': 'FRENTE'
    }

    # Act
    response = client.post(
        f'/api/v1/livros/{livro_simplex_com_paginas.id}/paginas',
        json=payload
    )

    # Assert
    assert response.status_code == 409
    data = response.json()
    assert data['error']['code'] == 'DUPLICATE_PAGE'
    assert data['error']['details']['numero_existente'] == 2
```

---

## TC02 - Validacao Duplex

### TC02.01 - Inserir Frente em Duplex

```python
def test_inserir_frente_duplex(client, livro_duplex):
    """
    Cenario: CN06-BE
    Dado livro DUPLEX vazio
    Quando inserir frente
    Entao deve criar pagina 1 e marcar folha como PARCIAL
    """
    # Arrange
    payload = {
        'imagem': 'frente_image',
        'tipo_pagina': 'FRENTE'
    }

    # Act
    response = client.post(
        f'/api/v1/livros/{livro_duplex.id}/paginas',
        json=payload
    )

    # Assert
    assert response.status_code == 201
    data = response.json()
    assert data['pagina']['numero'] == 1
    assert data['pagina']['folha'] == 1
    assert data['pagina']['tipo'] == 'FRENTE'
    assert data['folha_estado'] == 'PARCIAL'
    assert data['proximo_esperado'] == 'VERSO'
```

---

### TC02.02 - Inserir Verso Apos Frente

```python
def test_inserir_verso_apos_frente(client, livro_duplex):
    """
    Cenario: CN07-BE
    Dado livro com frente da folha 1
    Quando inserir verso
    Entao deve completar folha 1
    """
    # Arrange - inserir frente primeiro
    PaginaFactory.create(
        livro=livro_duplex,
        numero=1,
        folha=1,
        tipo='FRENTE'
    )

    payload = {
        'imagem': 'verso_image',
        'tipo_pagina': 'VERSO',
        'folha': 1
    }

    # Act
    response = client.post(
        f'/api/v1/livros/{livro_duplex.id}/paginas',
        json=payload
    )

    # Assert
    assert response.status_code == 201
    data = response.json()
    assert data['pagina']['numero'] == 2
    assert data['pagina']['folha'] == 1
    assert data['pagina']['tipo'] == 'VERSO'
    assert data['folha_estado'] == 'COMPLETA'
    assert data['proximo_esperado'] == 'FRENTE'
```

---

### TC02.03 - Rejeitar Verso sem Frente

```python
def test_rejeitar_verso_sem_frente(client, livro_duplex):
    """
    Cenario: CN08-BE
    Dado livro DUPLEX vazio
    Quando tentar inserir verso antes de frente
    Entao deve retornar erro 400
    """
    # Arrange
    payload = {
        'imagem': 'verso_image',
        'tipo_pagina': 'VERSO',
        'folha': 1
    }

    # Act
    response = client.post(
        f'/api/v1/livros/{livro_duplex.id}/paginas',
        json=payload
    )

    # Assert
    assert response.status_code == 400
    data = response.json()
    assert data['error']['code'] == 'MISSING_FRONT_PAGE'
    assert 'insira a frente primeiro' in data['error']['message'].lower()
```

---

### TC02.04 - Marcar Verso em Branco

```python
def test_marcar_verso_em_branco(client, livro_duplex):
    """
    Cenario: CN09-BE
    Dado livro com frente da folha 1
    Quando marcar verso como branco
    Entao deve completar folha sem imagem
    """
    # Arrange
    PaginaFactory.create(
        livro=livro_duplex,
        numero=1,
        folha=1,
        tipo='FRENTE'
    )

    payload = {
        'tipo_pagina': 'VERSO',
        'folha': 1,
        'verso_em_branco': True
    }

    # Act
    response = client.post(
        f'/api/v1/livros/{livro_duplex.id}/paginas',
        json=payload
    )

    # Assert
    assert response.status_code == 201
    data = response.json()
    assert data['pagina']['numero'] == 2
    assert data['pagina']['status'] == 'EM_BRANCO'
    assert data['pagina']['imagem'] is None
    assert data['folha_estado'] == 'COMPLETA'

    # Verificar no banco
    pagina = Pagina.objects.get(livro=livro_duplex, numero=2)
    assert pagina.verso_em_branco is True
    assert pagina.imagem == ''
```

---

### TC02.05 - Sequencia Multiplas Folhas Duplex

```python
def test_sequencia_multiplas_folhas_duplex(client, livro_duplex):
    """
    Cenario: CN10-BE
    Dado livro DUPLEX vazio
    Quando inserir 3 folhas completas (6 paginas)
    Entao deve calcular numeracao corretamente
    """
    # Arrange
    paginas = [
        {'tipo': 'FRENTE', 'folha': 1},  # pag 1
        {'tipo': 'VERSO', 'folha': 1},   # pag 2
        {'tipo': 'FRENTE', 'folha': 2},  # pag 3
        {'tipo': 'VERSO', 'folha': 2},   # pag 4
        {'tipo': 'FRENTE', 'folha': 3},  # pag 5
        {'tipo': 'VERSO', 'folha': 3},   # pag 6
    ]

    # Act
    for i, pag in enumerate(paginas, start=1):
        response = client.post(
            f'/api/v1/livros/{livro_duplex.id}/paginas',
            json={
                'imagem': f'image_{i}',
                'tipo_pagina': pag['tipo'],
                'folha': pag.get('folha')
            }
        )
        assert response.status_code == 201
        assert response.json()['pagina']['numero'] == i

    # Assert
    response = client.get(f'/api/v1/livros/{livro_duplex.id}')
    data = response.json()
    assert data['total_folhas'] == 3
    assert data['total_paginas'] == 6

    # Validar estrutura
    folhas = data['folhas']
    assert folhas[0]['folha'] == 1
    assert folhas[0]['paginas'] == [1, 2]
    assert folhas[0]['estado'] == 'COMPLETA'
```

---

## TC03 - Deteccao de Lacunas

### TC03.01 - Detectar Pagina Faltante Simplex

```python
def test_detectar_pagina_faltante_simplex(client, livro_simplex_com_paginas):
    """
    Cenario: CN11-BE
    Dado livro com paginas 1, 2, 4, 5 (falta 3)
    Quando validar integridade
    Entao deve detectar lacuna na pagina 3
    """
    # Act
    response = client.get(
        f'/api/v1/livros/{livro_simplex_com_paginas.id}/validar-integridade'
    )

    # Assert
    assert response.status_code == 200
    data = response.json()
    assert data['status'] == 'INCONSISTENTE'
    assert len(data['lacunas']) == 1
    assert data['lacunas'][0]['tipo'] == 'PAGINA_FALTANTE'
    assert data['lacunas'][0]['numero'] == 3
    assert data['lacunas'][0]['severidade'] == 'ALTA'
```

---

### TC03.02 - Detectar Verso Faltante Duplex

```python
def test_detectar_verso_faltante_duplex(client, livro_duplex):
    """
    Cenario: CN12-BE
    Dado livro com frente da folha 1 sem verso
    Quando validar integridade
    Entao deve detectar verso faltante
    """
    # Arrange - apenas frente
    PaginaFactory.create(
        livro=livro_duplex,
        numero=1,
        folha=1,
        tipo='FRENTE'
    )

    # Act
    response = client.get(
        f'/api/v1/livros/{livro_duplex.id}/validar-integridade'
    )

    # Assert
    data = response.json()
    assert data['status'] == 'INCONSISTENTE'
    lacuna = data['lacunas'][0]
    assert lacuna['tipo'] == 'VERSO_FALTANTE'
    assert lacuna['folha'] == 1
    assert lacuna['pagina_esperada'] == 2
    assert lacuna['severidade'] == 'MEDIA'
```

---

### TC03.03 - Detectar Duplicidade

```python
def test_detectar_duplicidade(client, livro_simplex):
    """
    Cenario: CN13-BE
    Dado livro com duas paginas numero 10
    Quando validar integridade
    Entao deve detectar duplicidade
    """
    # Arrange - criar duplicatas
    PaginaFactory.create(
        livro=livro_simplex,
        numero=10,
        folha=10,
        created_at='2025-11-01'
    )
    PaginaFactory.create(
        livro=livro_simplex,
        numero=10,
        folha=10,
        created_at='2025-11-15'
    )

    # Act
    response = client.get(
        f'/api/v1/livros/{livro_simplex.id}/validar-integridade'
    )

    # Assert
    data = response.json()
    lacuna = data['lacunas'][0]
    assert lacuna['tipo'] == 'DUPLICIDADE'
    assert lacuna['numero'] == 10
    assert lacuna['severidade'] == 'CRITICA'
    assert len(lacuna['registros']) == 2
```

---

### TC03.04 - Gerar Relatorio de Integridade

```python
def test_gerar_relatorio_integridade(client, livro_simplex):
    """
    Cenario: CN14-BE
    Dado livro com multiplas inconsistencias
    Quando gerar relatorio
    Entao deve listar todas
    """
    # Arrange - criar cenario complexo
    PaginaFactory.create_batch(10, livro=livro_simplex, numero=factory.Sequence(lambda n: n + 1))
    # Criar lacunas: falta 5, 8
    Pagina.objects.filter(livro=livro_simplex, numero__in=[5, 8]).delete()
    # Criar duplicata: 3
    PaginaFactory.create(livro=livro_simplex, numero=3)

    # Act
    response = client.get(
        f'/api/v1/livros/{livro_simplex.id}/relatorio-integridade'
    )

    # Assert
    data = response.json()
    assert data['status_geral'] == 'INCONSISTENTE'
    assert data['resumo']['paginas_faltantes'] == 2
    assert data['resumo']['duplicidades'] == 1
    assert len(data['detalhes']) == 3
    assert 'recomendacoes' in data
```

---

### TC03.05 - Livro Integro

```python
def test_livro_sem_lacunas(client, livro_duplex_com_folhas):
    """
    Cenario: CN15-BE
    Dado livro com sequencia completa
    Quando validar integridade
    Entao deve retornar status INTEGRO
    """
    # Act
    response = client.get(
        f'/api/v1/livros/{livro_duplex_com_folhas.id}/validar-integridade'
    )

    # Assert
    data = response.json()
    assert data['status'] == 'INTEGRO'
    assert data['lacunas'] == []
    assert data['total_paginas'] == 4
    assert data['total_folhas'] == 2
```

---

## TC04 - Correcao de Sequencia

### TC04.01 - Inserir Pagina Faltante

```python
def test_inserir_pagina_faltante_correcao(client, livro_simplex_com_paginas):
    """
    Cenario: CN16-BE
    Dado livro com pagina 3 faltante
    Quando corrigir inserindo pagina
    Entao deve preencher lacuna
    """
    # Arrange
    payload = {
        'numero_pagina': 3,
        'imagem': 'recovered_image_3',
        'tipo_correcao': 'INSERIR_PAGINA'
    }

    # Act
    response = client.post(
        f'/api/v1/livros/{livro_simplex_com_paginas.id}/corrigir-paginacao',
        json=payload
    )

    # Assert
    assert response.status_code == 200
    data = response.json()
    assert data['success'] is True
    assert data['correcao']['tipo'] == 'INSERIR_PAGINA'
    assert data['correcao']['numero'] == 3
    assert 'auditoria_id' in data

    # Verificar sequencia completa
    assert Pagina.objects.filter(livro=livro_simplex_com_paginas, numero=3).exists()
```

---

### TC04.02 - Marcar Pagina como Branco

```python
def test_marcar_pagina_branco_correcao(client, livro_duplex):
    """
    Cenario: CN17-BE
    Dado folha com frente sem verso
    Quando marcar verso como branco
    Entao deve completar folha
    """
    # Arrange
    PaginaFactory.create(livro=livro_duplex, numero=1, folha=1, tipo='FRENTE')

    payload = {
        'folha': 1,
        'tipo_pagina': 'VERSO',
        'tipo_correcao': 'MARCAR_BRANCO',
        'justificativa': 'Verso original em branco'
    }

    # Act
    response = client.post(
        f'/api/v1/livros/{livro_duplex.id}/corrigir-paginacao',
        json=payload
    )

    # Assert
    data = response.json()
    assert data['correcao']['tipo'] == 'MARCAR_BRANCO'
    assert data['correcao']['pagina'] == 2
    assert data['correcao']['justificativa'] == 'Verso original em branco'

    # Verificar no banco
    pagina = Pagina.objects.get(livro=livro_duplex, numero=2)
    assert pagina.verso_em_branco is True
```

---

### TC04.03 - Renumerar Paginas

```python
def test_renumerar_paginas(client, livro_simplex):
    """
    Cenario: CN18-BE
    Dado livro com paginas 1-20
    Quando renumerar a partir de 11 com ajuste -1
    Entao deve atualizar 11->10, 12->11, etc
    """
    # Arrange - criar 20 paginas
    for i in range(1, 21):
        PaginaFactory.create(livro=livro_simplex, numero=i, folha=i)

    payload = {
        'tipo_correcao': 'RENUMERAR',
        'a_partir_de': 11,
        'ajuste': -1
    }

    # Act
    response = client.post(
        f'/api/v1/livros/{livro_simplex.id}/corrigir-paginacao',
        json=payload
    )

    # Assert
    data = response.json()
    assert data['success'] is True
    assert data['correcao']['paginas_afetadas'] == 10
    assert '11-20 -> 10-19' in data['correcao']['range']

    # Verificar renumeracao
    assert Pagina.objects.filter(livro=livro_simplex).count() == 20
    assert not Pagina.objects.filter(livro=livro_simplex, numero=20).exists()
```

---

### TC04.04 - Rejeitar Correcao Invalida

```python
def test_rejeitar_correcao_invalida(client, livro_duplex_com_folhas):
    """
    Cenario: CN19-BE
    Dado livro DUPLEX
    Quando tentar renumerar criando conflito
    Entao deve retornar erro 400
    """
    # Arrange
    payload = {
        'tipo_correcao': 'RENUMERAR',
        'pagina': 3,
        'novo_numero': 4  # 4 ja existe
    }

    # Act
    response = client.post(
        f'/api/v1/livros/{livro_duplex_com_folhas.id}/corrigir-paginacao',
        json=payload
    )

    # Assert
    assert response.status_code == 400
    data = response.json()
    assert data['error']['code'] == 'INVALID_CORRECTION'
    assert 'nova inconsistencia' in data['error']['message'].lower()
```

---

### TC04.05 - Auditoria de Correcao

```python
def test_auditoria_correcao(client, livro_simplex_com_paginas, admin_user):
    """
    Cenario: CN20-BE
    Dado correcao realizada
    Quando consultar auditoria
    Entao deve retornar registro completo
    """
    # Arrange - realizar correcao
    client.force_authenticate(user=admin_user)
    client.post(
        f'/api/v1/livros/{livro_simplex_com_paginas.id}/corrigir-paginacao',
        json={
            'numero_pagina': 3,
            'imagem': 'image_3',
            'tipo_correcao': 'INSERIR_PAGINA',
            'justificativa': 'Digitalizacao atrasada'
        }
    )

    # Act
    response = client.get(
        f'/api/v1/livros/{livro_simplex_com_paginas.id}/auditoria'
    )

    # Assert
    data = response.json()
    auditoria = data['auditorias'][0]
    assert auditoria['tipo_correcao'] == 'INSERIR_PAGINA'
    assert auditoria['pagina_afetada'] == 3
    assert auditoria['usuario'] == admin_user.email
    assert 'estado_anterior' in auditoria
    assert 'estado_posterior' in auditoria
```

---

## TC05 - Testes de Calculos

### TC05.01 - Formula Paginacao Duplex

```python
def test_calculo_paginacao_duplex():
    """
    Cenario: CN21-BE
    Validar formulas matematicas de paginacao duplex
    """
    from services.paginacao import calcular_pagina_frente, calcular_pagina_verso, calcular_folha_da_pagina

    # Teste folha 1
    assert calcular_pagina_frente(folha=1) == 1
    assert calcular_pagina_verso(folha=1) == 2

    # Teste folha 5
    assert calcular_pagina_frente(folha=5) == 9
    assert calcular_pagina_verso(folha=5) == 10

    # Teste reverso
    assert calcular_folha_da_pagina(pagina=1) == 1
    assert calcular_folha_da_pagina(pagina=2) == 1
    assert calcular_folha_da_pagina(pagina=9) == 5
    assert calcular_folha_da_pagina(pagina=10) == 5
```

---

### TC05.02 - Estados de Folha

```python
def test_estado_folha():
    """
    Cenario: CN22-BE
    Validar logica de estados de folha
    """
    from models import Folha

    # Folha vazia
    folha = Folha(numero=1)
    assert folha.estado == 'VAZIA'

    # Adicionar frente
    folha.adicionar_frente(pagina=1, imagem='img1')
    assert folha.estado == 'PARCIAL'
    assert folha.tem_frente is True
    assert folha.tem_verso is False

    # Adicionar verso
    folha.adicionar_verso(pagina=2, imagem='img2')
    assert folha.estado == 'COMPLETA'
    assert folha.tem_verso is True

    # Verso em branco
    folha2 = Folha(numero=2)
    folha2.adicionar_frente(pagina=3, imagem='img3')
    folha2.marcar_verso_branco()
    assert folha2.estado == 'COMPLETA'
    assert folha2.verso_em_branco is True
```

---

### TC05.03 - Proxima Pagina Disponivel

```python
def test_proxima_pagina_disponivel(livro_simplex):
    """
    Cenario: CN23-BE
    Validar calculo de proxima pagina disponivel
    """
    # Arrange
    PaginaFactory.create(livro=livro_simplex, numero=1)
    PaginaFactory.create(livro=livro_simplex, numero=2)
    PaginaFactory.create(livro=livro_simplex, numero=3)
    PaginaFactory.create(livro=livro_simplex, numero=5)
    PaginaFactory.create(livro=livro_simplex, numero=6)

    # Act
    proxima = livro_simplex.proxima_pagina_disponivel()

    # Assert
    assert proxima == 4  # primeira lacuna

    # Preencher lacuna
    PaginaFactory.create(livro=livro_simplex, numero=4)
    proxima = livro_simplex.proxima_pagina_disponivel()
    assert proxima == 7  # proxima sequencial
```

---

## Configuracao de Execucao

### Comando Pytest

```bash
# Executar todos os testes
pytest tests/test_rf072_backend.py -v

# Com cobertura
pytest tests/test_rf072_backend.py --cov=services.paginacao --cov-report=html

# Apenas testes de Simplex
pytest tests/test_rf072_backend.py -k "simplex" -v

# Apenas testes de Duplex
pytest tests/test_rf072_backend.py -k "duplex" -v
```

---

## Metricas de Qualidade

### Cobertura Esperada por Modulo

| Modulo | Cobertura Minima |
|--------|------------------|
| models.Pagina | 90% |
| models.Folha | 90% |
| services.paginacao | 95% |
| validators.paginacao | 95% |
| api.views.paginas | 85% |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
