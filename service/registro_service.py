from model.registro_publico import RegistroPublico


class RegistroService:

    def __init__(self, repository, sessao_repo, cinema_repo):
        self.repository = repository
        self.sessao_repo = sessao_repo
        self.cinema_repo = cinema_repo

    def registrar_publico(self, sessao_id, quantidade):
        sessao = self.sessao_repo.buscar_por_id(int(sessao_id))
        if not sessao:
            raise ValueError("Sessão não encontrada!")
        cinema = self.cinema_repo.buscar_por_id(sessao.cinema_id)
        if int(quantidade) > cinema.capacidade:
            raise ValueError(f"Público excede a capacidade do cinema ({cinema.capacidade} lugares)!")
        if int(quantidade) < 0:
            raise ValueError("A quantidade de público não pode ser negativa!")
        registro = RegistroPublico(int(sessao_id), int(quantidade))
        self.repository.salvar(registro)

    def total_por_sessao(self, sessao_id):
        return self.repository.total_por_sessao(int(sessao_id))

    def total_por_cinema(self, cinema_id):
        return self.repository.total_por_cinema(int(cinema_id))

    def total_por_filme(self, filme_id):
        return self.repository.total_por_filme(int(filme_id))
