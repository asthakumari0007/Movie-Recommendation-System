import re

# 1. Update index.html
with open('templates/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

hero_split_regex = r'<!-- Split Hero Section -->.*?<section class="search-section"'
hero_cinematic_html = '''<!-- Cinematic Hero Section -->
            <section class="hero-cinematic">
                <div class="hero-cinematic-bg" id="featuredMovieBg">
                    <div class="hero-cinematic-overlay">
                        <div class="hero-cinematic-content">
                            <span class="featured-badge glass-badge"><i class="fa-solid fa-fire"></i> #1 Trending</span>
                            <h1 id="featuredMovieTitle">D U N E<br><span style="font-size:1.5rem; letter-spacing:4px; font-weight:400;">P A R T   T W O</span></h1>
                            <div class="featured-meta">
                                <span><i class="fa-solid fa-star" style="color: #fbbf24;"></i> <span id="featuredMovieRating">8.6/10</span></span>
                                <span id="featuredMovieYear">2024</span>
                                <span class="pg-badge glass-badge" id="featuredMovieCert">PG-13</span>
                                <span id="featuredMovieDuration">2h 46m</span>
                            </div>
                            <p class="featured-desc" id="featuredMovieDesc">Paul Atreides unites with Chani and the Fremen while seeking revenge against the conspirators who destroyed his family.</p>
                            
                            <div class="hero-actions">
                                <button id="heroWatchTrailerBtn" class="play-trailer-btn cinematic-btn"><i class="fa-solid fa-play"></i> Play</button>
                                <button id="heroAddWatchlistBtn" class="add-watchlist-btn cinematic-btn glass"><i class="fa-solid fa-plus"></i> My List</button>
                                <button id="heroRecommendBtn" class="cinematic-btn glass-purple"><i class="fa-solid fa-wand-magic-sparkles"></i> Recommend For Me</button>
                            </div>
                        </div>
                    </div>
                    
                    <button class="hero-nav-btn prev-btn glass-nav" id="heroPrevBtn"><i class="fa-solid fa-chevron-left"></i></button>
                    <button class="hero-nav-btn next-btn glass-nav" id="heroNextBtn"><i class="fa-solid fa-chevron-right"></i></button>
                    
                    <div class="slider-dots cinematic-dots" id="heroSliderDots">
                        <span class="dot active" data-index="0"></span>
                        <span class="dot" data-index="1"></span>
                        <span class="dot" data-index="2"></span>
                        <span class="dot" data-index="3"></span>
                    </div>
                </div>
            </section>

            <!-- Search Area -->
            <section class="search-section"'''

html = re.sub(hero_split_regex, hero_cinematic_html, html, flags=re.DOTALL)

with open('templates/index.html', 'w', encoding='utf-8') as f:
    f.write(html)


# 2. Update style.css
with open('static/style.css', 'r', encoding='utf-8') as f:
    css = f.read()

# Add Glassmorphism and Cinematic classes
cinematic_css = '''
/* =========================================
   CINEMATIC & GLASSMORPHISM UPGRADE
   ========================================= */

/* Global Glass Classes */
.glass {
    background: rgba(255, 255, 255, 0.05);
    backdrop-filter: blur(15px);
    -webkit-backdrop-filter: blur(15px);
    border: 1px solid rgba(255, 255, 255, 0.1);
}
.glass-purple {
    background: rgba(168, 85, 247, 0.15);
    backdrop-filter: blur(15px);
    -webkit-backdrop-filter: blur(15px);
    border: 1px solid rgba(168, 85, 247, 0.3);
}

/* Cinematic Hero */
.hero-cinematic {
    width: 100%;
    margin-top: -30px; /* pull up into nav space */
    margin-left: -50px;
    margin-right: -50px;
    width: calc(100% + 100px);
    height: 70vh;
    min-height: 500px;
    position: relative;
    border-radius: 0 0 24px 24px;
    overflow: hidden;
    margin-bottom: 40px;
}

.hero-cinematic-bg {
    background-image: url('https://image.tmdb.org/t/p/original/d5NXSklXo0qyIYkgV94XAgMIckC.jpg');
    background-size: cover;
    background-position: center 20%;
    width: 100%;
    height: 100%;
    transition: background-image 1.5s ease-in-out;
    position: relative;
}

.hero-cinematic-overlay {
    position: absolute;
    top: 0; left: 0; right: 0; bottom: 0;
    background: linear-gradient(to right, rgba(9, 9, 11, 1) 0%, rgba(9, 9, 11, 0.7) 40%, transparent 100%),
                linear-gradient(to top, rgba(9, 9, 11, 1) 0%, transparent 30%);
    display: flex;
    align-items: center;
    padding: 60px;
}

.hero-cinematic-content {
    max-width: 600px;
    animation: slideUpFade 1s cubic-bezier(0.16, 1, 0.3, 1) forwards;
}

@keyframes slideUpFade {
    0% { opacity: 0; transform: translateY(40px); }
    100% { opacity: 1; transform: translateY(0); }
}

.hero-cinematic-content h1 {
    font-size: 4rem;
    font-weight: 900;
    letter-spacing: 2px;
    margin-bottom: 15px;
    text-shadow: 0 4px 20px rgba(0,0,0,0.8);
    line-height: 1.1;
}

.cinematic-btn {
    padding: 14px 28px;
    border-radius: 8px;
    font-size: 1.1rem;
    font-weight: 700;
    cursor: pointer;
    display: flex;
    align-items: center;
    gap: 10px;
    transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
    border: none;
    color: white;
}

.cinematic-btn.play-trailer-btn {
    background: white;
    color: black;
}
.cinematic-btn.play-trailer-btn:hover {
    background: rgba(255,255,255,0.8);
    transform: scale(1.05);
}
.cinematic-btn.glass:hover {
    background: rgba(255,255,255,0.15);
    transform: scale(1.05);
}
.cinematic-btn.glass-purple:hover {
    background: rgba(168, 85, 247, 0.3);
    transform: scale(1.05);
    box-shadow: 0 0 20px rgba(168, 85, 247, 0.4);
}

.glass-nav {
    background: rgba(0,0,0,0.3);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255,255,255,0.1);
    color: white;
    width: 50px;
    height: 50px;
    border-radius: 50%;
    cursor: pointer;
    position: absolute;
    top: 50%;
    transform: translateY(-50%);
    z-index: 10;
    transition: all 0.3s;
    font-size: 1.2rem;
}
.glass-nav:hover {
    background: rgba(168, 85, 247, 0.8);
    transform: translateY(-50%) scale(1.1);
}
.glass-nav.prev-btn { left: 20px; }
.glass-nav.next-btn { right: 20px; }

.cinematic-dots {
    position: absolute;
    bottom: 30px;
    right: 50px;
    display: flex;
    gap: 10px;
}

/* Trailer iframe container for auto-play on hover */
.movie-card-video-bg {
    position: absolute;
    top: 0; left: 0; right: 0; bottom: 0;
    z-index: 1;
    opacity: 0;
    transition: opacity 0.5s ease;
    pointer-events: none;
    overflow: hidden;
}
.movie-card:hover .movie-card-video-bg {
    opacity: 1;
}
.movie-card-video-bg iframe {
    width: 150%;
    height: 150%;
    top: -25%;
    left: -25%;
    position: absolute;
    pointer-events: none;
}
.movie-card:hover .movie-poster {
    opacity: 0;
    transition: opacity 0.5s ease 0.5s; /* delay hide poster */
}

/* Category Rows (Netflix style) */
.category-row-section {
    margin-bottom: 40px;
}
.category-row-section h2 {
    font-size: 1.5rem;
    font-weight: 700;
    margin-bottom: 15px;
    display: flex;
    align-items: center;
    gap: 10px;
}
.category-row-section .movies-grid {
    display: flex;
    overflow-x: auto;
    scroll-behavior: smooth;
    gap: 20px;
    padding-bottom: 20px;
    /* Hide scrollbar */
    -ms-overflow-style: none;
    scrollbar-width: none;
}
.category-row-section .movies-grid::-webkit-scrollbar {
    display: none;
}
.category-row-section .movie-card {
    min-width: 200px;
    width: 200px;
    flex-shrink: 0;
}

'''

if "CINEMATIC & GLASSMORPHISM UPGRADE" not in css:
    css += cinematic_css

# Also update the top-nav to sit over the cinematic hero
css = css.replace('.top-nav {\n    display: flex;', '.top-nav {\n    display: flex;\n    position: relative;\n    z-index: 100;')

with open('static/style.css', 'w', encoding='utf-8') as f:
    f.write(css)

print("UI Upgrade Python script completed.")
