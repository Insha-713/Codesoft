document.addEventListener('DOMContentLoaded', () => {
    // Initialize Lucide Icons
    lucide.createIcons();
    const chatForm = document.getElementById('chat-form');
    const userInput = document.getElementById('user-input');
    const chatMessages = document.getElementById('chat-messages');
    // UI Elements for Diagnostics
    const debugRawInput = document.getElementById('debug-raw-input');
    const debugCleanInput = document.getElementById('debug-clean-input');
    const debugIntentBadge = document.getElementById('debug-intent-badge');
    const debugMatchedSubstring = document.getElementById('debug-matched-substring');
    const debugMatchedIntentCard = document.getElementById('debug-matched-intent-card');
    // Setup interactive accordion for rules library
    setupAccordion();
    chatForm.addEventListener('submit', (e) => {
        e.preventDefault();
        const messageText = userInput.value.trim();
        if (!messageText) return;
        // Clear input field
        userInput.value = '';
        // Append User Message to Chat Log
        appendMessage('user', messageText);
        // Show typing indicator
        const typingIndicator = showTypingIndicator();
        // Scroll to bottom
        scrollToBottom();
        // Send POST to Flask Server
        fetch('/api/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ message: messageText })
        })
        .then(response => {
            if (!response.ok) {
                throw new Error('Network response was not ok');
            }
            return response.json();
        })
        .then(data => {
            // Remove typing indicator
            removeTypingIndicator(typingIndicator);
            // Append Bot Response
            appendMessage('bot', data.response);
            scrollToBottom();
            // Update Diagnostics Brain Dashboard
            updateDiagnostics(data);
        })
        .catch(error => {
            console.error('Error during chat request:', error);
            removeTypingIndicator(typingIndicator);
            appendMessage('bot', 'Oops! I encountered an error communicating with my Python engine.');
            scrollToBottom();
        });
    });
    function appendMessage(sender, text) {
        const messageDiv = document.createElement('div');
        messageDiv.classList.add('message', `${sender}-message`);
        const avatarDiv = document.createElement('div');
        avatarDiv.classList.add('avatar');
        
        // Define icons based on sender
        const iconName = sender === 'user' ? 'user' : 'bot';
        avatarDiv.innerHTML = `<i data-lucide="${iconName}"></i>`;
        const contentDiv = document.createElement('div');
        contentDiv.classList.add('message-content');
        
        const textPara = document.createElement('p');
        textPara.textContent = text;
        
        const timeSpan = document.createElement('span');
        timeSpan.classList.add('message-time');
        timeSpan.textContent = getCurrentTime();
        contentDiv.appendChild(textPara);
        contentDiv.appendChild(timeSpan);
        messageDiv.appendChild(avatarDiv);
        messageDiv.appendChild(contentDiv);
        chatMessages.appendChild(messageDiv);
        lucide.createIcons(); // Re-render Lucide icons for new elements
    }
    function showTypingIndicator() {
        const indicatorDiv = document.createElement('div');
        indicatorDiv.classList.add('message', 'bot-message', 'typing-indicator-msg');
        const avatarDiv = document.createElement('div');
        avatarDiv.classList.add('avatar');
        avatarDiv.innerHTML = `<i data-lucide="bot"></i>`;
        const contentDiv = document.createElement('div');
        contentDiv.classList.add('message-content', 'typing-bubble');
        contentDiv.innerHTML = `
            <div class="typing-dot"></div>
            <div class="typing-dot"></div>
            <div class="typing-dot"></div>
        `;
        indicatorDiv.appendChild(avatarDiv);
        indicatorDiv.appendChild(contentDiv);
        chatMessages.appendChild(indicatorDiv);
        
        lucide.createIcons();
        return indicatorDiv;
    }
    function removeTypingIndicator(indicatorElement) {
        if (indicatorElement && indicatorElement.parentNode) {
            indicatorElement.parentNode.removeChild(indicatorElement);
        }
    }
    function scrollToBottom() {
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }
    function getCurrentTime() {
        const now = new Date();
        return now.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
    }
    function updateDiagnostics(data) {
        // 1. Text Normalization fields
        debugRawInput.textContent = data.raw_input;
        debugCleanInput.textContent = data.normalized_input || '[Empty after stripping]';
        // 2. Active Intent Badge
        debugIntentBadge.textContent = data.intent.toUpperCase();
        
        // Reset classes
        debugIntentBadge.className = 'badge';
        if (data.intent === 'fallback') {
            debugIntentBadge.classList.add('badge-inactive');
            debugMatchedSubstring.textContent = 'None (Fallback Triggered)';
            debugMatchedIntentCard.style.borderColor = 'rgba(255, 255, 255, 0.08)';
        } else {
            debugIntentBadge.classList.add('badge-success');
            
            // Get matched substring
            const matchedLog = data.evaluation_logs.find(log => log.intent === data.intent);
            debugMatchedSubstring.textContent = matchedLog && matchedLog.matched_substring 
                ? `"${matchedLog.matched_substring}"`
                : 'Unknown';
                
            debugMatchedIntentCard.style.borderColor = 'var(--accent-primary)';
        }
        // 3. Highlight Matched Intent in Reference Library
        const allRuleItems = document.querySelectorAll('.library-rule-item');
        allRuleItems.forEach(item => {
            item.classList.remove('matched-active');
            // Collapse others if desired
            item.classList.remove('expanded');
        });
        if (data.intent !== 'fallback') {
            const activeRuleItem = document.getElementById(`rule-item-${data.intent}`);
            if (activeRuleItem) {
                activeRuleItem.classList.add('matched-active');
                activeRuleItem.classList.add('expanded');
                
                // Smooth scroll library item into view inside its parent container
                activeRuleItem.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
            }
        }
    }
    function setupAccordion() {
        // Toggle rule details on header click
        const rulesLibrary = document.getElementById('rules-library');
        rulesLibrary.addEventListener('click', (e) => {
            const summary = e.target.closest('.rule-summary');
            if (!summary) return;
            
            const ruleItem = summary.parentElement;
            ruleItem.classList.toggle('expanded');
        });
    }
});
// Exposed global helper function for Suggestion Prompt Chips
function sendSuggestedMessage(text) {
    const userInput = document.getElementById('user-input');
    const chatForm = document.getElementById('chat-form');
    
    userInput.value = text;
    // Dispatch submit event
    chatForm.dispatchEvent(new Event('submit'));
}
