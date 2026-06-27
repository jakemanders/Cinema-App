from .movie import Movie

class MovieService:
    def __init__(self):
        self.movies: dict[int, Movie] = {}

    def add_movie(self, movie: Movie) -> None:
        self.movies[movie.movie_id] = movie

    def get_movie(self, movie_id: int) -> Movie | None:
        return self.movies.get(movie_id)

    def list_movies(self) -> list[Movie]:
        return list(self.movies.values())

    def to_dicts(self) -> list[dict[str, object]]:
        return [movie.to_dict() for movie in self.movies.values()]

    def load_movies(self, movies: list[dict[str, object]]) -> None:
        self.movies = {}
        for movie_data in movies:
            movie = Movie(
                movie_id=int(movie_data["id"]),
                title=str(movie_data["title"]),
                description=str(movie_data["description"]),
                age_rating=str(movie_data["age_rating"]),
                duration_minutes=int(movie_data["duration_minutes"]),
                release_date=str(movie_data["release_date"]),
                genre=str(movie_data["genre"]),
            )
            self.movies[movie.movie_id] = movie
