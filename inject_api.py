import re

with open('app.py', 'r', encoding='utf-8') as f:
    app_py = f.read()

chat_api = '''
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

'''

if "/api/chat" not in app_py:
    app_py = app_py.replace("if __name__ == '__main__':", chat_api + "if __name__ == '__main__':")
    with open('app.py', 'w', encoding='utf-8') as f:
        f.write(app_py)
    print("Injected /api/chat into app.py")
else:
    print("Already exists")
