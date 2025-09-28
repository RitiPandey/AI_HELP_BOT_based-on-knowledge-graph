// AI Help Bot JavaScript
class ChatBot {
    constructor() {
        this.messagesContainer = document.getElementById('chatMessages');
        this.messageInput = document.getElementById('messageInput');
        this.typingIndicator = document.getElementById('typingIndicator');
        this.responses = {
            'weather mumbai': 'Current weather in Mumbai: 28°C with partly cloudy skies. Humidity: 65%, Wind: 12 km/h',
            'hod computer science': 'Dr. Riti Pandey is the HOD of Computer Science department. Office: Room 301, Contact: riti.pandey@college.edu',
            'upcoming events': 'Upcoming events: Tech Fest on November 15, 2025, Annual Sports Day on December 5, 2025',
            'courses tyds': 'TYDS offers courses in Data Science, AI, Cloud Computing, Cybersecurity, Machine Learning, Python Programming',
            'library timings': 'Library Timings: Monday-Friday 9 AM - 8 PM, Saturday 9 AM - 5 PM, Sunday Closed',
            'admission process': 'Admission: Online application April 1-May 31, Entrance exam in June, Results in July'
        };
    }

    addMessage(text, isUser = false, timestamp = null) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${isUser ? 'user-message' : 'bot-message'}`;
        
        const time = timestamp || new Date().toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'});
        
        messageDiv.innerHTML = `
            <div class="message-content">
                <p>${text}</p>
            </div>
            <span class="message-time">${time}</span>
        `;
        
        this.messagesContainer.appendChild(messageDiv);
        this.scrollToBottom();
        
        // Add animation
        setTimeout(() => {
            messageDiv.classList.add('message-animate');
        }, 10);
    }

    showTyping() {
        this.typingIndicator.style.display = 'flex';
        this.scrollToBottom();
    }

    hideTyping() {
        this.typingIndicator.style.display = 'none';
    }

    scrollToBottom() {
        this.messagesContainer.scrollTop = this.messagesContainer.scrollHeight;
    }

    processMessage(message) {
        const lowerMessage = message.toLowerCase();
        
        // Check for specific keywords
        for (const [key, response] of Object.entries(this.responses)) {
            if (lowerMessage.includes(key.toLowerCase().replace(' ', ''))) {
                return response;
            }
        }
        
        // Weather queries
        if (lowerMessage.includes('weather')) {
            if (lowerMessage.includes('delhi')) {
                return 'Current weather in Delhi: 32°C with clear skies. Humidity: 45%';
            } else if (lowerMessage.includes('bangalore')) {
                return 'Current weather in Bangalore: 24°C with light rain. Humidity: 78%';
            } else {
                return 'Current weather in Mumbai: 28°C with partly cloudy skies. Humidity: 65%';
            }
        }
        
        // Greeting responses
        if (lowerMessage.includes('hello') || lowerMessage.includes('hi')) {
            return 'Hello! I\'m your AI Help Bot. I can help you with weather updates, college information, courses, and events. What would you like to know?';
        }
        
        // Default response
        return 'I understand you\'re asking about: "' + message + '". I can help with weather, college info, courses, events, faculty details, and library timings. Could you be more specific?';
    }

    async sendMessage(text) {
        if (!text.trim()) return;
        
        // Add user message
        this.addMessage(text, true);
        
        // Show typing indicator
        this.showTyping();
        
        // Simulate processing delay
        await new Promise(resolve => setTimeout(resolve, 1500));
        
        // Hide typing indicator
        this.hideTyping();
        
        // Get bot response
        const response = this.processMessage(text);
        
        // Add bot response
        this.addMessage(response, false);
        
        // Play sound effect if enabled
        if (document.getElementById('soundToggle').checked) {
            this.playSound();
        }
    }

    playSound() {
        // Create audio context for notification sound
        const audioContext = new (window.AudioContext || window.webkitAudioContext)();
        const oscillator = audioContext.createOscillator();
        const gainNode = audioContext.createGain();
        
        oscillator.connect(gainNode);
        gainNode.connect(audioContext.destination);
        
        oscillator.frequency.value = 800;
        gainNode.gain.value = 0.1;
        
        oscillator.start();
        oscillator.stop(audioContext.currentTime + 0.1);
    }
}

// Initialize chatbot
const chatBot = new ChatBot();

// Event handlers
function sendMessage() {
    const input = document.getElementById('messageInput');
    const text = input.value.trim();
    if (text) {
        chatBot.sendMessage(text);
        input.value = '';
    }
}

function handleKeyPress(event) {
    if (event.key === 'Enter') {
        sendMessage();
    }
}

function askQuestion(question) {
    chatBot.sendMessage(question);
}

function clearChat() {
    const messages = document.getElementById('chatMessages');
    messages.innerHTML = `
        <div class="message bot-message">
            <div class="message-content">
                <p>Chat cleared! How can I help you today?</p>
            </div>
            <span class="message-time">${new Date().toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'})}</span>
        </div>
    `;
}

function toggleSettings() {
    const panel = document.getElementById('settingsPanel');
    panel.style.display = panel.style.display === 'block' ? 'none' : 'block';
}

function toggleDarkMode() {
    document.body.classList.toggle('dark-mode');
    localStorage.setItem('darkMode', document.body.classList.contains('dark-mode'));
}

// Load saved preferences
document.addEventListener('DOMContentLoaded', function() {
    // Load dark mode preference
    if (localStorage.getItem('darkMode') === 'true') {
        document.body.classList.add('dark-mode');
        document.getElementById('darkModeToggle').checked = true;
    }
    
    // Auto-focus input
    document.getElementById('messageInput').focus();
    
    // Add welcome message animation
    setTimeout(() => {
        const firstMessage = document.querySelector('.bot-message');
        if (firstMessage) {
            firstMessage.classList.add('message-animate');
        }
    }, 500);
});

// Add CSS for dark mode
const darkModeStyles = `
    .dark-mode {
        --secondary-color: #1a1a1a;
        --text-dark: #ffffff;
        --text-light: #cccccc;
        --border-color: #333333;
        background: #1a1a1a !important;
    }
    
    .dark-mode .chat-container {
        background: #2d2d2d !important;
        color: white;
    }
    
    .dark-mode .message-content {
        color: white;
    }
    
    .dark-mode .user-message .message-content {
        background: var(--gradient) !important;
    }
    
    .dark-mode .bot-message .message-content {
        background: #404040 !important;
        color: white;
    }
`;

// Inject dark mode styles
const styleSheet = document.createElement('style');
styleSheet.textContent = darkModeStyles;
document.head.appendChild(styleSheet);
