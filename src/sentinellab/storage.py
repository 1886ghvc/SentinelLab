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


def salvar_analise(db_path,resultado):
    conexao = conectar(db_path)
    return conexao

