from db.database import get_connection
from model.filme import Filme


class FilmeRepository:

    def salvar(self, filme):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO filmes (titulo, duracao, genero, diretor, elenco) VALUES (?, ?, ?, ?, ?)",
            (filme.titulo, filme.duracao, filme.genero, filme.diretor, filme.elenco)
        )
        conn.commit()
        conn.close()

    def listar(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, titulo, duracao, genero, diretor, elenco FROM filmes")
        registros = cursor.fetchall()
        conn.close()

        filmes = []
        for r in registros:
            filmes.append(Filme(r[1], r[2], r[3], r[4], r[5], id=r[0]))
        return filmes

    def buscar_por_id(self, filme_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, titulo, duracao, genero, diretor, elenco FROM filmes WHERE id = ?", (filme_id,))
        r = cursor.fetchone()
        conn.close()
        if r:
            return Filme(r[1], r[2], r[3], r[4], r[5], id=r[0])
        return None
