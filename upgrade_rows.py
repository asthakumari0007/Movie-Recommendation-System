import re

# 1. Update index.html
with open('templates/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# We will find the Trending Movies section and append more rows after it.
trending_section = r'(<section class="recommendations-section" id="trendingSection">.*?</section>)'
new_rows = '''\\1

            <!-- Anime Row -->
            <section class="recommendations-section category-row-section" id="animeSection">
                <div class="section-header">
                    <h2><i class="fa-solid fa-bolt" style="color: #eab308;"></i> Anime Masterpieces</h2>
                    <button class="view-all">View All <i class="fa-solid fa-chevron-right"></i></button>
                </div>
                <div class="slider-container">
                    <button class="scroll-btn left"><i class="fa-solid fa-chevron-left"></i></button>
                    <div class="movies-grid horizontal-scroll" id="animeGrid"></div>
                    <button class="scroll-btn right"><i class="fa-solid fa-chevron-right"></i></button>
                </div>
            </section>

            <!-- Horror Row -->
            <section class="recommendations-section category-row-section" id="horrorSection">
                <div class="section-header">
                    <h2><i class="fa-solid fa-ghost" style="color: #ef4444;"></i> Horror Picks</h2>
                    <button class="view-all">View All <i class="fa-solid fa-chevron-right"></i></button>
                </div>
                <div class="slider-container">
                    <button class="scroll-btn left"><i class="fa-solid fa-chevron-left"></i></button>
                    <div class="movies-grid horizontal-scroll" id="horrorGrid"></div>
                    <button class="scroll-btn right"><i class="fa-solid fa-chevron-right"></i></button>
                </div>
            </section>
            
            <!-- Top Rated Row -->
            <section class="recommendations-section category-row-section" id="topRatedSection">
                <div class="section-header">
                    <h2><i class="fa-solid fa-star" style="color: #fbbf24;"></i> Top Rated Sci-Fi & Action</h2>
                    <button class="view-all">View All <i class="fa-solid fa-chevron-right"></i></button>
                </div>
                <div class="slider-container">
                    <button class="scroll-btn left"><i class="fa-solid fa-chevron-left"></i></button>
                    <div class="movies-grid horizontal-scroll" id="topRatedGrid"></div>
                    <button class="scroll-btn right"><i class="fa-solid fa-chevron-right"></i></button>
                </div>
            </section>
'''

html = re.sub(trending_section, new_rows, html, flags=re.DOTALL)

with open('templates/index.html', 'w', encoding='utf-8') as f:
    f.write(html)

# 2. Update script.js
with open('static/script.js', 'r', encoding='utf-8') as f:
    js = f.read()

# Add trailer iframe to renderTrendingMovies
trailer_bg = '''
                    <div class="movie-card-video-bg">
                        <iframe src="https://www.youtube.com/embed/${movie.trailer_key}?autoplay=1&mute=1&controls=0&loop=1&playlist=${movie.trailer_key}" allow="autoplay" allowfullscreen></iframe>
                    </div>
'''
# I need to insert it inside the poster-wrapper if trailer_key exists
js_replace = r'<img src="\${movie.poster}"'
js_new = '''${movie.trailer_key ? `
                    <div class="movie-card-video-bg">
                        <iframe src="https://www.youtube.com/embed/${movie.trailer_key}?autoplay=1&mute=1&controls=0&loop=1&playlist=${movie.trailer_key}" allow="autoplay" allowfullscreen></iframe>
                    </div>` : ''}
                    <img src="${movie.poster}"'''

js = re.sub(js_replace, js_new, js)

# Add logic to populate new rows
new_rows_logic = '''
    // Call on start
    loadTrendingMovies();

    // Populate Netflix Style Rows from local DB
    const animeGrid = document.getElementById('animeGrid');
    const horrorGrid = document.getElementById('horrorGrid');
    const topRatedGrid = document.getElementById('topRatedGrid');

    if (animeGrid && fullMoviesDB['Anime']) {
        renderTrendingMovies(fullMoviesDB['Anime'], animeGrid);
    }
    if (horrorGrid && fullMoviesDB['Horror']) {
        renderTrendingMovies(fullMoviesDB['Horror'], horrorGrid);
    }
    if (topRatedGrid && fullMoviesDB['SciFi'] && fullMoviesDB['Action']) {
        const topRated = [...fullMoviesDB['SciFi'], ...fullMoviesDB['Action']].sort((a, b) => b.rating - a.rating).slice(0, 10);
        renderTrendingMovies(topRated, topRatedGrid);
    }
'''

js = js.replace('// Call on start\n    loadTrendingMovies();', new_rows_logic)

with open('static/script.js', 'w', encoding='utf-8') as f:
    f.write(js)

print("Rows Upgrade script completed.")
