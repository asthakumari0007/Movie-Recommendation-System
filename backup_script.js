Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import os; log_path = r'C:\Users\astha\.gemini\antigravity-ide\brain\2956eb7f-f4a0-46d0-9576-755cea0c3d2c\.system_generated\logs\transcript.jsonl'; import json; [print(json.loads(line).get('content', '')[:1000]) for line in open(log_path, 'r', encoding='utf-8') if 'TMDB_API_KEY' in line]
                                                                                                                                                                      ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\astha\AppData\Local\Programs\Python\Python313\Lib\encodings\cp1252.py", line 19, in encode
    return codecs.charmap_encode(input,self.errors,encoding_table)[0]
           ~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
UnicodeEncodeError: 'charmap' codec can't encode character '\U0001f3ac' in position 181: character maps to <undefined>
Created At: 2026-06-05T18:33:47Z
Completed At: 2026-06-05T18:33:47Z
File Path: `file:///d:/My%20Project/Movie%20Recommendation%20System%20%F0%9F%8E%AC/app.py`
Total Lines: 472
Total Bytes: 19673
Showing lines 247 to 305
247: @app.route('/api/movies/popular', methods=['GET'])
248: def get_popular_movies():
249:     try:
250:         # If TMDB API is present, fetch live popular movies
251:         if TMDB_API_KEY:
252:             try:
253:                 url = f"https://api.themoviedb.org/3/movie/popular?api_key={TMDB_API_KEY}&language=en-US&page=1"
254:                 response = requests.get(url, timeout=5)
255:                 data = response.json()
256:                 popular = []
257:                 if 'results' in data:
258:                
Created At: 2026-06-05T18:34:15Z
Completed At: 2026-06-05T18:34:15Z
File Path: `file:///d:/My%20Project/Movie%20Recommendation%20System%20%F0%9F%8E%AC/app.py`
Total Lines: 472
Total Bytes: 19673
Showing lines 50 to 65
50: # --- Initialize DB ---
51: with app.app_context():
52:     db.create_all()
53: 
54: # Load models
55: try:
56:     movies_dict = pickle.load(open('movie_dict.pkl', 'rb'))
57:     movies = pd.DataFrame(movies_dict)
58:     similarity = pickle.load(open('similarity.pkl', 'rb'))
59: except FileNotFoundError:
60:     movies = pd.DataFrame()
61:     similarity = []
62: 
63: TMDB_API_KEY = os.environ.get('TMDB_API_KEY', '') # Replace with your TMDB API Key
64: 
65: def get_fallback_details():