from db.database import get_connection
from model.sessao import Sessao


class SessaoRepository:

    def salvar(self, sessao):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO sessoes (cinema_id, filme_id, data, horario) VALUES (?, ?, ?, ?)",
            (sessao.cinema_id, sessao.filme_id, sessao.data, sessao.horario)
        )
        conn.commit()
        conn.close()

    def listar(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, cinema_id, filme_id, data, horario FROM sessoes")
        registros = cursor.fetchall()
        conn.close()

        sessoes = []
        for r in registros:
            sessoes.append(Sessao(r[1], r[2], r[3], r[4], id=r[0]))
        return sessoes

    def listar_por_cinema(self, cinema_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, cinema_id, filme_id, data, horario FROM sessoes WHERE cinema_id = ?", (cinema_id,))
        registros = cursor.fetchall()
        conn.close()

        sessoes = []
        for r in registros:
            sessoes.append(Sessao(r[1], r[2], r[3], r[4], id=r[0]))
        return sessoes

    def buscar_por_id(self, sessao_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, cinema_id, filme_id, data, horario FROM sessoes WHERE id = ?", (sessao_id,))
        r = cursor.fetchone()
        conn.close()
        if r:
            return Sessao(r[1], r[2], r[3], r[4], id=r[0])
        return None
