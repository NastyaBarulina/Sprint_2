class Movies:
    def __init__(self):
        self.movies = []

    def add_movie(self, movie):
        self.movies.append(movie)

class Comedy(Movies): 
    def add_movie(self, movie):
        super().add_movie(movie)
        return f'Комедии: {self.movies}'


class Drama(Movies):
    def add_movie(self, movie):
        super().add_movie(movie)
        return f'Драмы: {self.movies}'
    
comedy = Comedy()
about_comedy = comedy.add_movie('Большой куш')   
print(about_comedy)

drama = Drama()
about_drama = drama.add_movie('Оружейный барон')   
print(about_drama)