import re

# 1. Update index.html
with open('templates/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

chatbot_html = '''
    <!-- Floating AI Chatbot -->
    <div class="chatbot-container" id="chatbotContainer">
        <div class="chatbot-header">
            <div class="chatbot-title">
                <i class="fa-solid fa-robot"></i> AI Movie Assistant
            </div>
            <button class="chatbot-close" id="chatbotClose"><i class="fa-solid fa-times"></i></button>
        </div>
        <div class="chatbot-messages" id="chatbotMessages">
            <div class="bot-message">
                Hi there! 👋 I am your AI assistant. Tell me your mood or what kind of movies you want to watch. (e.g. "I am sad", "Show me sci-fi")
            </div>
        </div>
        <div class="chatbot-input-area">
            <input type="text" id="chatbotInput" placeholder="Ask me anything...">
            <button id="chatbotSendBtn"><i class="fa-solid fa-paper-plane"></i></button>
        </div>
    </div>
    
    <button class="chatbot-toggle-btn" id="chatbotToggleBtn">
        <i class="fa-solid fa-message"></i>
    </button>
'''

if 'chatbot-container' not in html:
    html = html.replace('</body>', chatbot_html + '\n</body>')

with open('templates/index.html', 'w', encoding='utf-8') as f:
    f.write(html)


# 2. Update style.css
with open('static/style.css', 'r', encoding='utf-8') as f:
    css = f.read()

chatbot_css = '''
/* =========================================
   AI CHATBOT UI
   ========================================= */
.chatbot-toggle-btn {
    position: fixed;
    bottom: 30px;
    right: 30px;
    width: 60px;
    height: 60px;
    border-radius: 50%;
    background: linear-gradient(135deg, #a855f7, #d946ef);
    color: white;
    font-size: 1.5rem;
    border: none;
    box-shadow: 0 5px 25px rgba(168, 85, 247, 0.6);
    cursor: pointer;
    z-index: 9999;
    transition: transform 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275);
}
.chatbot-toggle-btn:hover {
    transform: scale(1.1) rotate(10deg);
}

.chatbot-container {
    position: fixed;
    bottom: 100px;
    right: 30px;
    width: 350px;
    height: 450px;
    background: rgba(15, 15, 20, 0.95);
    backdrop-filter: blur(20px);
    border: 1px solid rgba(168, 85, 247, 0.3);
    border-radius: 20px;
    display: flex;
    flex-direction: column;
    z-index: 9998;
    box-shadow: 0 10px 40px rgba(0,0,0,0.8);
    transform: translateY(20px);
    opacity: 0;
    pointer-events: none;
    transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
    overflow: hidden;
}
.chatbot-container.active {
    transform: translateY(0);
    opacity: 1;
    pointer-events: all;
}

.chatbot-header {
    padding: 15px 20px;
    background: rgba(168, 85, 247, 0.2);
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1px solid rgba(255,255,255,0.05);
}
.chatbot-title {
    font-weight: 700;
    font-size: 1.1rem;
    display: flex;
    align-items: center;
    gap: 8px;
    color: white;
}
.chatbot-close {
    background: transparent;
    border: none;
    color: var(--text-secondary);
    cursor: pointer;
    font-size: 1.2rem;
    transition: color 0.2s;
}
.chatbot-close:hover { color: white; }

.chatbot-messages {
    flex: 1;
    padding: 20px;
    overflow-y: auto;
    display: flex;
    flex-direction: column;
    gap: 15px;
}
.chatbot-messages::-webkit-scrollbar { width: 5px; }
.chatbot-messages::-webkit-scrollbar-thumb { background: rgba(255,255,255,0.2); border-radius: 5px; }

.bot-message, .user-message {
    max-width: 85%;
    padding: 12px 16px;
    border-radius: 15px;
    font-size: 0.9rem;
    line-height: 1.4;
    animation: fadeIn 0.3s ease;
}
.bot-message {
    background: rgba(255,255,255,0.1);
    align-self: flex-start;
    border-bottom-left-radius: 4px;
}
.user-message {
    background: linear-gradient(135deg, #a855f7, #d946ef);
    align-self: flex-end;
    border-bottom-right-radius: 4px;
    color: white;
}
.bot-movie-card {
    display: flex;
    gap: 10px;
    background: rgba(0,0,0,0.5);
    padding: 10px;
    border-radius: 10px;
    margin-top: 8px;
    align-items: center;
    cursor: pointer;
    transition: background 0.2s;
}
.bot-movie-card:hover {
    background: rgba(168, 85, 247, 0.2);
}
.bot-movie-poster {
    width: 40px;
    height: 60px;
    object-fit: cover;
    border-radius: 4px;
}
.bot-movie-info h4 { font-size: 0.85rem; margin-bottom: 3px;}
.bot-movie-info p { font-size: 0.75rem; color: var(--text-secondary);}

.chatbot-input-area {
    padding: 15px;
    display: flex;
    gap: 10px;
    border-top: 1px solid rgba(255,255,255,0.05);
    background: rgba(0,0,0,0.2);
}
#chatbotInput {
    flex: 1;
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 20px;
    padding: 10px 15px;
    color: white;
    outline: none;
}
#chatbotInput:focus {
    border-color: var(--accent);
}
#chatbotSendBtn {
    background: var(--accent);
    border: none;
    width: 40px;
    height: 40px;
    border-radius: 50%;
    color: white;
    cursor: pointer;
    transition: transform 0.2s;
}
#chatbotSendBtn:hover {
    transform: scale(1.1);
}
'''
if "AI CHATBOT UI" not in css:
    css += chatbot_css
with open('static/style.css', 'w', encoding='utf-8') as f:
    f.write(css)


# 3. Update script.js for Chatbot Logic and Voice Routing
with open('static/script.js', 'r', encoding='utf-8') as f:
    js = f.read()

chatbot_js = '''
    // AI Chatbot Logic
    const chatbotToggleBtn = document.getElementById('chatbotToggleBtn');
    const chatbotContainer = document.getElementById('chatbotContainer');
    const chatbotClose = document.getElementById('chatbotClose');
    const chatbotInput = document.getElementById('chatbotInput');
    const chatbotSendBtn = document.getElementById('chatbotSendBtn');
    const chatbotMessages = document.getElementById('chatbotMessages');

    if(chatbotToggleBtn) {
        chatbotToggleBtn.addEventListener('click', () => {
            chatbotContainer.classList.add('active');
            chatbotInput.focus();
        });
        chatbotClose.addEventListener('click', () => {
            chatbotContainer.classList.remove('active');
        });

        async function sendChatbotMessage(text) {
            if(!text.trim()) return;
            
            // Add user message
            const userMsg = document.createElement('div');
            userMsg.className = 'user-message';
            userMsg.textContent = text;
            chatbotMessages.appendChild(userMsg);
            chatbotInput.value = '';
            chatbotMessages.scrollTop = chatbotMessages.scrollHeight;

            // Add typing indicator
            const botMsg = document.createElement('div');
            botMsg.className = 'bot-message';
            botMsg.innerHTML = '<i class="fa-solid fa-circle-notch fa-spin"></i> Thinking...';
            chatbotMessages.appendChild(botMsg);
            chatbotMessages.scrollTop = chatbotMessages.scrollHeight;

            try {
                const res = await fetch('/api/chat', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({ query: text })
                });
                const data = await res.json();
                
                botMsg.innerHTML = data.reply;
                
                if (data.movies && data.movies.length > 0) {
                    data.movies.forEach(m => {
                        const mCard = document.createElement('div');
                        mCard.className = 'bot-movie-card';
                        mCard.innerHTML = `
                            <img src="${m.poster}" class="bot-movie-poster">
                            <div class="bot-movie-info">
                                <h4>${m.title}</h4>
                                <p>⭐ ${m.rating} | ${m.year}</p>
                            </div>
                        `;
                        mCard.addEventListener('click', () => {
                            // Fetch and show main recommendations
                            fetchRecommendations(m.title);
                            chatbotContainer.classList.remove('active');
                        });
                        botMsg.appendChild(mCard);
                    });
                }
            } catch (err) {
                botMsg.textContent = "Oops, I'm having trouble connecting to my brain right now.";
            }
            chatbotMessages.scrollTop = chatbotMessages.scrollHeight;
        }

        chatbotSendBtn.addEventListener('click', () => sendChatbotMessage(chatbotInput.value));
        chatbotInput.addEventListener('keypress', (e) => {
            if(e.key === 'Enter') sendChatbotMessage(chatbotInput.value);
        });
    }
'''

if "AI Chatbot Logic" not in js:
    js += chatbot_js

# Update SpeechRecognition routing
# Replace fetchRecommendations(transcript) with logic
old_voice = '''        recognition.onresult = function(event) {
            const transcript = event.results[0][0].transcript;
            movieSearch.value = transcript;
            fetchRecommendations(transcript);
        };'''

new_voice = '''        recognition.onresult = function(event) {
            const transcript = event.results[0][0].transcript;
            movieSearch.value = transcript;
            
            // Smarter routing: if it sounds like a natural language query, route to chatbot
            const queryWords = transcript.toLowerCase().split(' ');
            if (queryWords.length > 3 || transcript.toLowerCase().includes('show') || transcript.toLowerCase().includes('suggest') || transcript.toLowerCase().includes('sad') || transcript.toLowerCase().includes('happy')) {
                if(chatbotContainer) chatbotContainer.classList.add('active');
                if(typeof sendChatbotMessage === 'function') {
                    sendChatbotMessage(transcript);
                }
            } else {
                fetchRecommendations(transcript);
            }
        };'''

js = js.replace(old_voice, new_voice)

with open('static/script.js', 'w', encoding='utf-8') as f:
    f.write(js)

print("Chatbot script completed.")
