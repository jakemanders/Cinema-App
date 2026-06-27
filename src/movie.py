class Movie:

    """
    Represents a movie being shown in participating theatres.
    """
    
    #Constructor for a Movie object.
    def __init__(
        self,
        movie_id: int,
        title: str,
        description: str,
        age_rating: str,
        duration_minutes: int,
        release_date: str,
        genre: str,
    ) -> None:

        # Save all movie info in this object
        self.movie_id = movie_id
        self.title = title
        self.description = description
        self.age_rating = age_rating
        self.duration_minutes = duration_minutes
        self.release_date = release_date
        self.genre = genre

    #Convert all movie data into a dictionary.
    def to_dict(self) -> dict:
    

        return {
            "id": self.movie_id,
            "title": self.title,
            "description": self.description,
            "age_rating": self.age_rating,
            "duration_minutes": self.duration_minutes,
            "release_date": self.release_date,
            "genre": self.genre,
        }
