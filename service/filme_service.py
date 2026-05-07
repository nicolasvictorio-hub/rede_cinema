from model.filme import Filme


class FilmeService:

    def __init__(self, repository):
        self.repository = repository

    def cadastrar_filme(self, titulo, duracao, genero, diretor, elenco):
        if not titulo or not genero or not diretor:
            raise ValueError("Título, gênero e diretor são obrigatórios!")
        if int(duracao) <= 0:
            raise ValueError("A duração do filme deve ser maior que zero!")
        filme = Filme(titulo, int(duracao), genero, diretor, elenco)
        self.repository.salvar(filme)

    def listar_filmes(self):
        return self.repository.listar()

    def buscar_filme(self, filme_id):
        filme = self.repository.buscar_por_id(filme_id)
        if not filme:
            raise ValueError("Filme não encontrado!")
        return filme
