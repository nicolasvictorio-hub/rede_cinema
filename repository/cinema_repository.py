from db.database import get_connection
from model.cinema import Cinema


class CinemaRepository:

    def salvar(self, cinema):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO cinemas (nome, cidade, estado, endereco, capacidade) VALUES (?, ?, ?, ?, ?)",
            (cinema.nome, cinema.cidade, cinema.estado, cinema.endereco, cinema.capacidade)
        )
        conn.commit()
        conn.close()

    def listar(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, nome, cidade, estado, endereco, capacidade FROM cinemas")
        registros = cursor.fetchall()
        conn.close()

        cinemas = []
        for r in registros:
            cinemas.append(Cinema(r[1], r[2], r[3], r[4], r[5], id=r[0]))
        return cinemas

    def buscar_por_id(self, cinema_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, nome, cidade, estado, endereco, capacidade FROM cinemas WHERE id = ?", (cinema_id,))
        r = cursor.fetchone()
        conn.close()
        if r:
            return Cinema(r[1], r[2], r[3], r[4], r[5], id=r[0])
        return None
