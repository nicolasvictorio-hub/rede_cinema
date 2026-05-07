class Filme:
    def __init__(self, titulo, duracao, genero, diretor, elenco, id=None):
        self.id = id
        self.titulo = titulo
        self.duracao = duracao  # em minutos
        self.genero = genero
        self.diretor = diretor
        self.elenco = elenco

    def __str__(self):
        return f"[{self.id}] {self.titulo} ({self.genero}) - Dir: {self.diretor} | {self.duracao} min"
