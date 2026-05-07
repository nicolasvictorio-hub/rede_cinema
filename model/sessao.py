class Sessao:
    def __init__(self, cinema_id, filme_id, data, horario, id=None):
        self.id = id
        self.cinema_id = cinema_id
        self.filme_id = filme_id
        self.data = data
        self.horario = horario

    def __str__(self):
        return f"[{self.id}] Cinema ID: {self.cinema_id} | Filme ID: {self.filme_id} | {self.data} às {self.horario}"
