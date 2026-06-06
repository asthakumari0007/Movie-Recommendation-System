document.addEventListener('DOMContentLoaded', () => {

    // ============================================================
    //  ELEMENT REFERENCES
    // ============================================================
    const moviesGrid         = document.getElementById('moviesGrid');
    const loadingIndicator   = document.getElementById('loadingIndicator');
    const mainSectionTitle   = document.getElementById('mainSectionTitle');
    const movieSearch        = document.getElementById('movieSearch');
    const topMovieSearch     = document.getElementById('topMovieSearch');
    const recommendBtn       = document.getElementById('recommendBtn');
    const surpriseMeBtn      = document.getElementById('surpriseMeBtn');

    // Auth
    const loginBtn           = document.getElementById('loginBtn');
    const authModal          = document.getElementById('authModal');
    const closeAuthModal     = document.getElementById('closeAuthModal');
    const loginTab           = document.getElementById('loginTab');
    const signupTab          = document.getElementById('signupTab');
    const loginForm          = document.getElementById('loginForm');
    const signupForm         = document.getElementById('signupForm');
    const loginError         = document.getElementById('loginError');
    const signupError        = document.getElementById('signupError');

    // Details modal
    const detailsModal       = document.getElementById('detailsModal');
    const closeDetailsModal  = document.getElementById('closeDetailsModal');

    // Dropdowns
    const bellBtn            = document.getElementById('bellBtn');
    const notifDropdown      = document.getElementById('notificationDropdown');
    const profileBtn         = document.getElementById('profileBtn');
    const profileDropdown    = document.getElementById('profileDropdown');

    // Profile upload
    const profileUploadInput = document.getElementById('profileUploadInput');

    window.playTrailer = function(url, e) {
        if (e) {
            e.preventDefault();
            e.stopPropagation();
        }
        if (!url) return;
        
        let videoId = '';
        if (url.includes('youtube.com/watch?v=')) {
            videoId = url.split('v=')[1].split('&')[0];
        } else if (url.includes('youtu.be/')) {
            videoId = url.split('youtu.be/')[1].split('?')[0];
        } else {
            window.open(url, '_blank');
            return;
        }

        const videoModal = document.getElementById('videoModal');
        const videoIframe = document.getElementById('videoIframe');
        const fallbackLink = document.getElementById('fallbackYoutubeLink');
        if (videoModal && videoIframe) {
            videoIframe.src = `https://www.youtube.com/embed/${videoId}?autoplay=1`;
            if (fallbackLink) fallbackLink.href = url;
            videoModal.classList.add('show');
        }
    };
    
    const videoModal = document.getElementById('videoModal');
    const closeVideoModal = document.getElementById('closeVideoModal');
    if (closeVideoModal) {
        closeVideoModal.addEventListener('click', () => {
            if (videoModal) videoModal.classList.remove('show');
            const videoIframe = document.getElementById('videoIframe');
            if (videoIframe) videoIframe.src = '';
        });
    }

    // ============================================================
    //  INITIAL LOAD
    // ============================================================
    fetchPopularMovies();

    // ============================================================
    //  SEARCH — main search bar
    // ============================================================
    if (recommendBtn) {
        recommendBtn.addEventListener('click', () => {
            const q = movieSearch ? movieSearch.value.trim() : '';
            if (q) fetchRecommendations(q);
        });
    }
    if (movieSearch) {
        movieSearch.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                const q = movieSearch.value.trim();
                if (q) fetchRecommendations(q);
            }
        });
    }
    // Top header search
    if (topMovieSearch) {
        topMovieSearch.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                const q = topMovieSearch.value.trim();
                if (q) fetchRecommendations(q);
            }
        });
        topMovieSearch.addEventListener('input', (e) => {
            const q = topMovieSearch.value.trim().toLowerCase();
            if (movieSearch) movieSearch.value = q; // keep in sync
            
            // Live client-side filtering
            const cards = document.querySelectorAll('.movie-grid .movie-card');
            cards.forEach(card => {
                const titleElement = card.querySelector('.movie-title');
                if (titleElement) {
                    const title = titleElement.innerText.toLowerCase();
                    if (title.includes(q)) {
                        card.style.display = 'flex';
                    } else {
                        card.style.display = 'none';
                    }
                }
            });
        });
    }

    // Hamburger Menu Toggle
    const hamburgerBtn = document.getElementById('hamburgerBtn');
    const sidebar = document.querySelector('.sidebar');
    if (hamburgerBtn && sidebar) {
        hamburgerBtn.addEventListener('click', () => {
            sidebar.classList.toggle('active');
        });
    }

    // ============================================================
    //  MOOD DATABASE — Curated movies per mood
    // ============================================================
    const MOOD_MOVIES = {
        'Happy': {
            emoji: '😊',
            color: '#f59e0b',
            featured: {
                title: 'Inside Out 2',
                poster: 'https://m.media-amazon.com/images/M/MV5BYWY3MDE2Y2UtOTE3Zi00MGUzLTg2MTItZjE1ZWVkMGVlODRmXkEyXkFqcGc@._V1_SX300.jpg',
                rating: 7.9,
                year: '2024',
                overview: 'Riley is now a teenager. When Anxiety suddenly shows up, Joy and the other emotions must work together to face this tricky new addition — and discover what it truly means to feel at home in your own emotions.',
                trailer: 'https://www.youtube.com/watch?v=LEjhY15eCx0',
                genre: 'Animation • Family • Comedy'
            },
            more: [
                { title: 'The Secret Life of Pets', poster: 'https://m.media-amazon.com/images/M/MV5BMjIzMzA1OTkzNV5BMl5BanBnXkFtZTgwODE3MjM4NzE@._V1_SX300.jpg', rating: 6.5, year: '2016', overview: 'Hilarious animated comedy about pets living their secret lives.', trailer: 'https://www.youtube.com/watch?v=8ybfMH-7KME' },
                { title: 'Sing', poster: 'https://m.media-amazon.com/images/M/MV5BMTYzODYzODU2Ml5BMl5BanBnXkFtZTgwNTc1MTA2NzE@._V1_SX300.jpg', rating: 7.1, year: '2016', overview: 'A koala named Buster Moon hosts a singing competition to save his theater.', trailer: 'https://www.youtube.com/watch?v=YG8WH9yreSs' },
                { title: 'Paddington 2', poster: 'https://m.media-amazon.com/images/M/MV5BNTk1YzlhMTUtZmU5MC00NmRmLTlkZjItYzQ0NTY4Y2NiNzc4XkEyXkFqcGc@._V1_SX300.jpg', rating: 7.8, year: '2017', overview: 'Paddington is accused of a crime he did not commit.', trailer: 'https://www.youtube.com/watch?v=4BNAV2t2RjY' },
                { title: 'Zootopia', poster: 'https://m.media-amazon.com/images/M/MV5BOTMyMjEyNzIzMV5BMl5BanBnXkFtZTgwNzIyNjU0NzE@._V1_SX300.jpg', rating: 8.0, year: '2016', overview: 'A rookie bunny cop and a hustling fox solve a mystery together.', trailer: 'https://www.youtube.com/watch?v=jWM0ct-OLsM' }
            ]
        },
        'Romantic': {
            emoji: '😍',
            color: '#ec4899',
            featured: {
                title: 'The Notebook',
                poster: 'https://m.media-amazon.com/images/M/MV5BZjE0ZjgzMzYtMTAxYi00NGMzLThmZDktNzFlMzA2MWRmYWQ0XkEyXkFqcGc@._V1_QL75_UX380_CR0,4,380,562_.jpg',
                rating: 7.8,
                year: '2004',
                overview: 'A poor yet passionate young man falls in love with a rich young woman, giving her a sense of freedom. But they soon get separated because of their social differences.',
                trailer: 'https://www.youtube.com/watch?v=YR-ylBPdumQ',
                genre: 'Romance • Drama'
            },
            more: [
                { title: 'La La Land', poster: 'https://m.media-amazon.com/images/M/MV5BMzUzNDM2NzM2MV5BMl5BanBnXkFtZTgwNTM3NTg4OTE@._V1_QL75_UX380_CR0,0,380,562_.jpg', rating: 8.0, year: '2016', overview: 'A jazz pianist and an actress fall in love while pursuing their dreams in L.A.', trailer: 'https://www.youtube.com/watch?v=0pdqf4P9MB8' },
                { title: 'Pride & Prejudice', poster: 'https://m.media-amazon.com/images/M/MV5BMTA1NDQ3NTcyOTNeQTJeQWpwZ15BbWU3MDA0MzA4MzE@._V1_SX300.jpg', rating: 7.8, year: '2005', overview: 'Sparks fly when spirited Elizabeth Bennet meets single, rich Mr. Darcy.', trailer: 'https://www.youtube.com/watch?v=1bwFAPN9pMI' },
                { title: 'Crazy Rich Asians', poster: 'https://m.media-amazon.com/images/M/MV5BMTYxNDMyOTAxN15BMl5BanBnXkFtZTgwMDg1ODYzNTM@._V1_SX300.jpg', rating: 7.0, year: '2018', overview: 'A Chinese-American woman joins her boyfriend on a trip to his friends wedding in Singapore and gets caught up in the cross-hairs of his disapproving mother.', trailer: 'https://www.youtube.com/watch?v=GpSAMPkKUkI' },
                { title: 'Titanic', poster: 'https://m.media-amazon.com/images/M/MV5BYzYyN2FiZmUtYWYzMy00MzViLWJkZTMtOGY1ZjgzNWMwN2YxXkEyXkFqcGc@._V1_QL75_UX380_CR0,2,380,562_.jpg', rating: 7.9, year: '1997', overview: 'A seventeen-year-old aristocrat falls in love with a kind but poor artist aboard the luxurious Titanic.', trailer: 'https://www.youtube.com/watch?v=kVrqfYjkTdQ' }
            ]
        },
        'Thriller': {
            emoji: '😱',
            color: '#8b5cf6',
            featured: {
                title: 'Inception',
                poster: 'https://m.media-amazon.com/images/M/MV5BMjAxMzY3NjcxNF5BMl5BanBnXkFtZTcwNTI5OTM0Mw@@._V1_QL75_UX380_CR0,0,380,562_.jpg',
                rating: 8.8,
                year: '2010',
                overview: 'A thief who steals corporate secrets through the use of dream-sharing technology is given the inverse task of planting an idea into the mind of a C.E.O.',
                trailer: 'https://www.youtube.com/watch?v=YoHD9XEInc0',
                genre: 'Thriller • Sci-Fi • Action'
            },
            more: [
                { title: 'Se7en', poster: 'https://m.media-amazon.com/images/M/MV5BNTU5MTFlYmItMGI4Ni00OTJkLTlmZTUtNzcyNzcxM2Y4MWI0XkEyXkFqcGdeQXVyNzg5OTk2OA@@._V1_SX300.jpg', rating: 8.6, year: '1995', overview: 'Two detectives hunt a serial killer who uses the seven deadly sins as motives.', trailer: 'https://www.youtube.com/watch?v=znmZoVkCjpI' },
                { title: 'Gone Girl', poster: 'https://m.media-amazon.com/images/M/MV5BMTk0MDQ3MzAzOV5BMl5BanBnXkFtZTgwNzU1NzE3MjE@._V1_SX500.jpg', rating: 8.1, year: '2014', overview: "With his wife's disappearance a hot topic on the news, a man sees others are watching him more and more closely.", trailer: 'https://www.youtube.com/watch?v=2-UuKKtRFak' },
                { title: 'Parasite', poster: 'https://m.media-amazon.com/images/M/MV5BYjk1Y2U4MjQtY2ZiNS00OWQyLWI3MmYtZWUwNmRjYWRiNWNhXkEyXkFqcGc@._V1_SX300.jpg', rating: 8.5, year: '2019', overview: 'Greed and class discrimination threaten the symbiotic relationship between the wealthy Parks and the destitute Kims.', trailer: 'https://www.youtube.com/watch?v=5xH0HfJHsaY' },
                { title: 'Shutter Island', poster: 'https://m.media-amazon.com/images/M/MV5BYzhiNDkyNzktNTZmYS00ZTBkLTk2MDAtM2U0YjU1MzgxZjgzXkEyXkFqcGdeQXVyMTMxODk2OTU@._V1_SX500.jpg', rating: 8.1, year: '2010', overview: 'In 1954, a U.S. Marshal investigates the disappearance of a murderer who escaped from a hospital.', trailer: 'https://www.youtube.com/watch?v=5iaYLCiq5RM' }
            ]
        },
        'Action': {
            emoji: '🔥',
            color: '#ef4444',
            featured: {
                title: 'John Wick',
                poster: 'https://m.media-amazon.com/images/M/MV5BMTU2NjA1ODgzMF5BMl5BanBnXkFtZTgwMTM2MTI4MjE@._V1_SX300.jpg',
                rating: 7.4,
                year: '2014',
                overview: 'An ex-hit-man comes out of retirement to track down the gangsters that took everything from him. With New York City as his bullet-riddled playground, John Wick (Keanu Reeves) is a fresh and stylized take on action films.',
                trailer: 'https://www.youtube.com/watch?v=2AUmvWm5ZDQ',
                genre: 'Action • Thriller'
            },
            more: [
                { title: 'Mad Max: Fury Road', poster: 'https://m.media-amazon.com/images/M/MV5BZDRkODJhOTgtOTc1OC00NTgzLTk4NjItNDgxZDY4YjlmNDY2XkEyXkFqcGc@._V1_SX300.jpg', rating: 8.1, year: '2015', overview: 'A woman rebels against a tyrannical ruler in postapocalyptic Australia.', trailer: 'https://www.youtube.com/watch?v=hEJnMQG9ev8' },
                { title: 'The Dark Knight', poster: 'https://m.media-amazon.com/images/M/MV5BMTMxNTMwODM0NF5BMl5BanBnXkFtZTcwODAyMTk2Mw@@._V1_QL75_UX380_CR0,0,380,562_.jpg', rating: 9.0, year: '2008', overview: 'When the menace known as the Joker wreaks havoc and chaos on the people of Gotham, Batman must accept one of the greatest tests.', trailer: 'https://www.youtube.com/watch?v=EXeTwQWrcwY' },
                { title: 'Top Gun: Maverick', poster: 'https://m.media-amazon.com/images/M/MV5BMDBkZDNjMWEtOTdmMi00NmExLTg5MmMtNTFlYTJlNWY5YTdmXkEyXkFqcGc@._V1_QL75_UX380_CR0,0,380,562_.jpg', rating: 8.3, year: '2022', overview: 'After thirty years, Maverick is still pushing the envelope as a top naval aviator.', trailer: 'https://www.youtube.com/watch?v=qSqVVswa420' },
                { title: 'Mission: Impossible', poster: 'https://m.media-amazon.com/images/M/MV5BMTY4MTUxMjQ5OV5BMl5BanBnXkFtZTcwNTUyMzg5Ng@@._V1_QL75_UX380_CR0,0,380,562_.jpg', rating: 7.1, year: '1996', overview: 'An American agent, under false suspicion of disloyalty, must discover and expose the real spy.', trailer: 'https://www.youtube.com/watch?v=8hGDVuh-yVo' }
            ]
        },
        'Horror': {
            emoji: '👻',
            color: '#1e1b4b',
            featured: {
                title: 'The Conjuring',
                poster: 'https://m.media-amazon.com/images/M/MV5BMTM3NjA1NDMyMV5BMl5BanBnXkFtZTcwMDQzNDMzOQ@@._V1_QL75_UX380_CR0,0,380,562_.jpg',
                rating: 7.5,
                year: '2013',
                overview: 'Paranormal investigators Ed and Lorraine Warren work to help a family terrorized by a dark presence in their farmhouse. Forced to confront a powerful entity, the Warrens find themselves caught in the most horrifying case of their lives.',
                trailer: 'https://www.youtube.com/watch?v=k10ETZ41q5o',
                genre: 'Horror • Thriller'
            },
            more: [
                { title: 'Get Out', poster: 'https://m.media-amazon.com/images/M/MV5BMjUxMDQwNjcyNl5BMl5BanBnXkFtZTgwNzcwMzc0MTI@._V1_QL75_UX380_CR0,0,380,562_.jpg', rating: 7.7, year: '2017', overview: "A young African-American visits his white girlfriend's parents for the weekend.", trailer: 'https://www.youtube.com/watch?v=DzfpyUB60YY' },
                { title: 'A Quiet Place', poster: 'https://m.media-amazon.com/images/M/MV5BMjI0MDMzNTQ0M15BMl5BanBnXkFtZTgwMTM5NzM3NDM@._V1_SX300.jpg', rating: 7.5, year: '2018', overview: 'A family struggles to survive in a post-apocalyptic world inhabited by blind monsters.', trailer: 'https://www.youtube.com/watch?v=WR7cc5t7tv8' },
                { title: 'Hereditary', poster: 'https://m.media-amazon.com/images/M/MV5BNTEyZGQwODctYWJjZi00NjFmLTg3YmEtMzlhNjljOGZhMWMyXkEyXkFqcGc@._V1_QL75_UX380_CR0,0,380,562_.jpg', rating: 7.3, year: '2018', overview: 'A grieving family is haunted by tragic and disturbing occurrences.', trailer: 'https://www.youtube.com/watch?v=V6wWKNij_1M' },
                { title: 'It', poster: 'https://m.media-amazon.com/images/M/MV5BZGZmOTZjNzUtOTE4OS00OGM3LWJiNGEtZjk4Yzg2M2Q1YzYxXkEyXkFqcGc@._V1_QL75_UX380_CR0,4,380,562_.jpg', rating: 7.3, year: '2017', overview: 'A group of bullied kids band together when a shapeshifting monster emerges from the sewer.', trailer: 'https://www.youtube.com/watch?v=FnCdOQsX5kc' }
            ]
        },
        'Sad': {
            emoji: '😢',
            color: '#3b82f6',
            featured: {
                title: "Hachi: A Dog's Tale",
                poster: 'https://image.tmdb.org/t/p/w500/4VKAnRxOvMXSvMHYa6p7CsTMJBm.jpg',
                rating: 8.1,
                year: '2009',
                overview: "A college professor's bond with the abandoned dog he takes in is so strong that the dog continues to sit at the train station every day after his master's death, waiting for him to return.",
                trailer: 'https://www.youtube.com/watch?v=GV0BkDZIJWU',
                genre: 'Drama • Family'
            },
            more: [
                { title: 'Schindler\'s List', poster: 'https://image.tmdb.org/t/p/w500/sF1U4EUQS8YHUYjNl3pMGNIQyr0.jpg', rating: 9.0, year: '1993', overview: 'In German-occupied Poland during World War II, Oskar Schindler gradually becomes concerned for his Jewish workforce.', trailer: 'https://www.youtube.com/watch?v=mxphAlJID9U' },
                { title: 'The Green Mile', poster: 'https://m.media-amazon.com/images/M/MV5BMTUxMzQyNjA5MF5BMl5BanBnXkFtZTYwOTU2NTY3._V1_QL75_UX380_CR0,0,380,562_.jpg', rating: 8.6, year: '1999', overview: 'A supernatural tale set on death row in a Southern prison.', trailer: 'https://www.youtube.com/watch?v=ctVPnCLOBLg' },
                { title: 'The Pursuit of Happyness', poster: 'https://m.media-amazon.com/images/M/MV5BMTQ5NjQ0NDI3NF5BMl5BanBnXkFtZTcwNDI0MjEzMw@@._V1_SX300.jpg', rating: 8.0, year: '2006', overview: 'A struggling salesman takes custody of his son as he tries to make it as a stockbroker.', trailer: 'https://www.youtube.com/watch?v=89Kq8SDyvfg' },
                { title: 'Coco', poster: 'https://m.media-amazon.com/images/M/MV5BMDIyM2E2NTAtMzlhNy00ZGUxLWI1NjgtZDY5MzhiMDc5NGU3XkEyXkFqcGc@._V1_QL75_UY562_CR7,0,380,562_.jpg', rating: 8.4, year: '2017', overview: "A young boy accidentally travels to the Land of the Dead and seeks the help of his deceased musician great-great-grandfather.", trailer: 'https://www.youtube.com/watch?v=Ga6RYejo6Hk' }
            ]
        },
        'Chill': {
            emoji: '🌙',
            color: '#10b981',
            featured: {
                title: 'The Secret Life of Walter Mitty',
                poster: 'https://m.media-amazon.com/images/M/MV5BODYwNDYxNDk1Nl5BMl5BanBnXkFtZTgwOTAwMTk2MDE@._V1_SX300.jpg',
                rating: 7.3,
                year: '2013',
                overview: 'A timid magazine photo manager who lives in his daydreams must find a lost photograph to save his job and finally start to live life to the fullest.',
                trailer: 'https://www.youtube.com/watch?v=7mSuA0kNs6Q',
                genre: 'Adventure • Comedy • Drama'
            },
            more: [
                { title: 'Chef', poster: 'https://m.media-amazon.com/images/M/MV5BODkyNTI4YjUtNjEyNC00NWQ5LTk4M2YtM2Q3NjBiYmJmMGUyXkEyXkFqcGc@._V1_SX300.jpg', rating: 7.3, year: '2014', overview: 'A chef leaves a restaurant to start a food truck and reconnects with his family.', trailer: 'https://www.youtube.com/watch?v=6Kh3GHRl0dg' },
                { title: 'Julie & Julia', poster: 'https://m.media-amazon.com/images/M/MV5BMzA4NjA2NjI2NV5BMl5BanBnXkFtZTcwOTEzNzI2Mg@@._V1_SX300.jpg', rating: 7.0, year: '2009', overview: "Two parallel stories of two women who find cooking as their calling.", trailer: 'https://www.youtube.com/watch?v=IBX6qHBtPZI' },
                { title: 'The Grand Budapest Hotel', poster: 'https://m.media-amazon.com/images/M/MV5BMzM5NjUxOTEyMl5BMl5BanBnXkFtZTgwNjEyMDM0MDE@._V1_QL75_UX380_CR0,0,380,562_.jpg', rating: 8.1, year: '2014', overview: 'The adventures of Gustave H, a legendary concierge at a famous European hotel.', trailer: 'https://www.youtube.com/watch?v=1Fg5iWmQjwk' },
                { title: 'Midnight in Paris', poster: 'https://m.media-amazon.com/images/M/MV5BMTM4NjY1MDQwMl5BMl5BanBnXkFtZTcwNTI3Njg3NA@@._V1_SX300.jpg', rating: 7.7, year: '2011', overview: 'A nostalgic screenwriter finds himself transported to 1920s Paris while on a trip there with his fiancée.', trailer: 'https://www.youtube.com/watch?v=lyVsKRJP9A0' }
            ]
        },
        'Sci-Fi': {
            emoji: '🚀',
            color: '#6366f1',
            featured: {
                title: 'Interstellar',
                poster: 'https://m.media-amazon.com/images/M/MV5BYzdjMDAxZGItMjI2My00ODA1LTlkNzItOWFjMDU5ZDJlYWY3XkEyXkFqcGc@._V1_QL75_UX380_CR0,0,380,562_.jpg',
                rating: 8.7,
                year: '2014',
                overview: "A team of explorers travel through a wormhole in space in an attempt to ensure humanity's survival. When Earth becomes uninhabitable, one farmer and former NASA pilot embarks on a mission of a lifetime.",
                trailer: 'https://www.youtube.com/watch?v=zSWdZVtXT7E',
                genre: 'Sci-Fi • Drama • Adventure'
            },
            more: [
                { title: 'Dune: Part Two', poster: 'https://m.media-amazon.com/images/M/MV5BNTc0YmQxMjEtODI5MC00NjFiLTlkMWUtOGQ5NjFmYWUyZGJhXkEyXkFqcGc@._V1_QL75_UX380_CR0,0,380,562_.jpg', rating: 8.5, year: '2024', overview: 'Paul Atreides unites with Chani and the Fremen while on a warpath of revenge against the conspirators.', trailer: 'https://www.youtube.com/watch?v=Way9Dexny3w' },
                { title: 'The Matrix', poster: 'https://m.media-amazon.com/images/M/MV5BN2NmN2VhMTQtMDNiOS00NDlhLTliMjgtODE2ZTY0ODQyNDRhXkEyXkFqcGc@._V1_QL75_UX380_CR0,4,380,562_.jpg', rating: 8.7, year: '1999', overview: 'A computer hacker learns from mysterious rebels about the true nature of his reality.', trailer: 'https://www.youtube.com/watch?v=vKQi3bBA1y8' },
                { title: 'Arrival', poster: 'https://m.media-amazon.com/images/M/MV5BMTExMzU0ODcxNDheQTJeQWpwZ15BbWU4MDE1OTI4MzAy._V1_SX300.jpg', rating: 7.9, year: '2016', overview: 'A linguist works with the military to communicate with alien lifeforms after twelve mysterious spacecraft appear around the world.', trailer: 'https://www.youtube.com/watch?v=tFMo3UJ4B4g' },
                { title: 'Blade Runner 2049', poster: 'https://m.media-amazon.com/images/M/MV5BNzA1Njg4NzYxOV5BMl5BanBnXkFtZTgwODk5NjU3MzI@._V1_QL75_UX380_CR0,0,380,562_.jpg', rating: 8.0, year: '2017', overview: 'A young blade runner discovers a long-buried secret that has the potential to plunge what remains of society into chaos.', trailer: 'https://www.youtube.com/watch?v=haAVnfOHgKU' }
            ]
        },
        'Anime': {
            emoji: '🌸',
            color: '#f472b6',
            featured: {
                title: 'Your Name',
                poster: 'https://m.media-amazon.com/images/M/MV5BYzY1OWZiN2YtMWU3My00M2YyLWI1M2EtNTljMTMwMzM5NDQ0XkEyXkFqcGc@._V1_SX300.jpg',
                rating: 8.4,
                year: '2016',
                overview: 'Two strangers find themselves linked in a bizarre way. When a connection forms, will distance be the only thing to keep them apart?',
                trailer: 'https://www.youtube.com/watch?v=xU47nhruN-Q',
                genre: 'Anime • Romance • Fantasy'
            },
            more: [
                { title: 'Spirited Away', poster: 'https://m.media-amazon.com/images/M/MV5BNTEyNmEwOWUtYzkyOC00ZTQ4LTllZmUtMjk0Y2YwOGUzYjRiXkEyXkFqcGc@._V1_QL75_UX380_CR0,0,380,562_.jpg', rating: 8.6, year: '2001', overview: "During her family's move to the suburbs, a sullen 10-year-old girl wanders into a world ruled by gods, witches, and spirits.", trailer: 'https://www.youtube.com/watch?v=ByXuk9QqQkk' },
                { title: 'My Neighbor Totoro', poster: 'https://m.media-amazon.com/images/M/MV5BYWM3MDE3YjEtMzIzZC00ODE5LTgxNTItNmUyMTBkM2M2NmNiXkEyXkFqcGc@._V1_SX300.jpg', rating: 8.2, year: '1988', overview: "Two young girls move to the country with their father and discover magical creatures in the forest.", trailer: 'https://www.youtube.com/watch?v=92a7Hj0ijLs' },
                { title: 'Demon Slayer: Mugen Train', poster: 'https://image.tmdb.org/t/p/w500/h8Rb9gBr48ODIwYUttZNYeMWeUU.jpg', rating: 8.2, year: '2020', overview: 'Tanjiro and friends join the Flame Hashira on a train to destroy a demon that has been terrorizing the people.', trailer: 'https://www.youtube.com/watch?v=P2-3NVXMRP8' },
                { title: 'Princess Mononoke', poster: 'https://m.media-amazon.com/images/M/MV5BNjAzODViNGEtMjBkYi00N2U5LWJjNjAtY2U0MGJhZTEwOTU0XkEyXkFqcGc@._V1_SX300.jpg', rating: 8.4, year: '1997', overview: 'A prince becomes embroiled in a struggle between forest gods and the humans who consume the forest resources.', trailer: 'https://www.youtube.com/watch?v=4OiMa04TXhU' }
            ]
        }
    };

    // ============================================================
    //  MOOD BUTTONS — Show curated movie cards instantly
    // ============================================================
    document.querySelectorAll('.mood-btn').forEach(btn => {
        btn.addEventListener('click', () => {
            const mood = btn.dataset.mood;
            const moodData = MOOD_MOVIES[mood];

            // Highlight active mood btn
            document.querySelectorAll('.mood-btn').forEach(b => b.classList.remove('mood-active'));
            btn.classList.add('mood-active');

            if (moodData) {
                renderMoodMovies(mood, moodData);
            } else {
                // Fallback for moods not in database — text search
                if (movieSearch) movieSearch.value = mood;
                fetchRecommendations(mood);
            }
        });
    });

    function renderMoodMovies(mood, data) {
        const { emoji, color, featured, more } = data;
        if (mainSectionTitle) {
            mainSectionTitle.style.display = 'block';
            mainSectionTitle.innerHTML = `<span style="color:${color}">${emoji}</span> ${mood} Mood — Top Picks For You`;
            mainSectionTitle.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
        if (loadingIndicator) loadingIndicator.style.display = 'none';
        if (!moviesGrid) return;

        // Build featured hero card + more cards
        const allMovies = [featured, ...more];
        moviesGrid.innerHTML = '';

        // Featured big card
        const heroCard = document.createElement('div');
        heroCard.className = 'mood-hero-card';
        heroCard.style.cssText = `
            grid-column: 1 / -1;
            display: flex;
            gap: 25px;
            background: linear-gradient(135deg, rgba(${hexToRgb(color)},0.15), rgba(0,0,0,0.3));
            border: 1px solid rgba(${hexToRgb(color)},0.4);
            border-radius: 20px;
            padding: 25px;
            margin-bottom: 10px;
            align-items: center;
        `;
        heroCard.innerHTML = `
            <img src="${featured.poster}" alt="${featured.title}"
                 style="width:160px;height:240px;object-fit:cover;border-radius:14px;flex-shrink:0;box-shadow:0 10px 30px rgba(0,0,0,0.5);"
                 onerror="this.src='https://placehold.co/160x240/0f0f14/a855f7?text=No+Poster'">
            <div style="flex:1;">
                <div style="display:inline-block;background:rgba(${hexToRgb(color)},0.3);color:${color};padding:4px 12px;border-radius:20px;font-size:12px;font-weight:700;margin-bottom:10px;border:1px solid rgba(${hexToRgb(color)},0.5)">
                    ${emoji} ${mood} Mood Pick
                </div>
                <h2 style="font-size:2rem;margin:0 0 8px;font-family:'Outfit',sans-serif;">${featured.title}</h2>
                <div style="display:flex;gap:15px;align-items:center;margin-bottom:12px;flex-wrap:wrap;">
                    <span style="color:gold;font-size:14px;"><i class="fa-solid fa-star"></i> ${featured.rating}/10</span>
                    <span style="color:#a1a1aa;font-size:14px;">${featured.year}</span>
                    <span style="background:rgba(255,255,255,0.1);padding:3px 10px;border-radius:10px;font-size:13px;">${featured.genre}</span>
                </div>
                <p style="color:#d4d4d8;font-size:14px;line-height:1.6;margin-bottom:20px;max-width:600px;">${featured.overview}</p>
                <div style="display:flex;gap:12px;flex-wrap:wrap;">
                    <button onclick="window.playTrailer('${featured.trailer}', event)"
                       style="display:inline-flex;align-items:center;gap:8px;background:${color};color:white;padding:10px 20px;border-radius:10px;font-weight:600;text-decoration:none;font-size:14px;transition:0.2s;border:none;cursor:pointer;"
                       onmouseover="this.style.opacity=0.85" onmouseout="this.style.opacity=1">
                        <i class="fa-solid fa-play"></i> Watch Trailer
                    </button>
                    <button onclick="addMoodMovieToWatchlist('${featured.title}','${featured.poster}',${featured.rating},'${featured.year}')"
                            style="display:inline-flex;align-items:center;gap:8px;background:rgba(255,255,255,0.08);color:white;padding:10px 20px;border-radius:10px;font-weight:600;border:1px solid rgba(255,255,255,0.2);font-size:14px;cursor:pointer;transition:0.2s;"
                            onmouseover="this.style.background='rgba(255,255,255,0.15)'" onmouseout="this.style.background='rgba(255,255,255,0.08)'">
                        <i class="fa-solid fa-plus"></i> Add to Watchlist
                    </button>
                </div>
            </div>
        `;
        moviesGrid.appendChild(heroCard);

        // More movie cards
        more.forEach(m => {
            const card = document.createElement('div');
            card.className = 'movie-card';
            card.innerHTML = `
                <img src="${m.poster}" alt="${m.title}" class="movie-poster" loading="lazy"
                     onerror="this.src='https://placehold.co/300x450/0f0f14/a855f7?text=${encodeURIComponent(m.title)}'">
                <div class="movie-info">
                    <div class="movie-title">${m.title}</div>
                    <div class="movie-meta">
                        <span class="rating"><i class="fa-solid fa-star"></i> ${m.rating}</span>
                        <span class="year">${m.year}</span>
                    </div>
                    <button onclick="window.playTrailer('${m.trailer}', event)"
                       style="display:inline-flex;align-items:center;gap:5px;background:${color};color:white;padding:8px 12px;border-radius:6px;font-size:12px;font-weight:600;text-decoration:none;margin-top:10px;border:none;cursor:pointer;width:100%;justify-content:center;transition:0.2s;"
                       onmouseover="this.style.opacity=0.85" onmouseout="this.style.opacity=1">
                        <i class="fa-solid fa-play"></i> Watch Trailer
                    </button>
                </div>`;
            card.addEventListener('click', () => openDetailsModal(m));
            moviesGrid.appendChild(card);
        });
    }

    // Helper — add mood movie to watchlist
    window.addMoodMovieToWatchlist = async (title, poster, rating, year) => {
        if (!window.IS_LOGGED_IN) { openAuthModal(); return; }
        const ok = await addToWatchlist({ title, poster, rating, year });
        if (ok) alert(`✅ "${title}" added to Watchlist!`);
    };

    // Helper — convert hex color to rgb string for rgba()
    function hexToRgb(hex) {
        const result = /^#?([a-f\d]{2})([a-f\d]{2})([a-f\d]{2})$/i.exec(hex);
        return result ? `${parseInt(result[1],16)},${parseInt(result[2],16)},${parseInt(result[3],16)}` : '157,78,221';
    }



    // ============================================================
    //  SURPRISE ME / POPULAR MOVIES BUTTON
    // ============================================================
    if (surpriseMeBtn) {
        surpriseMeBtn.addEventListener('click', fetchPopularMovies);
    }

    // Sidebar nav: Popular Movies link
    document.querySelectorAll('.nav-item').forEach(item => {
        item.addEventListener('click', (e) => {
            e.preventDefault();
            document.querySelectorAll('.nav-item').forEach(i => i.classList.remove('active'));
            item.classList.add('active');
            const text = item.textContent.trim().toLowerCase();
            if (text.includes('popular') || text.includes('home')) {
                fetchPopularMovies();
            } else if (text.includes('watchlist')) {
                fetchWatchlist();
            } else if (text.includes('about')) {
                document.querySelector('.about-section')?.scrollIntoView({ behavior: 'smooth' });
            }
        });
    });

    // ============================================================
    //  BELL / NOTIFICATION DROPDOWN
    // ============================================================
    if (bellBtn && notifDropdown) {
        bellBtn.addEventListener('click', (e) => {
            e.stopPropagation();
            notifDropdown.classList.toggle('active');
            if (profileDropdown) profileDropdown.classList.remove('active');
        });
    }

    // ============================================================
    //  PROFILE DROPDOWN
    // ============================================================
    if (profileBtn && profileDropdown) {
        profileBtn.addEventListener('click', (e) => {
            e.stopPropagation();
            profileDropdown.classList.toggle('active');
            if (notifDropdown) notifDropdown.classList.remove('active');
        });
    }

    // Close dropdowns on outside click
    document.addEventListener('click', (e) => {
        if (notifDropdown && !notifDropdown.contains(e.target) && bellBtn && !bellBtn.contains(e.target)) {
            notifDropdown.classList.remove('active');
        }
        if (profileDropdown && !profileDropdown.contains(e.target) && profileBtn && !profileBtn.contains(e.target)) {
            profileDropdown.classList.remove('active');
        }
    });

    // ============================================================
    //  PROFILE PICTURE UPLOAD
    // ============================================================
    if (profileUploadInput) {
        profileUploadInput.addEventListener('change', async (e) => {
            const file = e.target.files[0];
            if (!file) return;
            if (!window.IS_LOGGED_IN) {
                openAuthModal();
                return;
            }
            const formData = new FormData();
            formData.append('file', file);
            try {
                const res = await fetch('/api/upload_profile_pic', { method: 'POST', body: formData });
                const data = await res.json();
                if (res.ok) {
                    const pic = data.profile_pic;
                    const hdr = document.getElementById('headerProfilePic');
                    const drp = document.getElementById('dropdownProfilePic');
                    if (hdr) hdr.src = pic;
                    if (drp) drp.src = pic;
                    if (profileDropdown) profileDropdown.classList.remove('active');
                } else {
                    alert(data.error || 'Upload failed');
                }
            } catch (err) {
                alert('Upload error. Please try again.');
            }
        });
    }

    // ============================================================
    //  VOICE SEARCH
    // ============================================================
    const voiceBtn     = document.getElementById('voiceSearchBtn');
    const voiceListeningOverlay = document.getElementById('voiceListeningOverlay');
    const voiceLiveText = document.getElementById('voiceLiveText');
    
    if (voiceBtn && ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window)) {
        const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
        const recognition = new SR();
        recognition.continuous = false;
        recognition.interimResults = true; // For live typing effect
        recognition.lang = 'en-US';

        voiceBtn.addEventListener('click', () => {
            recognition.start();
            if (voiceListeningOverlay) {
                voiceListeningOverlay.style.display = 'flex';
                if (voiceLiveText) voiceLiveText.textContent = '...';
            }
        });
        
        recognition.onresult = (ev) => {
            let finalTranscript = '';
            let interimTranscript = '';
            for (let i = ev.resultIndex; i < ev.results.length; ++i) {
                if (ev.results[i].isFinal) {
                    finalTranscript += ev.results[i][0].transcript;
                } else {
                    interimTranscript += ev.results[i][0].transcript;
                }
            }
            if (voiceLiveText) {
                voiceLiveText.textContent = finalTranscript || interimTranscript;
            }
            
            if (finalTranscript) {
                setTimeout(() => {
                    if (voiceListeningOverlay) voiceListeningOverlay.style.display = 'none';
                    if (movieSearch) movieSearch.value = finalTranscript;
                    fetchRecommendations(finalTranscript);
                }, 500);
            }
        };
        
        recognition.onend = recognition.onerror = () => {
            if (voiceListeningOverlay) voiceListeningOverlay.style.display = 'none';
        };
    } else if (voiceBtn) {
        voiceBtn.style.display = 'none';
    }

    // ============================================================
    //  APPLY FILTERS
    // ============================================================
    const filterGenre = document.getElementById('filterGenre');
    const filterYear = document.getElementById('filterYear');
    const filterRating = document.getElementById('filterRating');
    const applyFiltersBtn = document.getElementById('applyFiltersBtn');

    if (applyFiltersBtn) {
        applyFiltersBtn.addEventListener('click', () => {
            const genre = filterGenre ? filterGenre.value : 'all';
            const year = filterYear ? filterYear.value : 'all';
            const ratingStr = filterRating ? filterRating.value : 'all';
            const minRating = ratingStr === 'all' ? 0 : parseFloat(ratingStr);

            const cards = document.querySelectorAll('.movie-grid .movie-card');
            let visibleCount = 0;

            cards.forEach(card => {
                // Since our current movies might not have explicit genres exposed in HTML, 
                // we'll filter by what we have: year and rating.
                // If you want genre filtering, you would need backend support or genre tags in HTML.
                // We'll simulate genre filtering for now (not filtering if we don't have genre info).
                let show = true;

                const cardYearElem = card.querySelector('.year');
                const cardYear = cardYearElem ? cardYearElem.innerText : 'N/A';
                
                const cardRatingElem = card.querySelector('.rating');
                const cardRatingText = cardRatingElem ? cardRatingElem.innerText.replace('⭐', '').trim() : '0';
                const cardRating = parseFloat(cardRatingText) || 0;

                // Year Filter
                if (year !== 'all') {
                    if (cardYear !== year) show = false;
                }

                // Rating Filter
                if (ratingStr !== 'all') {
                    if (cardRating < minRating) show = false;
                }

                if (show) {
                    card.style.display = 'flex';
                    visibleCount++;
                } else {
                    card.style.display = 'none';
                }
            });
            
            if (visibleCount === 0 && cards.length > 0) {
                // If everything is hidden
                const existingNoResults = document.getElementById('filterNoResultsMsg');
                if (!existingNoResults) {
                    const p = document.createElement('p');
                    p.id = 'filterNoResultsMsg';
                    p.style = 'color:#a1a1aa;padding:20px;grid-column: 1/-1;text-align:center;';
                    p.textContent = 'No movies match the selected filters.';
                    if(moviesGrid) moviesGrid.appendChild(p);
                }
            } else {
                const existingNoResults = document.getElementById('filterNoResultsMsg');
                if (existingNoResults) existingNoResults.remove();
            }
        });
    }

    // ============================================================
    //  API — POPULAR MOVIES
    // ============================================================
    async function fetchPopularMovies() {
        if (mainSectionTitle) {
            mainSectionTitle.style.display = 'block';
            mainSectionTitle.innerHTML = '<i class="fa-solid fa-fire" style="color:#ef4444;"></i> Popular Movies';
            mainSectionTitle.scrollIntoView({behavior: 'smooth', block: 'start'});
        }
        showLoading();
        try {
            const res  = await fetch('/api/movies/popular');
            const data = await res.json();
            renderMovies(data.movies || []);
        } catch (e) {
            showError('Could not load movies. Make sure the server is running.');
        }
    }

    // ============================================================
    //  API — RECOMMENDATIONS
    // ============================================================
    async function fetchRecommendations(query) {
        if (mainSectionTitle) {
            mainSectionTitle.style.display = 'block';
            mainSectionTitle.innerHTML = `<i class="fa-solid fa-magnifying-glass"></i> Results for "<strong>${query}</strong>"`;
            mainSectionTitle.scrollIntoView({behavior: 'smooth', block: 'start'});
        }
        showLoading();
        try {
            const res  = await fetch('/api/recommend', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ movie: query })
            });
            const data = await res.json();
            if (data.error) {
                showError(data.error);
            } else {
                renderMovies(data.recommendations || []);
            }
        } catch (e) {
            showError('Recommendation failed. Please try again.');
        }
    }

    // ============================================================
    //  API — WATCHLIST
    // ============================================================
    async function fetchWatchlist() {
        if (!window.IS_LOGGED_IN) { openAuthModal(); return; }
        if (mainSectionTitle) {
            mainSectionTitle.style.display = 'block';
            mainSectionTitle.innerHTML = '<i class="fa-regular fa-bookmark"></i> My Watchlist';
        }
        showLoading();
        try {
            const res  = await fetch('/api/watchlist');
            const data = await res.json();
            renderMovies(data.watchlist || []);
        } catch (e) {
            showError('Could not load watchlist.');
        }
    }

    async function addToWatchlist(movie) {
        if (!window.IS_LOGGED_IN) { openAuthModal(); return; }
        try {
            const res  = await fetch('/api/watchlist/add', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ title: movie.title, poster: movie.poster || movie.poster_url, rating: movie.rating || movie.vote_average, year: movie.year || (movie.release_date ? movie.release_date.split('-')[0] : '') })
            });
            const data = await res.json();
            return res.ok;
        } catch (e) {
            return false;
        }
    }

    // ============================================================
    //  RENDER HELPERS
    // ============================================================
    function showLoading() {
        if (moviesGrid) moviesGrid.innerHTML = '';
        if (loadingIndicator) loadingIndicator.style.display = 'block';
    }

    function showError(msg) {
        if (loadingIndicator) loadingIndicator.style.display = 'none';
        if (moviesGrid) moviesGrid.innerHTML = `<p style="color:#a1a1aa;padding:20px;">${msg}</p>`;
    }

    function renderMovies(movies) {
        if (loadingIndicator) loadingIndicator.style.display = 'none';
        if (!moviesGrid) return;
        moviesGrid.innerHTML = '';
        if (!movies || movies.length === 0) {
            moviesGrid.innerHTML = '<p style="color:#a1a1aa;padding:20px;">No movies found. Try a different search!</p>';
            return;
        }
        movies.forEach(m => {
            const poster = m.poster || m.poster_url || `https://placehold.co/300x450/0f0f14/a855f7?text=${encodeURIComponent(m.title || 'Movie')}`;
            const rating = m.rating || (m.vote_average ? Number(m.vote_average).toFixed(1) : 'N/A');
            const year   = m.year   || (m.release_date ? m.release_date.split('-')[0] : 'N/A');
            const card   = document.createElement('div');
            card.className = 'movie-card';
            card.innerHTML = `
                <img src="${poster}" alt="${m.title}" class="movie-poster" loading="lazy"
                     onerror="this.src='https://placehold.co/300x450/0f0f14/a855f7?text=No+Poster'">
                <div class="movie-info">
                    <div class="movie-title">${m.title}</div>
                    <div class="movie-meta">
                        <span class="rating"><i class="fa-solid fa-star"></i> ${rating}</span>
                        <span class="year">${year}</span>
                    </div>
                </div>`;
            card.addEventListener('click', () => openDetailsModal(m));
            
            // --- Premium Live Trailer Preview & Dynamic Background ---
            let hoverTimer;
            card.addEventListener('mouseenter', () => {
                // Dynamic Background Theme Color
                const colors = ['#e50914', '#10b981', '#3b82f6', '#f59e0b', '#a855f7', '#ec4899'];
                const hash = m.title.length + (m.rating ? Math.floor(m.rating) : 0);
                document.documentElement.style.setProperty('--accent-pink', colors[hash % colors.length]);
                
                // Live Trailer iframe
                hoverTimer = setTimeout(() => {
                    const tk = m.trailer_key || m.trailer;
                    if (tk && !card.querySelector('.hover-trailer')) {
                        let videoId = null;
                        if (tk.includes('youtube.com/watch?v=')) {
                            videoId = tk.split('v=')[1].split('&')[0];
                        } else if (tk.includes('youtu.be/')) {
                            videoId = tk.split('youtu.be/')[1].split('?')[0];
                        }
                        
                        if (videoId) {
                            const iframe = document.createElement('iframe');
                            iframe.src = `https://www.youtube.com/embed/${videoId}?autoplay=1&mute=1&controls=0&modestbranding=1&loop=1&playlist=${videoId}`;
                            iframe.className = 'hover-trailer';
                            iframe.style = 'position:absolute; top:0; left:0; width:100%; height:100%; border:none; z-index:2; border-radius:12px; pointer-events:none; opacity:0; transition: opacity 0.5s;';
                            iframe.allow = 'autoplay; encrypted-media';
                            iframe.onload = () => { iframe.style.opacity = '1'; };
                            
                            card.style.position = 'relative';
                            card.appendChild(iframe);
                        }
                    }
                }, 1000); // 1s hover delay
            });
            
            // 3D Hover Tilt
            card.addEventListener('mousemove', (e) => {
                const rect = card.getBoundingClientRect();
                const x = e.clientX - rect.left;
                const y = e.clientY - rect.top;
                const centerX = rect.width / 2;
                const centerY = rect.height / 2;
                const rotateX = ((y - centerY) / centerY) * -15;
                const rotateY = ((x - centerX) / centerX) * 15;
                card.style.transform = `perspective(1000px) rotateX(${rotateX}deg) rotateY(${rotateY}deg) scale3d(1.02, 1.02, 1.02)`;
                card.style.borderColor = 'rgba(255,0,204,0.5)';
                card.style.boxShadow = '0 15px 35px rgba(0,0,0,0.8), 0 0 20px rgba(255,0,204,0.2)';
            });

            card.addEventListener('mouseleave', () => {
                clearTimeout(hoverTimer);
                const iframe = card.querySelector('.hover-trailer');
                if (iframe) iframe.remove();
                document.documentElement.style.setProperty('--accent-pink', '#a855f7');
                
                // Reset Tilt
                card.style.transform = '';
                card.style.borderColor = '';
                card.style.boxShadow = '';
            });
            // --------------------------------------------------------

            moviesGrid.appendChild(card);
        });
    }

    // ============================================================
    //  HERO CAROUSEL
    // ============================================================
    const slides = document.querySelectorAll('.hero-carousel-container .slide');
    const dots   = document.querySelectorAll('.hero-carousel-container .dot');
    let currentSlide = 0;
    let slideTimer;

    function goToSlide(idx) {
        slides.forEach(s => s.classList.remove('active'));
        dots.forEach(d => d.classList.remove('active'));
        currentSlide = (idx + slides.length) % slides.length;
        if (slides[currentSlide]) slides[currentSlide].classList.add('active');
        if (dots[currentSlide])  dots[currentSlide].classList.add('active');
    }

    function startCarousel() {
        if (slides.length < 2) return;
        slideTimer = setInterval(() => goToSlide(currentSlide + 1), 5000);
    }
    function stopCarousel() { clearInterval(slideTimer); }

    if (slides.length > 0) {
        startCarousel();
        const wrap = document.querySelector('.hero-carousel-container');
        if (wrap) {
            wrap.addEventListener('mouseenter', stopCarousel);
            wrap.addEventListener('mouseleave', startCarousel);
        }
        dots.forEach(dot => {
            dot.addEventListener('click', (e) => {
                const idx = parseInt(e.target.getAttribute('data-slide'));
                if (!isNaN(idx)) { stopCarousel(); goToSlide(idx); startCarousel(); }
            });
        });
    }

    // ============================================================
    //  HERO BUTTONS (Watch Trailer & Add to Watchlist per slide)
    // ============================================================
    document.querySelectorAll('.heroWatchTrailerBtn').forEach(btn => {
        btn.addEventListener('click', (e) => {
            const url = btn.getAttribute('data-trailer');
            if (url) window.playTrailer(url, e);
        });
    });

    document.querySelectorAll('.heroAddWatchlistBtn').forEach(btn => {
        btn.addEventListener('click', async () => {
            if (!window.IS_LOGGED_IN) { openAuthModal(); return; }
            const title = btn.getAttribute('data-title');
            const ok = await addToWatchlist({ title });
            if (ok) {
                btn.innerHTML = '<i class="fa-solid fa-check"></i> Added!';
                btn.style.background = '#10b981';
            }
        });
    });

    // ============================================================
    //  DETAILS MODAL
    // ============================================================
    async function openDetailsModal(movie) {
        if (!detailsModal) return;
        const poster  = movie.poster || movie.poster_url || `https://placehold.co/300x450/0f0f14/a855f7?text=${encodeURIComponent(movie.title)}`;
        const rating  = movie.rating || (movie.vote_average ? Number(movie.vote_average).toFixed(1) : 'N/A');
        const year    = movie.year || (movie.release_date ? movie.release_date.split('-')[0] : 'N/A');
        const overview = movie.overview || 'No description available.';
        
        document.getElementById('modalTitle').textContent   = movie.title;
        document.getElementById('modalPoster').src          = poster;
        document.getElementById('modalRating').textContent  = rating;
        const modalYear = document.getElementById('modalYear');
        if (modalYear) modalYear.textContent = year;
        
        document.getElementById('modalOverview').textContent = overview;
        
        // Reset tabs
        document.querySelectorAll('.modal-tab').forEach(t => t.classList.remove('active'));
        document.querySelectorAll('.modal-tab-content').forEach(c => c.style.display = 'none');
        document.querySelector('.modal-tab[data-tab="overview"]').classList.add('active');
        document.getElementById('tab-overview').style.display = 'block';

        // Setup Tab Listeners
        document.querySelectorAll('.modal-tab').forEach(tab => {
            tab.onclick = () => {
                document.querySelectorAll('.modal-tab').forEach(t => t.classList.remove('active'));
                document.querySelectorAll('.modal-tab-content').forEach(c => c.style.display = 'none');
                tab.classList.add('active');
                document.getElementById('tab-' + tab.dataset.tab).style.display = 'block';
            };
        });

        detailsModal.classList.add('show');

        // Modal trailer button
        const trBtn = document.getElementById('modalWatchTrailerBtn');
        if (trBtn) {
            const tk = movie.trailer_key || movie.trailer; // handle different API structures
            if (tk) {
                trBtn.style.display = 'flex';
                trBtn.onclick = (e) => {
                    const url = tk.includes('http') ? tk : `https://www.youtube.com/watch?v=${tk}`;
                    if (window.playTrailer) window.playTrailer(url, e);
                };
            } else {
                trBtn.style.display = 'none';
            }
        }

        // Modal watchlist button
        const wlBtn = document.getElementById('modalWatchlistBtn');
        if (wlBtn) {
            wlBtn.innerHTML = '<i class="fa-solid fa-plus"></i> Add to Watchlist';
            wlBtn.style.background = '';
            wlBtn.onclick = async () => {
                if (!window.IS_LOGGED_IN) { openAuthModal(); return; }
                const ok = await addToWatchlist(movie);
                if (ok) {
                    wlBtn.innerHTML = '<i class="fa-solid fa-check"></i> Added to Watchlist!';
                    wlBtn.style.background = '#10b981';
                } else {
                    wlBtn.innerHTML = 'Already in Watchlist';
                }
            };
        }

        // Fetch Extended Details (Cast, Reviews, Similar)
        const castGrid = document.getElementById('modalCastGrid');
        const reviewsList = document.getElementById('modalReviewsList');
        const similarGrid = document.getElementById('modalSimilarGrid');
        
        if (castGrid) castGrid.innerHTML = '<p style="color:#a1a1aa;">Loading cast...</p>';
        if (reviewsList) reviewsList.innerHTML = '<p style="color:#a1a1aa;">Loading reviews...</p>';
        if (similarGrid) similarGrid.innerHTML = '<p style="color:#a1a1aa;">Loading similar movies...</p>';

        try {
            const res = await fetch(`/api/movie/${encodeURIComponent(movie.title)}/details`);
            const data = await res.json();
            if (data.cast) {
                castGrid.innerHTML = data.cast.map(c => `
                    <div class="cast-member">
                        <img src="${c.profile_path}" alt="${c.name}" onerror="this.src='https://ui-avatars.com/api/?name=${encodeURIComponent(c.name)}&background=1f1f2e&color=a855f7'">
                        <h4>${c.name}</h4>
                        <p>${c.character}</p>
                    </div>
                `).join('');
            }
            if (data.reviews) {
                reviewsList.innerHTML = data.reviews.map(r => `
                    <div class="review-card">
                        <div style="display:flex; justify-content:space-between;">
                            <h4>${r.author}</h4>
                            <span style="color:gold;"><i class="fa-solid fa-star"></i> ${r.rating}</span>
                        </div>
                        <p>${r.content}</p>
                    </div>
                `).join('');
            }
            if (data.similar) {
                similarGrid.innerHTML = data.similar.map(s => `
                    <div class="similar-movie-card" onclick="document.getElementById('closeDetailsModal').click(); document.getElementById('movieSearch').value='${s.title}'; fetchRecommendations('${s.title}');">
                        <img src="${s.poster}" alt="${s.title}">
                        <p>${s.title}</p>
                    </div>
                `).join('');
            }
        } catch (err) {
            console.error('Error fetching extended details:', err);
            if(castGrid) castGrid.innerHTML = '<p style="color:red;">Failed to load cast.</p>';
            if(reviewsList) reviewsList.innerHTML = '<p style="color:red;">Failed to load reviews.</p>';
            if(similarGrid) similarGrid.innerHTML = '<p style="color:red;">Failed to load similar movies.</p>';
        }
    }

    if (closeDetailsModal) closeDetailsModal.addEventListener('click', () => detailsModal.classList.remove('show'));

    // ============================================================
    //  AUTH MODAL — open / close / tabs
    // ============================================================
    function openAuthModal() {
        if (authModal) authModal.classList.add('show');
    }

    if (loginBtn) loginBtn.addEventListener('click', (e) => { e.preventDefault(); openAuthModal(); });

    const loginDropdownBtn = document.getElementById('loginDropdownBtn');
    if (loginDropdownBtn) {
        loginDropdownBtn.addEventListener('click', (e) => {
            e.preventDefault();
            openAuthModal();
            if (profileDropdown) profileDropdown.classList.remove('active');
        });
    }

    if (closeAuthModal) closeAuthModal.addEventListener('click', () => authModal.classList.remove('show'));

    // Tab switching
    if (loginTab && signupTab) {
        loginTab.addEventListener('click', () => {
            loginTab.classList.add('active');
            signupTab.classList.remove('active');
            if (loginForm)  loginForm.style.display  = 'block';
            if (signupForm) signupForm.style.display = 'none';
            if (loginError) loginError.textContent   = '';
        });
        signupTab.addEventListener('click', () => {
            signupTab.classList.add('active');
            loginTab.classList.remove('active');
            if (signupForm) signupForm.style.display = 'block';
            if (loginForm)  loginForm.style.display  = 'none';
            if (signupError) signupError.textContent = '';
        });
    }

    // ============================================================
    //  AUTH — LOGIN
    // ============================================================
    if (loginForm) {
        loginForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const username = document.getElementById('loginUsername')?.value.trim();
            const password = document.getElementById('loginPassword')?.value;
            if (loginError) loginError.textContent = '';
            if (!username || !password) {
                if (loginError) loginError.textContent = 'Please enter username and password';
                return;
            }
            try {
                const res  = await fetch('/login', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ username, password })
                });
                const data = await res.json();
                if (res.ok) {
                    window.location.reload();
                } else {
                    if (loginError) loginError.textContent = data.error || 'Invalid credentials';
                }
            } catch (err) {
                if (loginError) loginError.textContent = 'Network error. Is the server running?';
            }
        });
    }

    // ============================================================
    //  AUTH — SIGNUP
    // ============================================================
    if (signupForm) {
        signupForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const username = document.getElementById('signupUsername')?.value.trim();
            const password = document.getElementById('signupPassword')?.value;
            if (signupError) signupError.textContent = '';
            if (!username || username.length < 3) {
                if (signupError) signupError.textContent = 'Username must be at least 3 characters';
                return;
            }
            if (!password || password.length < 4) {
                if (signupError) signupError.textContent = 'Password must be at least 4 characters';
                return;
            }
            try {
                const res  = await fetch('/signup', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ username, password })
                });
                const data = await res.json();
                if (res.ok) {
                    window.location.reload();
                } else {
                    if (signupError) signupError.textContent = data.error || 'Signup failed';
                }
            } catch (err) {
                if (signupError) signupError.textContent = 'Network error. Is the server running?';
            }
        });
    }

    // ============================================================
    //  AUTH — LOGOUT
    // ============================================================
    async function handleLogout(e) {
        e.preventDefault();
        try {
            const res = await fetch('/logout', { method: 'POST' });
            if (res.ok) window.location.reload();
        } catch (err) {
            alert('Logout failed. Please try again.');
        }
    }

    const logoutBtn        = document.getElementById('logoutBtn');
    const sidebarLogoutBtn = document.querySelector('.logout-link');
    if (logoutBtn)        logoutBtn.addEventListener('click', handleLogout);
    if (sidebarLogoutBtn) sidebarLogoutBtn.addEventListener('click', handleLogout);

    // ============================================================
    //  CLOSE MODALS ON BACKDROP CLICK
    // ============================================================
    window.addEventListener('click', (e) => {
        if (e.target === authModal)    authModal.classList.remove('show');
        if (e.target === detailsModal) detailsModal.classList.remove('show');
    });

});

