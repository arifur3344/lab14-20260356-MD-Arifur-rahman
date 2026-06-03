class Movie:

    def __init__(self, title, genre, status):
        self.title = title
        self.genre = genre
        self.status = status

    def display_info(self):
        print(f"Title: {self.title}")
        print(f"Genre: {self.genre}")
        print(f"Status: {self.status}")


movie1 = Movie("Inception", "Sci-Fi", "Completed")
movie2 = Movie("Interstellar", "Sci-Fi", "Watching")
movie3 = Movie("The Dark Knight", "Action", "Plan to Watch")

movie_list = [movie1, movie2, movie3]

print("===== Movie Watchlist =====")
for movie in movie_list:
    movie.display_info()

print("Updating movie status...")


print("Updated Anime:")  
movie3.display_info()