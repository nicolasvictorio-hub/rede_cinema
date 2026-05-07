class CinemaController:

    def __init__(self, service):
        self.service = service

    def request_cadastrar(self, nome, cidade, estado, endereco, capacidade):
        try:
            self.service.cadastrar_cinema(nome, cidade, estado, endereco, capacidade)
            return {"mensagem": "Cinema cadastrado com sucesso!"}
        except ValueError as e:
            return {"erro": str(e)}

    def request_listar(self):
        try:
            cinemas = self.service.listar_cinemas()
            return [
                {"id": c.id, "nome": c.nome, "cidade": c.cidade,
                 "estado": c.estado, "endereco": c.endereco, "capacidade": c.capacidade}
                for c in cinemas
            ]
        except Exception as e:
            return {"erro": str(e)}
