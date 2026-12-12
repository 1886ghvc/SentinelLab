PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS analise (
    id_analise INTEGER PRIMARY KEY,
    linhas_analisadas INTEGER NOT NULL
        CHECK (linhas_analisadas >= 0),
    total_falhas INTEGER NOT NULL
        CHECK (total_falhas >= 0),
    total_sucessos INTEGER NOT NULL
        CHECK (total_sucessos >= 0),
    limite INTEGER NOT NULL
        CHECK (limite >= 1)
);

CREATE TABLE IF NOT EXISTS resultado_ip (
    id_resultado INTEGER PRIMARY KEY,
    endereco_ip TEXT NOT NULL,
    total_falhas INTEGER NOT NULL
        CHECK (total_falhas >= 1),
    id_analise INTEGER NOT NULL,

    FOREIGN KEY (id_analise)
        REFERENCES analise(id_analise),

    UNIQUE (id_analise, endereco_ip)
);
