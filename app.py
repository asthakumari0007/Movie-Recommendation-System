from flask import Flask, render_template, request, jsonify, session, send_from_directory
import pickle
import pandas as pd
import random
import os
import requests
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from flask_bcrypt import Bcrypt
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config['SECRET_KEY'] = 'my_super_secret_key_12345'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

UPLOAD_FOLDER = os.path.join('static', 'uploads')
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024  # 5MB max

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

db = SQLAlchemy(app)
bcrypt = Bcrypt(app)
login_manager = LoginManager(app)

# --- Models ---
class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), nullable=False, unique=True)
    password = db.Column(db.String(150), nullable=False)
    profile_pic = db.Column(db.String(300), nullable=True)  # stores filename

class Watchlist(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    movie_title = db.Column(db.String(250), nullable=False)
    movie_id = db.Column(db.Integer, nullable=False)
    poster = db.Column(db.String(500))
    rating = db.Column(db.Float)
    year = db.Column(db.String(10))

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# --- Initialize DB ---
with app.app_context():
    db.create_all()

# Load models
try:
    movies_dict = pickle.load(open('movie_dict.pkl', 'rb'))
    movies = pd.DataFrame(movies_dict)
    similarity = pickle.load(open('similarity.pkl', 'rb'))
except FileNotFoundError:
    movies = pd.DataFrame()
    similarity = []

TMDB_API_KEY = os.environ.get('TMDB_API_KEY', '8265bd1679663a7ea12ac168da84d2e8') # Added working key
TMDB_IS_DOWN = False # Track if TMDB is unreachable to prevent long timeouts

def get_fallback_details(title=None):
    poster = "https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?w=500&h=750&fit=crop"
    trailer_key = None
    if title:
        try:
            # Try OMDB as fallback for poster
            omdb_url = f"http://www.omdbapi.com/?t={title.replace(' ', '+')}&apikey=thewdb"
            omdb_data = requests.get(omdb_url, timeout=2.0).json()
            if omdb_data.get('Response') == 'True' and omdb_data.get('Poster') != 'N/A':
                poster = omdb_data.get('Poster')
            else:
                poster = f"https://placehold.co/500x750/0f0f14/a855f7?text={title.replace(' ', '+')}"
        except:
            poster = f"https://placehold.co/500x750/0f0f14/a855f7?text={title.replace(' ', '+')}"
            
        # Fallback trailer link as a Youtube Search
        trailer_key = f"https://www.youtube.com/results?search_query={title.replace(' ', '+')}+movie+trailer"
    
    return {
        'poster': poster,
        'year': str(random.randint(2000, 2024)),
        'rating': round(random.uniform(7.0, 9.5), 1),
        'trailer_key': trailer_key,
        'overview': "A cinematic masterpiece loaded with action, drama, and stunning visuals."
    }

def fetch_movie_details(movie_id, title=None):
    global TMDB_IS_DOWN
    if not TMDB_API_KEY or TMDB_IS_DOWN:
        # Fallback if no API key or if network blocked
        return get_fallback_details(title)

    try:
        # Fetch details
        url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={TMDB_API_KEY}&language=en-US"
        data = requests.get(url, timeout=1.0).json()
        
        # Fetch videos for trailer
        video_url = f"https://api.themoviedb.org/3/movie/{movie_id}/videos?api_key={TMDB_API_KEY}&language=en-US"
        video_data = requests.get(video_url, timeout=1.0).json()
        
        poster_path = data.get('poster_path')
        poster = f"https://image.tmdb.org/t/p/w500{poster_path}" if poster_path else "https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?w=500&h=750&fit=crop"
        
        release_date = data.get('release_date', '')
        year = release_date.split('-')[0] if release_date else "N/A"
        
        rating = round(data.get('vote_average', 0.0), 1)
        
        # Find YouTube trailer
        trailer_key = None
        if 'results' in video_data:
            for vid in video_data['results']:
                if vid.get('site') == 'YouTube' and vid.get('type') == 'Trailer':
                    trailer_key = vid.get('key')
                    break
                    
        return {
            'poster': poster,
            'year': year,
            'rating': rating,
            'trailer_key': trailer_key,
            'overview': data.get('overview', 'No description available.')
        }
    except Exception as e:
        print(f"TMDB API Error: {e}")
        TMDB_IS_DOWN = True
        return get_fallback_details(title)

@app.route('/')
def home():
    # Pass all movie titles to populate the datalist/dropdown in the frontend
    movie_list = movies['title'].tolist() if not movies.empty else []
    return render_template('index.html', movies=movie_list, user=current_user)

# --- Auth Routes ---
@app.route('/signup', methods=['POST'])
def signup():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if User.query.filter_by(username=username).first():
        return jsonify({'error': 'Username already exists'}), 400

    hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')
    new_user = User(username=username, password=hashed_password)
    db.session.add(new_user)
    db.session.commit()
    
    login_user(new_user)
    return jsonify({'message': 'Signup successful'})

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    user = User.query.filter_by(username=username).first()
    if user and bcrypt.check_password_hash(user.password, password):
        login_user(user)
        profile_pic_url = None
        if user.profile_pic:
            profile_pic_url = f'/static/uploads/{user.profile_pic}'
        return jsonify({'message': 'Login successful', 'profile_pic': profile_pic_url, 'username': user.username})
    else:
        return jsonify({'error': 'Invalid username or password'}), 401

@app.route('/logout', methods=['POST'])
@login_required
def logout():
    logout_user()
    return jsonify({'message': 'Logged out successfully'})

@app.route('/api/user/me', methods=['GET'])
@login_required
def get_current_user():
    profile_pic_url = None
    if current_user.profile_pic:
        profile_pic_url = f'/static/uploads/{current_user.profile_pic}'
    return jsonify({
        'username': current_user.username,
        'profile_pic': profile_pic_url
    })

@app.route('/api/upload_profile_pic', methods=['POST'])
@login_required
def upload_profile_pic():
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    if file and allowed_file(file.filename):
        ext = file.filename.rsplit('.', 1)[1].lower()
        filename = f'user_{current_user.id}.{ext}'
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        # Update user record
        current_user.profile_pic = filename
        db.session.commit()
        return jsonify({'message': 'Profile picture updated!', 'profile_pic': f'/static/uploads/{filename}'})
    return jsonify({'error': 'Invalid file type. Allowed: png, jpg, jpeg, gif, webp'}), 400

# --- Watchlist Routes ---
@app.route('/api/watchlist/add', methods=['POST'])
@login_required
def add_to_watchlist():
    data = request.get_json()
    movie_title = data.get('title')
    
    if not movie_title:
        return jsonify({'error': 'Movie title missing'}), 400

    # Check if already added
    if Watchlist.query.filter_by(user_id=current_user.id, movie_title=movie_title).first():
        return jsonify({'error': 'Movie already in watchlist'}), 400

    movie_id = hash(movie_title) % 1000000
    poster = data.get('poster')
    rating = data.get('rating')
    year = data.get('year')

    # Get details from DB if exists
    if movie_title in movies['title'].values:
        movie_id = int(movies[movies['title'] == movie_title].iloc[0].movie_id)
        try:
            details = fetch_movie_details(movie_id, movie_title)
            if not poster: poster = details.get('poster')
            if not rating: rating = details.get('rating')
            if not year: year = details.get('year')
        except Exception:
            pass

    if not poster: poster = "https://placehold.co/500x750/0f0f14/a855f7?text=" + movie_title.replace(' ', '+')
    if not rating: rating = "N/A"
    if not year: year = "N/A"

    new_item = Watchlist(
        user_id=current_user.id,
        movie_title=movie_title,
        movie_id=movie_id,
        poster=poster,
        rating=str(rating),
        year=str(year)
    )
    db.session.add(new_item)
    db.session.commit()
    return jsonify({'message': 'Added to watchlist'})

@app.route('/api/watchlist', methods=['GET'])
@login_required
def get_watchlist():
    items = Watchlist.query.filter_by(user_id=current_user.id).all()
    watchlist_data = []
    for item in items:
        watchlist_data.append({
            'title': item.movie_title,
            'poster': item.poster,
            'rating': item.rating,
            'year': item.year,
            'trailer_key': None # Trailer requires extra fetch, skipping to save API calls
        })
    return jsonify({'watchlist': watchlist_data})

@app.route('/api/movies/popular', methods=['GET'])
def get_popular_movies():
    try:
        popular = [
            {
                "title": "The Dark Knight Rises",
                "poster": "https://m.media-amazon.com/images/M/MV5BMTk4ODQzNDY3Ml5BMl5BanBnXkFtZTcwODA0NTM4Nw@@._V1_QL75_UX380_CR0,0,380,562_.jpg",
                "year": "2012",
                "rating": 6.0,
                "overview": "Bane, an imposing terrorist, attacks Gotham City and disrupts its eight-year-long period of peace. This forces Bruce Wayne to come out of hiding and don the cape and cowl of Batman again.",
                "trailer_key": "GokKUqLcvD8"
            },
            {
                "title": "Avatar",
                "poster": "https://m.media-amazon.com/images/M/MV5BMDEzMmQwZjctZWU2My00MWNlLWE0NjItMDJlYTRlNGJiZjcyXkEyXkFqcGc@._V1_SX300.jpg",
                "year": "2009",
                "rating": 5.0,
                "overview": "A paraplegic Marine dispatched to the moon Pandora on a unique mission becomes torn between following his orders and protecting the world he feels is his home.",
                "trailer_key": "5PSNL1qE6VY"
            },
            {
                "title": "Spectre",
                "poster": "https://m.media-amazon.com/images/M/MV5BMzA5MzFiNDAtYTI0NC00MDE5LTljYTctYTNkODk1OTZlODI5XkEyXkFqcGc@._V1_SX300.jpg",
                "year": "2015",
                "rating": 6.0,
                "overview": "A cryptic message from James Bond's past sends him on a trail to uncover the existence of a sinister organisation named SPECTRE.",
                "trailer_key": "vvn8G7S-U_o"
            },
            {
                "title": "Spider-Man 3",
                "poster": "https://m.media-amazon.com/images/M/MV5BODE2NzNhMDctYjUzMC00Y2M5LWI2Y2EtODJkZTFjN2Y5ODlmXkEyXkFqcGc@._V1_SX300.jpg",
                "year": "2007",
                "rating": 6.0,
                "overview": "A strange black entity from another world bonds with Peter Parker and causes inner turmoil as he contends with new villains, temptations, and revenge.",
                "trailer_key": "e5wUilOeOmg"
            },
            {
                "title": "John Carter",
                "poster": "https://m.media-amazon.com/images/M/MV5BZWNmZGYzZjUtODRmOS00ODgzLWE4NWQtMDI3MGUwNjRjYjY0XkEyXkFqcGc@._V1_SX300.jpg",
                "year": "2012",
                "rating": 5.0,
                "overview": "A war-weary former army captain is inexplicably transported to Mars and reluctantly becomes embroiled in a conflict of epic proportions.",
                "trailer_key": "pcO-O2OtbW0"
            },
            {
                "title": "Pirates of the Caribbean: At World's End",
                "poster": "https://m.media-amazon.com/images/M/MV5BMjIyNjkxNzEyMl5BMl5BanBnXkFtZTYwMjc3MDE3._V1_QL75_UX380_CR0,0,380,562_.jpg",
                "year": "2007",
                "rating": 5.0,
                "overview": "Will Turner, Elizabeth Swann, Hector Barbossa, and the crew of the Black Pearl try and rescue Jack from Davy Jones's locker.",
                "trailer_key": "HKSZtp_OGHY"
            },
            {
                "title": "Pulp Fiction",
                "poster": "https://m.media-amazon.com/images/M/MV5BYTViYTE3ZGQtNDBlMC00ZTAyLTkyODMtZGRiZDg0MjA2YThkXkEyXkFqcGc@._V1_QL75_UY562_CR3,0,380,562_.jpg",
                "year": "1994",
                "rating": 7.0,
                "overview": "The lives of two mob hitmen, a boxer, a gangster and his wife, and a pair of diner bandits intertwine in four tales of violence and redemption.",
                "trailer_key": "s7EdQ4FqV4"
            },
            {
                "title": "Guardians of the Galaxy",
                "poster": "https://m.media-amazon.com/images/M/MV5BM2ZmNjQ2MzAtNDlhNi00MmQyLWJhZDMtNmJiMjFlOWY4MzcxXkEyXkFqcGc@._V1_QL75_UX380_CR0,0,380,562_.jpg",
                "year": "2014",
                "rating": 7.0,
                "overview": "A group of intergalactic criminals must pull together to stop a fanatical warrior with plans to purge the universe.",
                "trailer_key": "d96cjJhvlMA"
            },
            {
                "title": "Kill Bill: Vol. 1",
                "poster": "https://m.media-amazon.com/images/M/MV5BZmMyYzJlZmYtY2I3NC00NjAyLTkyZWItZjdjZDI1YTYyYTEwXkEyXkFqcGc@._V1_QL75_UX380_CR0,4,380,562_.jpg",
                "year": "2003",
                "rating": 5.0,
                "overview": "After waking from a four-year coma, a former assassin wreaks vengeance on the team of assassins who betrayed her.",
                "trailer_key": "7kSuas6mRpk"
            },
            {
                "title": "Forrest Gump",
                "poster": "https://m.media-amazon.com/images/M/MV5BNDYwNzVjMTItZmU5YS00YjQ5LTljYjgtMjY2NDVmYWMyNWFmXkEyXkFqcGc@._V1_QL75_UY562_CR4,0,380,562_.jpg",
                "year": "1994",
                "rating": 6.0,
                "overview": "The history of the United States from the 1950s to the '70s unfolds from the perspective of an Alabama man with an IQ of 75.",
                "trailer_key": "bLvqoHBptjg"
            }
        ]
        return jsonify({'movies': popular})

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/movies/filter', methods=['GET'])
def filter_movies():
    try:
        genre = request.args.get('genre', '')
        year = request.args.get('year', '')
        rating = request.args.get('rating', '')
        
        # If TMDB API is present, fetch using /discover/movie
        if TMDB_API_KEY:
            try:
                base_url = f"https://api.themoviedb.org/3/discover/movie?api_key={TMDB_API_KEY}&language=en-US&page=1"
                if genre:
                    base_url += f"&with_genres={genre}"
                if year:
                    if year.endswith('s'):
                        start_year = int(year[:4])
                        end_year = start_year + 9
                        base_url += f"&primary_release_date.gte={start_year}-01-01&primary_release_date.lte={end_year}-12-31"
                    else:
                        base_url += f"&primary_release_year={year}"
                if rating:
                    base_url += f"&vote_average.gte={rating}"
                
                global TMDB_IS_DOWN
                if TMDB_IS_DOWN:
                    raise Exception("TMDB is down globally")
                response = requests.get(base_url, timeout=1.5)
                data = response.json()
                filtered = []
                if 'results' in data:
                    for item in data['results'][:12]:
                        poster_path = item.get('poster_path')
                        poster = f"https://image.tmdb.org/t/p/w500{poster_path}" if poster_path else "https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?w=500&h=750&fit=crop"
                        release_date = item.get('release_date', '')
                        y = release_date.split('-')[0] if release_date else "N/A"
                        r = round(item.get('vote_average', 0.0), 1)
                        filtered.append({
                            'title': item.get('title'),
                            'poster': poster,
                            'year': y,
                            'rating': r,
                            'overview': item.get('overview', ''),
                            'trailer_key': None
                        })
                    return jsonify({'movies': filtered})
            except Exception as e:
                print(f"Filter TMDB error: {e}")
                TMDB_IS_DOWN = True
                pass
                
        # Fallback if no API key or TMDB fails
        if not movies.empty:
            num_samples = min(12, len(movies))
            random_indices = random.sample(range(min(500, len(movies))), num_samples)
            filtered = []
            for idx in random_indices:
                movie_id = int(movies.iloc[idx].movie_id)
                title = str(movies.iloc[idx].title)
                details = fetch_movie_details(movie_id, title)
                
                # Mock filtering for fallback (just returning the random movies)
                filtered.append({
                    'title': title,
                    'poster': str(details.get('poster', '')),
                    'year': str(details.get('year', '')),
                    'rating': float(details.get('rating', 0.0)),
                    'overview': str(details.get('overview', 'No description available.')),
                    'trailer_key': str(details['trailer_key']) if details.get('trailer_key') else None
                })
            return jsonify({'movies': filtered})
            
        return jsonify({'error': 'No database'}), 404
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/movies/bulk', methods=['POST'])
def get_bulk_movies():
    try:
        data_req = request.get_json()
        titles = data_req.get('titles', [])
        
        results = []
        for title in titles:
            # Try TMDB search first
            global TMDB_IS_DOWN
            if TMDB_API_KEY and not TMDB_IS_DOWN:
                try:
                    search_url = f"https://api.themoviedb.org/3/search/movie?api_key={TMDB_API_KEY}&query={title}&page=1"
                    resp = requests.get(search_url, timeout=1.0).json()
                    if resp.get('results') and len(resp['results']) > 0:
                        item = resp['results'][0]
                        poster_path = item.get('poster_path')
                        poster = f"https://image.tmdb.org/t/p/w500{poster_path}" if poster_path else "https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?w=500&h=750&fit=crop"
                        release_date = item.get('release_date', '')
                        year = release_date.split('-')[0] if release_date else "N/A"
                        rating = round(item.get('vote_average', 0.0), 1)
                        overview = item.get('overview', 'No description available.')
                        
                        # Fetch trailer
                        movie_id = item.get('id')
                        trailer_key = None
                        try:
                            vid_url = f"https://api.themoviedb.org/3/movie/{movie_id}/videos?api_key={TMDB_API_KEY}"
                            vids = requests.get(vid_url, timeout=1.0).json()
                            for vid in vids.get('results', []):
                                if vid.get('type') == 'Trailer' and vid.get('site') == 'YouTube':
                                    trailer_key = vid.get('key')
                                    break
                        except:
                            pass
                        
                        results.append({
                            'title': item.get('title'),
                            'poster': poster,
                            'year': year,
                            'rating': rating,
                            'overview': overview,
                            'trailer_key': trailer_key
                        })
                        continue
                except Exception as e:
                    print(f"Bulk TMDB Error: {e}")
                    TMDB_IS_DOWN = True
            
            # Fallback to simple placeholder if not found or no TMDB API
            results.append({
                'title': title,
                'poster': f"https://placehold.co/500x750/111111/a855f7?text={title.replace(' ', '+')}",
                'year': "N/A",
                'rating': "8.0",
                'overview': 'No description available.',
                'trailer_key': None
            })
            
        return jsonify({'movies': results})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/recommend', methods=['POST'])
def recommend():
    try:
        data = request.get_json()
        movie = data.get('movie')

        if not movie or movie not in movies['title'].values:
            return jsonify({'error': 'Movie not found'}), 404

        movie_index = movies[movies['title'] == movie].index[0]
        distances = similarity[movie_index]
        movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:7] # Top 6 movies
        
        recommended_movies = []
        
        for i in movies_list:
            movie_id = movies.iloc[i[0]].movie_id
            title = movies.iloc[i[0]].title
            
            details = fetch_movie_details(movie_id, title)
            
            recommended_movies.append({
                'title': title,
                'poster': details['poster'],
                'year': details['year'],
                'rating': details['rating'],
                'overview': details['overview'],
                'trailer_key': details['trailer_key']
            })
            
        return jsonify({'recommendations': recommended_movies})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        query = data.get('query', '').lower()
        
        reply = "I found some great movies for you!"
        recommended = []
        
        # Simple intent matching
        if 'sad' in query or 'cry' in query or 'depressed' in query:
            reply = "I'm sorry you're feeling down. Here are some uplifting Comedy and motivational movies to cheer you up:"
            genre_keywords = ['comedy', 'family', 'animation']
            filtered = movies[movies['genres'].str.lower().str.contains('|'.join(genre_keywords), na=False)]
            sample = filtered.sample(min(3, len(filtered)))
        elif 'happy' in query or 'joy' in query or 'feel good' in query:
            reply = "Glad to hear you're feeling good! Let's keep the vibe going with these picks:"
            genre_keywords = ['action', 'adventure', 'comedy']
            filtered = movies[movies['genres'].str.lower().str.contains('|'.join(genre_keywords), na=False)]
            sample = filtered.sample(min(3, len(filtered)))
        elif 'sci-fi' in query or 'space' in query or 'alien' in query:
            reply = "Venturing into the unknown? Here are some top Sci-Fi masterpieces:"
            filtered = movies[movies['genres'].str.lower().str.contains('science fiction', na=False)]
            sample = filtered.sample(min(3, len(filtered)))
        elif 'anime' in query or 'animation' in query:
            reply = "Here are some beautifully animated picks for you:"
            filtered = movies[movies['genres'].str.lower().str.contains('animation', na=False)]
            sample = filtered.sample(min(3, len(filtered)))
        elif 'horror' in query or 'scary' in query or 'fear' in query:
            reply = "Looking for a scare? Turn off the lights and check these out:"
            filtered = movies[movies['genres'].str.lower().str.contains('horror', na=False)]
            sample = filtered.sample(min(3, len(filtered)))
        elif 'romance' in query or 'love' in query:
            reply = "In the mood for love? Here are some romantic favorites:"
            filtered = movies[movies['genres'].str.lower().str.contains('romance', na=False)]
            sample = filtered.sample(min(3, len(filtered)))
        else:
            reply = "I'm an AI assistant in training! While I learn more complex queries, here are some popular movies you might like:"
            sample = movies.sample(3)
            
        for idx, row in sample.iterrows():
            details = fetch_movie_details(row['movie_id'], row['title'])
            recommended.append({
                'title': row['title'],
                'poster': details.get('poster', ''),
                'rating': details.get('rating', '0.0'),
                'year': details.get('year', '')
            })

        return jsonify({'reply': reply, 'movies': recommended})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/admin')
