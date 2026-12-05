# Calculadora de Probabilidade de Eventos Independentes

Calculadora de terminal em Python que estima quantas tentativas são necessárias para alcançar uma probabilidade acumulada desejada, considerando eventos independentes.

## Como funciona

O programa recebe a probabilidade de sucesso em uma tentativa e a probabilidade acumulada desejada. Em seguida, calcula o número inteiro de tentativas necessário.

Para eventos independentes, a probabilidade de pelo menos um sucesso em (n) tentativas é:

```text
P = 1 - (1 - p)^n
```

O cálculo utiliza logaritmos para isolar o número de tentativas e arredonda o resultado para cima.

## Conceitos praticados

- Entrada e validação de dados
- Condições e laços
- Tratamento de erros com `try/except`
- Logaritmos com `math.log()`
- Arredondamento com `math.ceil()`
- Módulo `os`

## Como executar

Com Python 3 instalado:

```bash
python CalculadoraProbabilidadeEventosIndependentes.py
```

O projeto utiliza apenas a biblioteca padrão do Python.

## Arquivos

```text
CalculadoraProbabilidadeEventosIndependentes/
├── CalculadoraProbabilidadeEventosIndependentes.py
└── README.md
```

## Licença

Este projeto utiliza a licença MIT do repositório principal.
