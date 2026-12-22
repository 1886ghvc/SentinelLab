import sqlite3
from pathlib import Path


def conectar(db_path):
    caminho = Path(db_path).resolve()

    conexao = sqlite3.connect(
        caminho.as_uri() + "?mode=rw",
        uri=True
    )

    conexao.execute("PRAGMA foreign_keys = ON")

    return conexao


def salvar_analise(db_path, resultado):
    conexao = conectar(db_path)

    try:
        with conexao:
            cursor = conexao.execute(
                """
                INSERT INTO analise (
                    linhas_analisadas,
                    total_falhas,
                    total_sucessos,
                    limite
                )
                VALUES (?, ?, ?, ?)
                """,
                (
                    resultado["linhas_analisadas"],
                    resultado["falhas"],
                    resultado["sucessos"],
                    resultado["limite"]
                )
            )

            id_analise = cursor.lastrowid

            for ip, falhas in resultado["falhas_por_ip"].items():
                conexao.execute(
                    """
                    INSERT INTO resultado_ip (
                        endereco_ip,
                        total_falhas,
                        id_analise
                    )
                    VALUES (?, ?, ?)
                    """,
                    (ip, falhas, id_analise)
                )

        return id_analise

    finally:
        conexao.close()