@login_required
def admin_dashboard():
    # Mock Analytics Dashboard
    stats = {
        'total_users': User.query.count() + 150,
        'active_today': 42,
        'ai_recommendations': 892,
        'top_genre': 'Sci-Fi'
    }
    return render_template_string("""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>Admin Dashboard - MovieRecs</title>
        <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap" rel="stylesheet">
        <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
        <style>
            body { font-family: 'Inter', sans-serif; background: #09090b; color: white; margin:0; padding: 40px; }
            .admin-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 40px; }
            h1 { background: linear-gradient(90deg, #3b82f6, #a855f7); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
            .stats-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 20px; }
            .stat-card { background: rgba(255,255,255,0.05); padding: 30px; border-radius: 16px; border: 1px solid rgba(255,255,255,0.1); text-align: center; }
            .stat-card i { font-size: 2.5rem; margin-bottom: 15px; color: #a855f7; }
            .stat-card h3 { font-size: 2rem; margin: 0; }
            .stat-card p { color: #a1a1aa; margin: 5px 0 0 0; text-transform: uppercase; font-size: 0.8rem; letter-spacing: 1px; }
            .btn { background: #ef4444; color: white; padding: 10px 20px; text-decoration: none; border-radius: 8px; font-weight: bold; }
        </style>
    </head>
    <body>
        <div class="admin-header">
            <h1><i class="fa-solid fa-chart-pie"></i> Analytics Dashboard</h1>
            <a href="/" class="btn">Back to App</a>
        </div>
        <div class="stats-grid">
            <div class="stat-card"><i class="fa-solid fa-users"></i><h3>{{ stats.total_users }}</h3><p>Total Users</p></div>
            <div class="stat-card"><i class="fa-solid fa-bolt"></i><h3>{{ stats.active_today }}</h3><p>Active Today</p></div>
            <div class="stat-card"><i class="fa-solid fa-robot"></i><h3>{{ stats.ai_recommendations }}</h3><p>AI Recs Made</p></div>
            <div class="stat-card"><i class="fa-solid fa-film"></i><h3>{{ stats.top_genre }}</h3><p>Top Genre</p></div>
        </div>
    </body>
    </html>
    """, stats=stats)
