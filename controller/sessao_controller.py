class SessaoController:

    def __init__(self, service):
        self.service = service

    def request_criar(self, cinema_id, filme_id, data, horario):
        try:
            self.service.criar_sessao(cinema_id, filme_id, data, horario)
            return {"mensagem": "Sessão criada com sucesso!"}
        except ValueError as e:
            return {"erro": str(e)}

    def request_listar(self):
        try:
            sessoes = self.service.listar_sessoes()
            return [
                {"id": s.id, "cinema_id": s.cinema_id, "filme_id": s.filme_id,
                 "data": s.data, "horario": s.horario}
                for s in sessoes
            ]
        except Exception as e:
            return {"erro": str(e)}
