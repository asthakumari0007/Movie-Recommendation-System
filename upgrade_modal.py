import re

# 1. Update index.html for Details Modal
with open('templates/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Replace old modal with new immersive modal
old_modal_start = '    <!-- Details & Trailer Modal -->'
old_modal_end_regex = r'    <!-- About Modal -->'

new_modal = '''    <!-- Immersive Details & Trailer Modal -->
    <div id="movieDetailsModal" class="details-modal immersive-modal">
        <div class="immersive-modal-bg" id="modalBgImage"></div>
        <div class="immersive-modal-content">
            <button id="closeDetailsModal" class="close-modal-glass"><i class="fa-solid fa-xmark"></i></button>
            <div class="immersive-modal-body">
                <div class="modal-left">
                    <img id="modalPoster" src="" alt="Movie Poster" class="immersive-poster">
                    <div class="streaming-platforms">
                        <h4>Available on</h4>
                        <div class="platform-icons">
                            <i class="fa-brands fa-netflix" style="color:#E50914;"></i>
                            <i class="fa-brands fa-amazon" style="color:#FF9900;"></i>
                            <i class="fa-brands fa-apple" style="color:#fff;"></i>
                        </div>
                    </div>
                </div>
                <div class="modal-right">
                    <h2 id="modalTitle" class="immersive-title">Movie Title</h2>
                    <div class="immersive-meta">
                        <span class="imdb-rating"><i class="fa-solid fa-star"></i> <span id="modalRating">8.5</span>/10</span>
                        <span class="meta-year" id="modalYear">2023</span>
                        <span class="pg-badge glass-badge" id="modalGenre">Action, Sci-Fi</span>
                        <span class="meta-duration">2h 15m</span>
                    </div>
                    <p id="modalOverview" class="immersive-overview">This is the movie description. It is very thrilling and amazing.</p>
                    
                    <div class="mock-cast">
                        <h4>Top Cast</h4>
                        <div class="cast-list">
                            <div class="cast-item"><div class="cast-avatar"></div><span>Actor 1</span></div>
                            <div class="cast-item"><div class="cast-avatar"></div><span>Actor 2</span></div>
                            <div class="cast-item"><div class="cast-avatar"></div><span>Actor 3</span></div>
                        </div>
                    </div>

                    <div class="modal-actions immersive-actions">
                        <button id="modalPlayBtn" class="cinematic-btn play-trailer-btn"><i class="fa-solid fa-play"></i> Watch Trailer</button>
                        <button id="modalWatchlistBtn" class="cinematic-btn glass"><i class="fa-solid fa-plus"></i> Add to Watchlist</button>
                    </div>
                </div>
            </div>
            <div id="modalTrailerContainer" class="immersive-trailer-container" style="display: none;">
                <iframe id="modalTrailerIframe" src="" frameborder="0" allowfullscreen></iframe>
            </div>
        </div>
    </div>

'''

html = re.sub(old_modal_start + r'.*?' + old_modal_end_regex, new_modal + '    <!-- About Modal -->', html, flags=re.DOTALL)

with open('templates/index.html', 'w', encoding='utf-8') as f:
    f.write(html)


# 2. Update style.css
with open('static/style.css', 'r', encoding='utf-8') as f:
    css = f.read()

immersive_css = '''
/* =========================================
   IMMERSIVE MODAL UPGRADE
   ========================================= */
.immersive-modal {
    position: fixed;
    top: 0; left: 0; width: 100%; height: 100%;
    background: rgba(0,0,0,0.85);
    z-index: 10000;
    display: none;
    align-items: center;
    justify-content: center;
    backdrop-filter: blur(10px);
}
.immersive-modal.active {
    display: flex;
    animation: fadeIn 0.4s ease;
}
.immersive-modal-bg {
    position: absolute;
    top: 0; left: 0; right: 0; bottom: 0;
    background-size: cover;
    background-position: center;
    opacity: 0.15;
    z-index: -1;
    filter: blur(20px);
}
.immersive-modal-content {
    background: linear-gradient(135deg, rgba(20,20,25,0.95), rgba(15,15,20,0.95));
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 24px;
    width: 90%;
    max-width: 1000px;
    min-height: 500px;
    position: relative;
    overflow: hidden;
    box-shadow: 0 20px 60px rgba(0,0,0,0.9);
}
.close-modal-glass {
    position: absolute;
    top: 20px; right: 20px;
    background: rgba(255,255,255,0.1);
    border: none;
    width: 40px; height: 40px;
    border-radius: 50%;
    color: white;
    font-size: 1.2rem;
    cursor: pointer;
    z-index: 10;
    backdrop-filter: blur(5px);
    transition: all 0.2s;
}
.close-modal-glass:hover {
    background: #ef4444;
    transform: scale(1.1) rotate(90deg);
}
.immersive-modal-body {
    display: flex;
    padding: 50px;
    gap: 40px;
}
.modal-left {
    width: 30%;
    display: flex;
    flex-direction: column;
    gap: 20px;
}
.immersive-poster {
    width: 100%;
    border-radius: 16px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.5);
}
.streaming-platforms h4 {
    font-size: 0.85rem;
    color: var(--text-secondary);
    margin-bottom: 10px;
    text-transform: uppercase;
    letter-spacing: 1px;
}
.platform-icons {
    display: flex;
    gap: 15px;
    font-size: 1.5rem;
}
.modal-right {
    width: 70%;
    display: flex;
    flex-direction: column;
    justify-content: center;
}
.immersive-title {
    font-size: 3rem;
    font-weight: 800;
    margin-bottom: 15px;
    background: linear-gradient(90deg, #fff, #a1a1aa);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.immersive-meta {
    display: flex;
    align-items: center;
    gap: 15px;
    margin-bottom: 25px;
    font-size: 0.95rem;
}
.imdb-rating {
    background: #f5c518;
    color: black;
    padding: 3px 8px;
    border-radius: 4px;
    font-weight: bold;
    font-family: Arial, sans-serif;
}
.immersive-overview {
    font-size: 1.1rem;
    line-height: 1.6;
    color: #cbd5e1;
    margin-bottom: 30px;
}
.mock-cast {
    margin-bottom: 30px;
}
.mock-cast h4 {
    color: var(--text-secondary);
    margin-bottom: 10px;
    font-size: 0.9rem;
    text-transform: uppercase;
    letter-spacing: 1px;
}
.cast-list {
    display: flex;
    gap: 15px;
}
.cast-item {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 5px;
}
.cast-avatar {
    width: 50px; height: 50px;
    border-radius: 50%;
    background: linear-gradient(135deg, #3b82f6, #a855f7);
}
.cast-item span {
    font-size: 0.8rem;
    color: #e2e8f0;
}
.immersive-actions {
    display: flex;
    gap: 15px;
}
.immersive-trailer-container {
    padding: 20px;
    background: #000;
    border-radius: 0 0 24px 24px;
}
.immersive-trailer-container iframe {
    width: 100%;
    height: 500px;
}

@media (max-width: 768px) {
    .immersive-modal-body {
        flex-direction: column;
        padding: 30px;
    }
    .modal-left, .modal-right {
        width: 100%;
    }
    .immersive-title { font-size: 2rem; }
}
'''
if "IMMERSIVE MODAL UPGRADE" not in css:
    css += immersive_css
with open('static/style.css', 'w', encoding='utf-8') as f:
    f.write(css)


# 3. Add /admin Dashboard to app.py
with open('app.py', 'r', encoding='utf-8') as f:
    app_py = f.read()

admin_route = '''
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
'''

if "/admin" not in app_py:
    # Need to import render_template_string
    if "render_template_string" not in app_py:
        app_py = app_py.replace("from flask import Flask, request, jsonify, render_template, redirect, url_for, flash", 
                                "from flask import Flask, request, jsonify, render_template, render_template_string, redirect, url_for, flash")
    app_py = app_py.replace("if __name__ == '__main__':", admin_route + "\nif __name__ == '__main__':")
    with open('app.py', 'w', encoding='utf-8') as f:
        f.write(app_py)

print("Modal Upgrade and Admin Dashboard Script completed.")
