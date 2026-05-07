from db.database import get_connection
from model.registro_publico import RegistroPublico


class RegistroRepository:

    def salvar(self, registro):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO registros_publico (sessao_id, quantidade) VALUES (?, ?)",
            (registro.sessao_id, registro.quantidade)
        )
        conn.commit()
        conn.close()

    def listar(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, sessao_id, quantidade FROM registros_publico")
        registros = cursor.fetchall()
        conn.close()

        lista = []
        for r in registros:
            lista.append(RegistroPublico(r[1], r[2], id=r[0]))
        return lista

    def total_por_sessao(self, sessao_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT SUM(quantidade) FROM registros_publico WHERE sessao_id = ?",
            (sessao_id,)
        )
        resultado = cursor.fetchone()[0]
        conn.close()
        return resultado if resultado else 0

    def total_por_cinema(self, cinema_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT SUM(rp.quantidade)
            FROM registros_publico rp
            JOIN sessoes s ON rp.sessao_id = s.id
            WHERE s.cinema_id = ?
        """, (cinema_id,))
        resultado = cursor.fetchone()[0]
        conn.close()
        return resultado if resultado else 0

    def total_por_filme(self, filme_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT SUM(rp.quantidade)
            FROM registros_publico rp
            JOIN sessoes s ON rp.sessao_id = s.id
            WHERE s.filme_id = ?
        """, (filme_id,))
        resultado = cursor.fetchone()[0]
        conn.close()
        return resultado if resultado else 0