// ============================================================
//  ABOUT SECTION ANIMATIONS
// ============================================================
document.addEventListener('DOMContentLoaded', () => {
    // 1. Scroll Fade-in Animation using IntersectionObserver
    const aboutSection = document.getElementById('aboutSection');
    if (aboutSection) {
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('visible');
                    startTypingAnimation();
                    observer.unobserve(entry.target);
                }
            });
        }, { threshold: 0.2 });
        observer.observe(aboutSection);
    }

    // 2. Typing Animation
    let typingStarted = false;
    function startTypingAnimation() {
        if (typingStarted) return;
        typingStarted = true;
        const textToType = "AI Powered Movie Recommendation...";
        const typingElement = document.getElementById('typingText');
        if (!typingElement) return;
        
        let index = 0;
        typingElement.innerHTML = '';
        
        function typeChar() {
            if (index < textToType.length) {
                typingElement.innerHTML += textToType.charAt(index);
                index++;
                setTimeout(typeChar, 100);
            } else {
                // Add blinking cursor at the end
                typingElement.innerHTML += '<span style="animation: blink 1s step-end infinite;">|</span>';
            }
        }
        
        // Start typing after a small delay
        setTimeout(typeChar, 500);
    }
    
    // Smooth scroll and routing for Sidebar Navigation Links
    const navItems = document.querySelectorAll('.nav-item');
    const trendingSection = document.querySelector('.trending-trailers');
    navItems.forEach(item => {
        item.addEventListener('click', (e) => {
            e.preventDefault();
            
            // Highlight active item
            navItems.forEach(n => n.classList.remove('active'));
            item.classList.add('active');

            const text = item.textContent.trim();
            
            if (text.includes('Home')) {
                window.scrollTo({ top: 0, behavior: 'smooth' });
                // Reset to default home view
                if (window.MOVIE_LIST) renderMovies(window.MOVIE_LIST);
                if (mainSectionTitle) mainSectionTitle.style.display = 'none';
            } 
            else if (text.includes('Popular Movies')) {
                if (trendingSection) {
                    trendingSection.scrollIntoView({behavior: 'smooth', block: 'start'});
                }
            }
            else if (text.includes('Watchlist')) {
                // Call global fetchWatchlist (we must assume it's accessible or dispatch an event, but it's defined in the same DOMContentLoaded scope)
                // Actually fetchWatchlist is defined inside the DOMContentLoaded block. We'll trigger it by simulating a click or by just fetching here if it's not accessible.
                // It's accessible in the same scope.
                if (typeof fetchWatchlist === 'function') {
                    fetchWatchlist();
                } else {
                    document.getElementById('moviesGrid').innerHTML = '<p style="color:#a1a1aa;padding:20px;">Fetching Watchlist...</p>';
                    fetch('/api/watchlist').then(r=>r.json()).then(d=>renderMovies(d.watchlist||[])).catch(e=>console.error(e));
                }
            }
            else if (text.includes('About')) {
                if (aboutSection) {
                    aboutSection.scrollIntoView({behavior: 'smooth', block: 'start'});
                }
            }
            
            // Close sidebar on mobile after clicking a link
            const sidebar = document.querySelector('.sidebar');
            if (sidebar && sidebar.classList.contains('active') && window.innerWidth <= 768) {
                sidebar.classList.remove('active');
            }
        });
    });
});

