class Musica:
    def __init__(self, titulo, artista, genero):
        self.titulo = titulo
        self.artista = artista
        self.genero = genero

    def descricao(self):
        return f'título: {self.titulo}, artista: {self.artista}, genero: {self.genero}'

    def tocar(self):
        return f'Tocando a música "{self.titulo}"...'


class Mpb(Musica):
    def __init__(self, titulo, artista, genero, album):
        super().__init__(titulo, artista, genero)
        self.album = album

    def descricao(self):
        return super().descricao() + f', Álbum: {self.album}'


class Rock(Musica):
    def __init__(self, titulo, artista, genero, países):
        super().__init__(titulo, artista, genero)
        self.países = países
    def descricao(self):
        return super().descricao() + f', Nacionaliade: {self.países}'


musica1 = Mpb('Metamorfose Ambulante', 'Raul Seixas', 1973, 'Krig-ha, Bandolo!')

musica2 = Rock('Bohemian Rhapsody', 'Queen', 1975, 'Britânica')


print(musica1.descricao())
print(musica1.tocar())

print(musica2.descricao())
print(musica2.tocar())


musica_leticia = Rock('Fuel', 'Metallica', 1997, 'Load (Remastered Deluxe Box Set)')


print(musica_leticia.descricao())