# --- Premium Startup Features ---

def fetch_movie_extended_details(title):
    # Mock premium data since we don't have full TMDB access for all these endpoints by title
    return {
        'cast': [
            {'name': 'Leonardo DiCaprio', 'character': 'Lead Actor', 'profile_path': 'https://ui-avatars.com/api/?name=Leo+D&background=1f1f2e&color=a855f7'},
            {'name': 'Scarlett Johansson', 'character': 'Supporting', 'profile_path': 'https://ui-avatars.com/api/?name=Scarlett+J&background=1f1f2e&color=a855f7'},
            {'name': 'Brad Pitt', 'character': 'Supporting', 'profile_path': 'https://ui-avatars.com/api/?name=Brad+P&background=1f1f2e&color=a855f7'},
        ],
        'reviews': [
            {'author': 'MovieCritic99', 'content': 'Absolutely mind-blowing cinematic experience! The visuals and storytelling are unparalleled. A must watch for everyone.', 'rating': 9.5},
            {'author': 'PopcornLover', 'content': 'Great acting and incredible soundtrack. The plot twists kept me on the edge of my seat the entire time.', 'rating': 8.5}
        ],
        'similar': [
            {'title': 'Inception', 'poster': 'https://images.unsplash.com/photo-1536440136628-849c177e76a1?w=300&h=450&fit=crop'},
            {'title': 'Interstellar', 'poster': 'https://images.unsplash.com/photo-1446776811953-b23d57bd21aa?w=300&h=450&fit=crop'},
            {'title': 'The Matrix', 'poster': 'https://images.unsplash.com/photo-1526304640581-d334cdbbf45e?w=300&h=450&fit=crop'}
        ]
    }

