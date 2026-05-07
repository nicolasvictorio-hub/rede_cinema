from model.cinema import Cinema


class CinemaService:

    def __init__(self, repository):
        self.repository = repository

    def cadastrar_cinema(self, nome, cidade, estado, endereco, capacidade):
        if not nome or not cidade or not estado or not endereco:
            raise ValueError("Todos os campos são obrigatórios!")
        if int(capacidade) <= 0:
            raise ValueError("A capacidade deve ser maior que zero!")
        cinema = Cinema(nome, cidade, estado, endereco, int(capacidade))
        self.repository.salvar(cinema)

    def listar_cinemas(self):
        return self.repository.listar()

    def buscar_cinema(self, cinema_id):
        cinema = self.repository.buscar_por_id(cinema_id)
        if not cinema:
            raise ValueError("Cinema não encontrado!")
        return cinema
