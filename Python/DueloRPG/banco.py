
import sqlite3
import os

from classes import Arma, Classe
from config import armas, classes


conexao = sqlite3.connect(
    os.path.join(os.path.dirname(__file__), "banco.db")
)

cursor = conexao.cursor()
cursor.execute("PRAGMA foreign_keys = ON")


# cria tabelas 

cursor.execute("""
CREATE TABLE IF NOT EXISTS Armas (
    id_arma INTEGER PRIMARY KEY AUTOINCREMENT,
    nome_arma VARCHAR(100) UNIQUE,
    dano_arma INTEGER,
    durabilidade_arma REAL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Classes (
    id_classe INTEGER PRIMARY KEY AUTOINCREMENT,
    nome_classe VARCHAR(100) UNIQUE,
    vida INTEGER,
    velocidade INTEGER,
    dano INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Jogador (
    id_jogador INTEGER PRIMARY KEY AUTOINCREMENT,
    nome_personagem VARCHAR(100),
    vida_jogador INTEGER,
    arma_escolhida INTEGER,
    id_classe INTEGER,
    FOREIGN KEY (arma_escolhida) REFERENCES Armas(id_arma),
    FOREIGN KEY (id_classe) REFERENCES Classes(id_classe)
)
""")


# atualizar jogador

cursor.execute("PRAGMA table_info(Jogador)")
colunas = [coluna[1] for coluna in cursor.fetchall()]

if "id_classe" not in colunas:
    cursor.execute("""
        ALTER TABLE Jogador
        ADD COLUMN id_classe INTEGER REFERENCES Classes(id_classe)
    """)


# Cadastrar armas

for nome, atributos in armas.items():

    cursor.execute("""
        INSERT INTO Armas
        (nome_arma, dano_arma, durabilidade_arma)
        VALUES (?, ?, ?)

        ON CONFLICT(nome_arma) DO UPDATE SET
            dano_arma = excluded.dano_arma,
            durabilidade_arma = excluded.durabilidade_arma
    """, (
        nome,
        atributos["dano"],
        atributos["durabilidade"]
    ))


# Cadastrar classes

for nome, atributos in classes.items():

    cursor.execute("""
        INSERT INTO Classes
        (nome_classe, vida, velocidade, dano)
        VALUES (?, ?, ?, ?)

        ON CONFLICT(nome_classe) DO UPDATE SET
            vida = excluded.vida,
            velocidade = excluded.velocidade,
            dano = excluded.dano
    """, (
        nome,
        atributos["vida"],
        atributos["velocidade"],
        atributos["dano"]
    ))

conexao.commit()


# Consultas

def buscar_arma(nome):

    cursor.execute("""
        SELECT id_arma, nome_arma, dano_arma, durabilidade_arma
        FROM Armas
        WHERE nome_arma = ?
    """, (nome,))

    resultado = cursor.fetchone()

    if resultado:
        return Arma(*resultado)

    return None


def buscar_classe(nome):

    cursor.execute("""
        SELECT id_classe, nome_classe, vida, velocidade, dano
        FROM Classes
        WHERE nome_classe = ?
    """, (nome,))

    resultado = cursor.fetchone()

    if resultado:
        return Classe(*resultado)

    return None


# Cadastrar jogador

def cadastrar_jogador(player):

    cursor.execute("""
        INSERT INTO Jogador (
            nome_personagem,
            vida_jogador,
            arma_escolhida,
            id_classe
        )
        VALUES (?, ?, ?, ?)
    """, (
        player.nome,
        player.vida,
        player.arma.id,
        player.classe.id
    ))

    conexao.commit()

def fechar_conexao():
    conexao.close()