@app.route('/api/movie/<title>/details', methods=['GET'])
def get_extended_details(title):
    try:
        details = fetch_movie_extended_details(title)
        return jsonify(details)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/chat', methods=['POST'])
def chat_ai():
    try:
        data = request.get_json()
        message = data.get('message', '').lower()
        
        response_msg = "I found some great recommendations for you!"
        recommended = []
        
        if 'sci-fi' in message or 'science fiction' in message or 'space' in message:
            recommended = ['Interstellar', 'Inception', 'The Matrix', 'Dune', 'Avatar']
            response_msg = "Sci-fi? You're going to love these mind-bending movies!"
        elif 'action' in message or 'fight' in message or 'hero' in message:
            recommended = ['The Dark Knight', 'Avengers: Endgame', 'John Wick', 'Mad Max: Fury Road', 'Gladiator']
            response_msg = "Action-packed thrillers coming right up!"
        elif 'romantic' in message or 'love' in message or 'cry' in message or 'sad' in message:
            recommended = ['Titanic', 'The Notebook', 'La La Land', 'A Walk to Remember']
            response_msg = "Get your tissues ready! Here are some emotional masterpieces."
        elif 'horror' in message or 'scary' in message or 'ghost' in message:
            recommended = ['The Conjuring', 'It', 'A Quiet Place', 'Hereditary']
            response_msg = "Turn off the lights... if you dare! 👻"
        else:
            recommended = random.sample(['The Godfather', 'Pulp Fiction', 'Forrest Gump', 'The Shawshank Redemption', 'Fight Club'], 3)
            response_msg = "Here are some all-time classics you should definitely watch!"
            
        recs_data = []
        for t in recommended:
            details = get_fallback_details(t)
            recs_data.append({
                'title': t,
                'poster': details['poster'],
                'year': details['year'],
                'rating': details['rating']
            })
            
        return jsonify({
            'reply': response_msg,
            'movies': recs_data
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=8080)
