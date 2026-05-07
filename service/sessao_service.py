from model.sessao import Sessao


class SessaoService:

    def __init__(self, repository, cinema_repo, filme_repo):
        self.repository = repository
        self.cinema_repo = cinema_repo
        self.filme_repo = filme_repo

    def criar_sessao(self, cinema_id, filme_id, data, horario):
        cinema = self.cinema_repo.buscar_por_id(int(cinema_id))
        if not cinema:
            raise ValueError("Cinema não encontrado!")
        filme = self.filme_repo.buscar_por_id(int(filme_id))
        if not filme:
            raise ValueError("Filme não encontrado!")
        if not data or not horario:
            raise ValueError("Data e horário são obrigatórios!")
        sessao = Sessao(int(cinema_id), int(filme_id), data, horario)
        self.repository.salvar(sessao)

    def listar_sessoes(self):
        return self.repository.listar()

    def listar_sessoes_por_cinema(self, cinema_id):
        return self.repository.listar_por_cinema(int(cinema_id))

    def buscar_sessao(self, sessao_id):
        sessao = self.repository.buscar_por_id(int(sessao_id))
        if not sessao:
            raise ValueError("Sessão não encontrada!")
        return sessao
