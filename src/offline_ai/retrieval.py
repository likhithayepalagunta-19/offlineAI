import json
import math
import re
import sqlite3
from contextlib import closing

from offline_ai.ingest import INDEX, passages


def build(db):
    with db:
        db.execute("CREATE VIRTUAL TABLE IF NOT EXISTS passages USING fts5(page UNINDEXED, body, tokenize='porter unicode61')")
        db.execute("DELETE FROM passages")
        db.executemany("INSERT INTO passages VALUES (?, ?)", passages())
        db.execute("DROP TABLE IF EXISTS embeddings")


def lexical(db, question, limit=20):
    tokens = dict.fromkeys(re.findall(r"[^\W_]+", question.casefold()))
    query = " OR ".join(f'"{token}"' for token in tokens)
    if not query:
        return []
    return db.execute(
        "SELECT rowid FROM passages WHERE passages MATCH ? ORDER BY bm25(passages), rowid LIMIT ?",
        (query, limit),
    ).fetchall()


def normalized(vector):
    norm = math.sqrt(sum(value * value for value in vector))
    if not norm:
        raise ValueError("Embedding has zero norm.")
    return [value / norm for value in vector]


def build_embeddings(db, embed):
    rows = db.execute("SELECT rowid, body FROM passages ORDER BY rowid").fetchall()
    with db:
        db.execute("BEGIN IMMEDIATE")
        db.execute("DROP TABLE IF EXISTS embeddings")
        db.execute("CREATE TABLE embeddings (id INTEGER PRIMARY KEY, vector TEXT NOT NULL)")
        for start in range(0, len(rows), 24):
            batch = rows[start:start + 24]
            vectors = embed([body for _, body in batch])
            db.executemany(
                "INSERT INTO embeddings VALUES (?, ?)",
                [(row[0], json.dumps(normalized(vector))) for row, vector in zip(batch, vectors, strict=True)],
            )


def retrieve(question, embed=None, limit=5):
    with closing(sqlite3.connect(f"{INDEX.as_uri()}?mode=ro", uri=True)) as db:
        ids = [row[0] for row in lexical(db, question)]
        if embed is not None:
            vector = normalized(embed(["Represent this sentence for searching relevant passages: " + question])[0])
            scores = {}
            dense = []
            for passage_id, encoded in db.execute("SELECT id, vector FROM embeddings"):
                score = sum(a * b for a, b in zip(vector, json.loads(encoded), strict=True))
                dense.append((passage_id, score))
            for ranking in (ids, [i for i, _ in sorted(dense, key=lambda row: (-row[1], row[0]))[:20]]):
                for rank, passage_id in enumerate(ranking, 1):
                    scores[passage_id] = scores.get(passage_id, 0) + 1 / (60 + rank)
            ids = sorted(scores, key=lambda i: (-scores[i], i))
        return [
            (passage_id, *db.execute("SELECT page, body FROM passages WHERE rowid = ?", (passage_id,)).fetchone())
            for passage_id in ids[:limit]
        ]
