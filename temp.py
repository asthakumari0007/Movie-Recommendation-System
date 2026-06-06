import urllib.request
import urllib.parse
import json

movies = [
    ('Inception', 'YoHD9XEInc0', '6.0', '🧠 Inception'),
    ('Blade Runner 2049', 'gCcx85zbxz4', '5.0', '🌌 Blade Runner 2049'),
    ('Avengers: Endgame', 'TcMBFSGVi1c', '5.0', '🚀 Avengers: Endgame'),
    ('Joker', 'zAGVQLHvwOY', '5.0', '🃏 Joker'),
    ('Oppenheimer', 'uYPbbksJxIg', '6.0', '⚡ Oppenheimer'),
    ('Terminator 2: Judgment Day', 'CRRlbK5w8AE', '5.0', '🤖 Terminator 2: Judgment Day'),
    ('Gravity', 'OiTiKOy59o4', '5.0', '🛰 Gravity'),
    ('Ford v Ferrari', 'zyYgDtY2AMY', '6.0', '🏎 Ford v Ferrari')
]

html_output = ""
for title, yt_id, rating, display_title in movies:
    url = f'http://www.omdbapi.com/?t={urllib.parse.quote(title)}&apikey=thewdb'
    try:
        response = urllib.request.urlopen(url)
        data = json.loads(response.read())
        poster = data.get('Poster', '')
    except:
        poster = ''
        
    html_output += f'''                            <!-- {title} -->
                            <div class="trailer-card">
                                <div class="live-badge">🔥 Live Trending</div>
                                <img src="{poster}" alt="{title}">
                                <div class="trailer-overlay-play">
                                    <a href="#" onclick="playTrailer('https://www.youtube.com/watch?v={yt_id}', event)"><i class="fa-solid fa-play"></i></a>
                                </div>
                                <div class="trailer-info">
                                    <h3 style="font-size: 1rem; margin-bottom: 5px;">{display_title}</h3>
                                    <p class="trailer-rating"><i class="fa-solid fa-star" style="color: gold;"></i> {rating}</p>
                                </div>
                            </div>\n'''

with open("temp.html", "w", encoding="utf-8") as f:
    f.write(html_output)
print("done")
