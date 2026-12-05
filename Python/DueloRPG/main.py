from InquirerPy import prompt
import random

from classes import Personagem
from banco import (
    buscar_arma,
    buscar_classe,
    cadastrar_jogador,
    fechar_conexao
)
from config import armas, classes


def selecionar_opcao(mensagem, escolhas):

    resposta = prompt([
        {
            "type": "list",
            "name": "escolha",
            "message": mensagem,
            "choices": escolhas,
            "height": 6
        }
    ])

    return resposta["escolha"]


def criar_jogador():

    while True:
        nome = input("Digite o nome do personagem: ").strip()

        if nome:
            break

        print("O nome não pode ficar vazio.")

    escolhas_classes = [
        {
            "name": (
                f"{nome_classe.capitalize()} | "
                f"Vida: {atributos['vida']} | "
                f"Intervalo de ataque: {atributos['velocidade']} rounds | "
                f"Dano: {atributos['dano']}"
            ),
            "value": nome_classe
        }
        for nome_classe, atributos in classes.items()
    ]

    classe_escolhida = selecionar_opcao(
        "Escolha sua classe:",
        escolhas_classes
    )

    classe = buscar_classe(classe_escolhida)

    escolhas_armas = [
        {
            "name": (
                f"{nome_arma.capitalize()} | "
                f"Dano: {atributos['dano']} | "
                f"Durabilidade: {atributos['durabilidade']}"
            ),
            "value": nome_arma
        }
        for nome_arma, atributos in armas.items()
    ]

    arma_escolhida = selecionar_opcao(
        "Escolha sua arma:",
        escolhas_armas
    )

    arma = buscar_arma(arma_escolhida)

    if classe is None or arma is None:
        raise ValueError("Não foi possível carregar a classe ou a arma escolhida.")

    player = Personagem(nome, classe, arma)
    cadastrar_jogador(player)

    return player


def gerar_oponente():

    nome_classe = random.choice(list(classes.keys()))
    nome_arma = random.choice(list(armas.keys()))

    classe_oponente = buscar_classe(nome_classe)
    arma_oponente = buscar_arma(nome_arma)

    if classe_oponente is None or arma_oponente is None:
        raise ValueError("Não foi possível carregar os dados do oponente.")

    return Personagem(
        "Oponente",
        classe_oponente,
        arma_oponente
    )


def atacar(atacante, round_atual):

    # O primeiro ataque acontece no round 1.
    # Depois, o intervalo depende da velocidade da classe.
    if (round_atual - 1) % atacante.velocidade != 0:
        return 0, None

    if atacante.durabilidade_atual > 0:

        dano_total = atacante.dano + atacante.arma.dano

        atacante.durabilidade_atual = round(
            max(0, atacante.durabilidade_atual - 0.5),
            1
        )

        mensagem = (
            f"{atacante.nome} atacou com {atacante.arma.nome}! "
            f"Dano causado: {dano_total} | "
            f"Durabilidade restante: {atacante.durabilidade_atual}"
        )

    else:

        dano_total = atacante.dano

        mensagem = (
            f"{atacante.nome} atacou desarmado! "
            f"Dano causado: {dano_total}"
        )

    return dano_total, mensagem


def comparar_atributos(player, oponente):

    print("\n========== COMPARAÇÃO FINAL ==========")

    print(f"\n{'ATRIBUTO':<15}{player.nome:<18}{oponente.nome}")
    print("-" * 48)

    print(f"{'Vida':<15}{player.vida:<18}{oponente.vida}")

    print(
        f"{'Velocidade':<15}"
        f"{str(player.velocidade) + ' rounds':<18}"
        f"{str(oponente.velocidade) + ' rounds'}"
    )

    print(f"{'Dano base':<15}{player.dano:<18}{oponente.dano}")
    print(f"{'Arma':<15}{player.arma.nome:<18}{oponente.arma.nome}")

    print(
        f"{'Durabilidade':<15}"
        f"{player.durabilidade_atual:<18}"
        f"{oponente.durabilidade_atual}"
    )

    print("-" * 48)


def combater(player, oponente):

    round_atual = 0

    print("\n========== INÍCIO DO COMBATE ==========")
    print(f"\n{player.nome}: {player.classe.nome} | {player.arma.nome}")
    print(f"{oponente.nome}: {oponente.classe.nome} | {oponente.arma.nome}")

    while player.vida > 0 and oponente.vida > 0:

        round_atual += 1

        print(f"\n========== ROUND {round_atual} ==========")

        # Os dois ataques são calculados antes de aplicar o dano.
        # Assim, ataques no mesmo round podem terminar em empate.
        dano_player, mensagem_player = atacar(player, round_atual)
        dano_oponente, mensagem_oponente = atacar(oponente, round_atual)

        if mensagem_player:
            print(mensagem_player)

        if mensagem_oponente:
            print(mensagem_oponente)

        player.vida = max(0, player.vida - dano_oponente)
        oponente.vida = max(0, oponente.vida - dano_player)

        print("\n--- VIDA ATUAL ---")
        print(f"{player.nome}: {player.vida}")
        print(f"{oponente.nome}: {oponente.vida}")

    print("\n========== FIM DO COMBATE ==========")
    print(f"Rounds disputados: {round_atual}")

    if player.vida > 0:
        vencedor = "jogador"
        print(f"\nVENCEDOR: {player.nome}!")

    elif oponente.vida > 0:
        vencedor = "oponente"
        print(f"\nVENCEDOR: {oponente.nome}!")

    else:
        vencedor = "empate"
        print("\nO COMBATE TERMINOU EM EMPATE!")

    comparar_atributos(player, oponente)

    return vencedor, round_atual


def deseja_continuar():

    return selecionar_opcao(
        "Deseja continuar jogando?",
        [
            {"name": "Sim", "value": True},
            {"name": "Não", "value": False}
        ]
    )


def iniciar_jogo():

    sequencia_vitorias = 0

    player = criar_jogador()

    print("\n========== DUELO RPG ==========")
    print(f"\nBem-vindo(a), {player.nome}!")

    continuar = True

    while continuar:

        player.restaurar()
        oponente = gerar_oponente()

        vencedor, _ = combater(player, oponente)

        if vencedor == "jogador":

            sequencia_vitorias += 1

            print("\nPARABÉNS! VOCÊ VENCEU!")
            print(f"Sequência atual de vitórias: {sequencia_vitorias}")

        elif vencedor == "oponente":

            ultima_sequencia = sequencia_vitorias
            sequencia_vitorias = 0

            print("\nVOCÊ FOI DERROTADO!")
            print(f"Última sequência de vitórias: {ultima_sequencia}")

        else:

            print("\nA PARTIDA TERMINOU EM EMPATE!")
            print(f"Sequência de vitórias mantida: {sequencia_vitorias}")

        continuar = deseja_continuar()

    print("\nObrigado por jogar DueloRPG!")


if __name__ == "__main__":

    try:
        iniciar_jogo()

    finally:
        fechar_conexao()
