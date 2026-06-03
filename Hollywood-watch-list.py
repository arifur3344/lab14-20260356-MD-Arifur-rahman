class Movie:

    def __init__(self, title, genre, status, rating):
        self.title = title
        self.genre = genre
        self.status = status
        self.rating = rating  # New Rating Attribute added

    def display_info(self):
        print(f"Title: {self.title}")
        print(f"Genre: {self.genre}")
        print(f"Status: {self.status}")
        print(f"Rating: {self.rating}/10")  # Displaying the rating

    def update_status(self, new_status):
        self.status = new_status


# Added rating (out of 10) as the 4th argument
movie1 = Movie("Inception", "Sci-Fi", "Completed", "8.8")
movie2 = Movie("Interstellar", "Sci-Fi", "Watching", "8.7")
movie3 = Movie("The Dark Knight", "Action", "Plan to Watch", "9.0")

movie_list = [movie1, movie2, movie3]

print("===== Movie Watchlist =====")
for movie in movie_list:
    movie.display_info()

print("Updating movie status...")
movie3.update_status("Watching")

print("Updated Anime:")
movie3.display_info()