// Add blink animation dynamically
const style = document.createElement('style');
style.innerHTML = `
@keyframes blink {
    0%, 100% { opacity: 1; }
    50% { opacity: 0; }
}
`;
document.head.appendChild(style);

// ============================================================
//  PREMIUM ABOUT SECTION ANIMATIONS (Cursor, Counters, Progress)
// ============================================================
document.addEventListener('DOMContentLoaded', () => {
    // Cursor Glow Tracking
    const cursorGlow = document.getElementById('cursorGlow');
    if (cursorGlow) {
        document.addEventListener('mousemove', (e) => {
            cursorGlow.style.left = e.clientX + 'px';
            cursorGlow.style.top = e.clientY + 'px';
        });
    }

    // Trigger animations when About Section comes into view
    const aboutSection = document.getElementById('aboutSection');
    if (aboutSection) {
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    // Animate progress bars
                    document.querySelectorAll('.progress-fill').forEach(bar => {
                        bar.style.width = bar.parentElement.previousElementSibling.querySelector('.counter').getAttribute('data-target') + '%';
                    });

                    // Animate counters
                    document.querySelectorAll('.counter').forEach(counter => {
                        const target = +counter.getAttribute('data-target');
                        let count = 0;
                        const updateCount = () => {
                            const inc = target / 50;
                            if (count < target) {
                                count += inc;
                                counter.innerText = Math.ceil(count);
                                setTimeout(updateCount, 30);
                            } else {
                                counter.innerText = target;
                            }
                        };
                        updateCount();
                    });

                    observer.unobserve(entry.target);
                }
            });
        }, { threshold: 0.2 });
        observer.observe(aboutSection);
    }

    // ============================================================
    //  AI CHATBOT
    // ============================================================
    const chatbotToggleBtn = document.getElementById('chatbotToggleBtn');
    const chatbotContainer = document.getElementById('chatbotContainer');
    const closeChatbotBtn = document.getElementById('closeChatbot');
    const chatForm = document.getElementById('chatForm');
    const chatInput = document.getElementById('chatInput');
    const chatbotBody = document.getElementById('chatbotBody');

    if (chatbotToggleBtn && chatbotContainer) {
        chatbotToggleBtn.addEventListener('click', () => {
            chatbotContainer.classList.toggle('active');
            if (chatbotContainer.classList.contains('active')) chatInput.focus();
        });
        if (closeChatbotBtn) {
            closeChatbotBtn.addEventListener('click', () => chatbotContainer.classList.remove('active'));
        }

        chatForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const msg = chatInput.value.trim();
            if (!msg) return;

            // Add user message
            const userDiv = document.createElement('div');
            userDiv.className = 'chat-message user-message';
            userDiv.textContent = msg;
            chatbotBody.appendChild(userDiv);
            chatInput.value = '';
            chatbotBody.scrollTop = chatbotBody.scrollHeight;

            // Loading state
            const botDiv = document.createElement('div');
            botDiv.className = 'chat-message bot-message';
            botDiv.innerHTML = '<i class="fa-solid fa-circle-notch fa-spin"></i> Thinking...';
            chatbotBody.appendChild(botDiv);
            chatbotBody.scrollTop = chatbotBody.scrollHeight;

            try {
                const res = await fetch('/api/chat', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ message: msg })
                });
                const data = await res.json();
                
                // Update bot message
                botDiv.innerHTML = data.reply;
                
                // Add movie chips if any
                if (data.movies && data.movies.length > 0) {
                    data.movies.forEach(m => {
                        const chip = document.createElement('div');
                        chip.className = 'chat-movie-chip';
                        chip.innerHTML = `
                            <img src="${m.poster}" alt="${m.title}" onerror="this.src='https://placehold.co/40x60/0f0f14/a855f7?text=Movie'">
                            <div>
                                <h4>${m.title}</h4>
                                <p><i class="fa-solid fa-star" style="color:gold;"></i> ${m.rating}</p>
                            </div>
                        `;
                        chip.onclick = () => openDetailsModal(m);
                        chatbotBody.appendChild(chip);
                    });
                }
            } catch (err) {
                botDiv.textContent = 'Oops, something went wrong. Try again!';
            }
            chatbotBody.scrollTop = chatbotBody.scrollHeight;
        });
    }

    // ============================================================
    //  FLOATING PARTICLES
    // ============================================================
    function createParticles() {
        const bg = document.getElementById('cinematicBg');
        if (!bg) return;
        const particleCount = 25;
        for (let i = 0; i < particleCount; i++) {
            const p = document.createElement('div');
            p.className = 'particle';
            
            // Random properties
            const size = Math.random() * 4 + 2; // 2px to 6px
            const posX = Math.random() * 100; // 0 to 100vw
            const delay = Math.random() * 8; // 0s to 8s
            const duration = Math.random() * 4 + 6; // 6s to 10s
            
            p.style.width = `${size}px`;
            p.style.height = `${size}px`;
            p.style.left = `${posX}vw`;
            p.style.animationDuration = `${duration}s`;
            p.style.animationDelay = `${delay}s`;
            
            bg.appendChild(p);
        }
    }
    createParticles();
});
