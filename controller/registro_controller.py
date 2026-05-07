class RegistroController:

    def __init__(self, service):
        self.service = service

    def request_registrar(self, sessao_id, quantidade):
        try:
            self.service.registrar_publico(sessao_id, quantidade)
            return {"mensagem": "Público registrado com sucesso!"}
        except ValueError as e:
            return {"erro": str(e)}

    def request_total_por_sessao(self, sessao_id):
        try:
            total = self.service.total_por_sessao(sessao_id)
            return {"sessao_id": int(sessao_id), "total": total}
        except Exception as e:
            return {"erro": str(e)}

    def request_total_por_cinema(self, cinema_id):
        try:
            total = self.service.total_por_cinema(cinema_id)
            return {"cinema_id": int(cinema_id), "total": total}
        except Exception as e:
            return {"erro": str(e)}

    def request_total_por_filme(self, filme_id):
        try:
            total = self.service.total_por_filme(filme_id)
            return {"filme_id": int(filme_id), "total": total}
        except Exception as e:
            return {"erro": str(e)}
