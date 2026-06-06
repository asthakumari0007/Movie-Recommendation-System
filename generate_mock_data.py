import os
import pandas as pd
import json

def create_mock_data():
    os.makedirs('dataset', exist_ok=True)
    
    # Mock Movies Data
    movies_data = [
        {"id": 19995, "title": "Avatar", "overview": "In the 22nd century, a paraplegic Marine is dispatched to the moon Pandora...", "genres": '[{"id": 28, "name": "Action"}, {"id": 12, "name": "Adventure"}, {"id": 14, "name": "Fantasy"}, {"id": 878, "name": "Science Fiction"}]', "keywords": '[{"id": 1463, "name": "culture clash"}, {"id": 2964, "name": "future"}, {"id": 3386, "name": "space war"}]'},
        {"id": 285, "title": "Pirates of the Caribbean: At World's End", "overview": "Captain Barbossa, long believed to be dead...", "genres": '[{"id": 12, "name": "Adventure"}, {"id": 14, "name": "Fantasy"}, {"id": 28, "name": "Action"}]', "keywords": '[{"id": 270, "name": "ocean"}, {"id": 726, "name": "drug abuse"}, {"id": 911, "name": "exotic island"}]'},
        {"id": 206647, "title": "Spectre", "overview": "A cryptic message from Bond’s past sends him on a trail to uncover a sinister organization...", "genres": '[{"id": 28, "name": "Action"}, {"id": 12, "name": "Adventure"}, {"id": 80, "name": "Crime"}]', "keywords": '[{"id": 470, "name": "spy"}, {"id": 818, "name": "based on novel"}, {"id": 4289, "name": "secret agent"}]'},
        {"id": 49026, "title": "The Dark Knight Rises", "overview": "Following the death of District Attorney Harvey Dent...", "genres": '[{"id": 28, "name": "Action"}, {"id": 80, "name": "Crime"}, {"id": 18, "name": "Drama"}, {"id": 53, "name": "Thriller"}]', "keywords": '[{"id": 849, "name": "dc comics"}, {"id": 853, "name": "crime fighter"}, {"id": 949, "name": "terrorist"}]'},
        {"id": 49529, "title": "John Carter", "overview": "John Carter is a war-weary, former military captain who's inexplicably transported to Mars...", "genres": '[{"id": 28, "name": "Action"}, {"id": 12, "name": "Adventure"}, {"id": 878, "name": "Science Fiction"}]', "keywords": '[{"id": 818, "name": "based on novel"}, {"id": 839, "name": "mars"}, {"id": 1456, "name": "medallion"}]'},
        {"id": 559, "title": "Spider-Man 3", "overview": "The seemingly invincible Spider-Man goes up against an all-new crop of villains...", "genres": '[{"id": 14, "name": "Fantasy"}, {"id": 28, "name": "Action"}, {"id": 12, "name": "Adventure"}]', "keywords": '[{"id": 851, "name": "dual identity"}, {"id": 1453, "name": "amnesia"}]'},
        {"id": 118340, "title": "Guardians of the Galaxy", "overview": "Light years from Earth, 26 years after being abducted, Peter Quill finds himself...", "genres": '[{"id": 28, "name": "Action"}, {"id": 878, "name": "Science Fiction"}, {"id": 12, "name": "Adventure"}]', "keywords": '[{"id": 8828, "name": "marvel comic"}, {"id": 9663, "name": "superhero"}]'},
        {"id": 13, "title": "Forrest Gump", "overview": "A man with a low IQ has accomplished great things in his life...", "genres": '[{"id": 35, "name": "Comedy"}, {"id": 18, "name": "Drama"}, {"id": 10749, "name": "Romance"}]', "keywords": '[{"id": 422, "name": "vietnam veteran"}, {"id": 446, "name": "hippie"}]'},
        {"id": 24, "title": "Kill Bill: Vol. 1", "overview": "An assassin is shot by her ruthless employer...", "genres": '[{"id": 28, "name": "Action"}, {"id": 80, "name": "Crime"}]', "keywords": '[{"id": 269, "name": "assassination"}, {"id": 331, "name": "martial arts"}]'},
        {"id": 680, "title": "Pulp Fiction", "overview": "A burger-loving hit man, his philosophical partner...", "genres": '[{"id": 53, "name": "Thriller"}, {"id": 80, "name": "Crime"}]', "keywords": '[{"id": 396, "name": "transporter"}, {"id": 1415, "name": "small town"}]'}
    ]
    movies_df = pd.DataFrame(movies_data)
    movies_df.to_csv('dataset/tmdb_5000_movies.csv', index=False)

    # Mock Credits Data
    credits_data = [
        {"movie_id": 19995, "title": "Avatar", "cast": '[{"name": "Sam Worthington"}, {"name": "Zoe Saldana"}, {"name": "Sigourney Weaver"}]', "crew": '[{"job": "Director", "name": "James Cameron"}]'},
        {"movie_id": 285, "title": "Pirates of the Caribbean: At World's End", "cast": '[{"name": "Johnny Depp"}, {"name": "Orlando Bloom"}, {"name": "Keira Knightley"}]', "crew": '[{"job": "Director", "name": "Gore Verbinski"}]'},
        {"movie_id": 206647, "title": "Spectre", "cast": '[{"name": "Daniel Craig"}, {"name": "Christoph Waltz"}, {"name": "Léa Seydoux"}]', "crew": '[{"job": "Director", "name": "Sam Mendes"}]'},
        {"movie_id": 49026, "title": "The Dark Knight Rises", "cast": '[{"name": "Christian Bale"}, {"name": "Michael Caine"}, {"name": "Gary Oldman"}]', "crew": '[{"job": "Director", "name": "Christopher Nolan"}]'},
        {"movie_id": 49529, "title": "John Carter", "cast": '[{"name": "Taylor Kitsch"}, {"name": "Lynn Collins"}, {"name": "Samantha Morton"}]', "crew": '[{"job": "Director", "name": "Andrew Stanton"}]'},
        {"movie_id": 559, "title": "Spider-Man 3", "cast": '[{"name": "Tobey Maguire"}, {"name": "Kirsten Dunst"}, {"name": "James Franco"}]', "crew": '[{"job": "Director", "name": "Sam Raimi"}]'},
        {"movie_id": 118340, "title": "Guardians of the Galaxy", "cast": '[{"name": "Chris Pratt"}, {"name": "Zoe Saldana"}, {"name": "Dave Bautista"}]', "crew": '[{"job": "Director", "name": "James Gunn"}]'},
        {"movie_id": 13, "title": "Forrest Gump", "cast": '[{"name": "Tom Hanks"}, {"name": "Robin Wright"}, {"name": "Gary Sinise"}]', "crew": '[{"job": "Director", "name": "Robert Zemeckis"}]'},
        {"movie_id": 24, "title": "Kill Bill: Vol. 1", "cast": '[{"name": "Uma Thurman"}, {"name": "Lucy Liu"}, {"name": "Vivica A. Fox"}]', "crew": '[{"job": "Director", "name": "Quentin Tarantino"}]'},
        {"movie_id": 680, "title": "Pulp Fiction", "cast": '[{"name": "John Travolta"}, {"name": "Samuel L. Jackson"}, {"name": "Uma Thurman"}]', "crew": '[{"job": "Director", "name": "Quentin Tarantino"}]'}
    ]
    credits_df = pd.DataFrame(credits_data)
    credits_df.to_csv('dataset/tmdb_5000_credits.csv', index=False)
    
    print("Mock dataset created successfully in 'dataset/' folder.")

if __name__ == "__main__":
    create_mock_data()
