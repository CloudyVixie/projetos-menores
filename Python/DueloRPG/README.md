# DueloRPG

Jogo de combate por turnos desenvolvido em Python. O jogador escolhe um personagem, seleciona uma classe e uma arma e enfrenta oponentes gerados aleatoriamente.

O projeto foi desenvolvido para praticar Programação Orientada a Objetos, integração com banco de dados e organização de regras de jogo.

## Como funciona

Antes do combate, o jogador informa um nome e escolhe uma classe e uma arma. O oponente recebe uma classe e uma arma aleatórias.

Durante a batalha, cada personagem ataca de acordo com o intervalo definido pela própria velocidade. O primeiro ataque acontece no primeiro round; depois, o intervalo é contado em rounds. Quanto menor o valor de velocidade, mais frequentes são os ataques.

O dano de um ataque armado é calculado pela soma do dano base da classe com o dano da arma. A cada ataque, a durabilidade da arma diminui em 0,5. Quando a durabilidade chega a zero, o personagem continua lutando, mas causa somente o dano base.

Os dois ataques do round são calculados antes da aplicação dos danos. Por isso, dois personagens podem derrotar um ao outro no mesmo round, resultando em empate.

Ao terminar uma partida, é possível iniciar outro combate. A vida e a durabilidade da arma do jogador são restauradas, e a sequência de vitórias é acompanhada durante a sessão.

## Classes

Os atributos iniciais estão definidos em `config.py`.

| Classe | Vida | Intervalo de ataque | Dano base |
| --- | ---: | ---: | ---: |
| Cavaleiro | 110 | 5 rounds | 8 |
| Bárbaro | 130 | 10 rounds | 15 |
| Indígena | 110 | 5 rounds | 11 |

O intervalo representa a quantidade de rounds entre ataques. Portanto, um valor menor significa maior frequência de ataque.

## Armas

| Arma | Dano adicional | Durabilidade |
| --- | ---: | ---: |
| Espada | 5 | 10 |
| Lança | 8 | 6 |
| Machado | 12 | 3 |

Os valores são carregados de `config.py` e cadastrados ou atualizados no banco SQLite durante a inicialização.

## Tecnologias

- Python
- Programação Orientada a Objetos
- SQLite
- InquirerPy

## Como executar

É necessário ter Python 3 instalado.

Instale a dependência utilizada nos menus do terminal:

```bash
pip install InquirerPy
```

Entre na pasta `Python/DueloRPG` e execute:

```bash
python main.py
```

No Windows, também é possível utilizar:

```powershell
py main.py
```

## Como o código funciona

- `main.py`: controla a criação dos personagens, seleção de opções, combate e sequência de vitórias.
- `classes.py`: define os objetos `Arma`, `Classe` e `Personagem`.
- `config.py`: reúne os atributos iniciais das classes e armas.
- `banco.py`: cria e consulta as tabelas, mantém os dados das classes e armas e registra o personagem escolhido.
- `banco.db`: banco SQLite utilizado pelo jogo. É criado ou atualizado junto aos arquivos do projeto.

O banco possui tabelas para armas, classes e jogadores. As chaves estrangeiras relacionam o personagem cadastrado à classe e à arma escolhidas.

## Conceitos praticados

- Classes, objetos, atributos e métodos
- Composição entre objetos
- Separação de responsabilidades entre módulos
- Laços, condições e funções
- Geração de escolhas aleatórias
- Persistência de dados com SQLite
- Consultas SQL e chaves estrangeiras

## Licença

Este projeto utiliza a licença MIT do repositório principal.