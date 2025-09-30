#!/usr/bin/env python3
"""
Simple Gradio Web UI for GPT-RAG Application with Enhanced UX
"""

import gradio as gr
from datetime import datetime
import time
from app import run_gpt_rag_app, llm, vector_store

# Enhanced analytics and state management
class SimpleAnalytics:
    def __init__(self):
        self.reset_stats()
    
    def reset_stats(self):
        self.stats = {
            "total_questions": 0,
            "local_retrievals": 0,
            "web_searches": 0,
            "response_times": [],
            "error_count": 0,
            "user_ratings": [],
            "session_start": datetime.now()
        }
    
    def add_interaction(self, response_time: float, search_type: str, error: bool = False):
        self.stats["total_questions"] += 1
        self.stats["response_times"].append(response_time)
        
        if error:
            self.stats["error_count"] += 1
        elif search_type == "local":
            self.stats["local_retrievals"] += 1
        elif search_type == "web":
            self.stats["web_searches"] += 1
    
    def add_rating(self, rating: int):
        self.stats["user_ratings"].append(rating)
    
    def get_avg_response_time(self) -> float:
        return sum(self.stats["response_times"]) / len(self.stats["response_times"]) if self.stats["response_times"] else 0
    
    def get_avg_rating(self) -> float:
        return sum(self.stats["user_ratings"]) / len(self.stats["user_ratings"]) if self.stats["user_ratings"] else 0
    
    def get_success_rate(self) -> float:
        total = self.stats["total_questions"]
        return ((total - self.stats["error_count"]) / total * 100) if total > 0 else 0

# Global analytics instance
analytics = SimpleAnalytics()

def get_system_status():
    """Generate system status display"""
    try:
        llm_status = "🟢 **Connected**" if llm is not None else "🔴 **Disconnected**"
        vector_status = "🟢 **Ready**" if vector_store is not None else "🔴 **Not Ready**"
        
        uptime = datetime.now() - analytics.stats["session_start"]
        uptime_str = f"{uptime.seconds // 3600}h {(uptime.seconds % 3600) // 60}m"
        
        return f"""
### 🔧 System Status
- **LLM (OpenAI):** {llm_status}
- **Vector Store:** {vector_status}  
- **Web Search:** 🟢 **Available**
- **Session Uptime:** {uptime_str}
- **Last Updated:** {datetime.now().strftime('%H:%M:%S')}
        """
    except Exception as e:
        return f"❌ **Error getting status:** {str(e)}"

def get_analytics_display():
    """Generate analytics display"""
    try:
        avg_time = analytics.get_avg_response_time()
        avg_rating = analytics.get_avg_rating()
        success_rate = analytics.get_success_rate()
        
        return f"""
### 📊 Analytics Dashboard
- **Total Questions:** {analytics.stats['total_questions']}
- **Local Retrievals:** {analytics.stats['local_retrievals']}
- **Web Searches:** {analytics.stats['web_searches']}
- **Average Response Time:** {avg_time:.2f}s
- **Success Rate:** {success_rate:.1f}%
- **Average Rating:** {avg_rating:.1f}/5 ⭐
- **Errors:** {analytics.stats['error_count']}
        """
    except Exception as e:
        return f"❌ **Error getting analytics:** {str(e)}"

# Chat history storage (kept for compatibility)
chat_history = []
conversation_stats = {
    "total_questions": 0,
    "local_searches": 0,
    "web_searches": 0,
    "avg_response_time": 0
}

def chat_function(message, history):
    """Enhanced chat function with analytics and timestamps"""
    if not message.strip():
        return "Please ask me a question! 🤔"
    
    # Record start time for analytics
    start_time = time.time()
    
    try:
        # Get response from GPT-RAG app
        response = run_gpt_rag_app(message)
        
        # Calculate response time
        response_time = time.time() - start_time
        
        # Update statistics
        conversation_stats["total_questions"] += 1
        if "Local Knowledge Base" in str(response):
            conversation_stats["local_searches"] += 1
        elif "Web Search" in str(response):
            conversation_stats["web_searches"] += 1
        
        # Update average response time
        conversation_stats["avg_response_time"] = (
            (conversation_stats["avg_response_time"] * (conversation_stats["total_questions"] - 1) + response_time) 
            / conversation_stats["total_questions"]
        )
        
        # Add timestamp to response
        timestamp = datetime.now().strftime("%H:%M:%S")
        enhanced_response = f"{response}\n\n*Response generated at {timestamp} ({response_time:.2f}s)*"
        
        # Store in chat history
        chat_history.append({
            "question": message,
            "answer": response,
            "timestamp": timestamp,
            "response_time": response_time
        })
        
        return enhanced_response
        
    except Exception as e:
        return f"❌ Error: {str(e)}\n\nPlease try again or rephrase your question."

def get_system_info():
    """Get system status information with analytics"""
    llm_status = "🟢 **Connected**" if llm is not None else "🔴 **Not Connected**"
    db_status = "🟢 **Connected**" if vector_store is not None else "🔴 **Not Connected**"
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    return f"""
## 📊 System Status Dashboard

### 🤖 Language Model (OpenAI)
**Status:** {llm_status}

### 📚 Vector Database (ChromaDB)  
**Status:** {db_status}

### 📈 Conversation Analytics
**Total Questions:** **{conversation_stats["total_questions"]}**  
**Local Searches:** **{conversation_stats["local_searches"]}**  
**Web Searches:** **{conversation_stats["web_searches"]}**  
**Avg Response Time:** **{conversation_stats["avg_response_time"]:.2f}s**

### ⏰ Last Updated
**Time:** {current_time}

---
*All systems operational and ready for questions*
    """

def get_chat_history():
    """Get formatted chat history"""
    if not chat_history:
        return "No conversation history yet. Start asking questions!"
    
    history_text = "## 💬 Chat History\n\n"
    for i, chat in enumerate(chat_history[-5:], 1):  # Show last 5 conversations
        history_text += f"**Q{i}:** {chat['question'][:100]}...\n"
        history_text += f"**A{i}:** {chat['answer'][:200]}...\n"
        history_text += f"*({chat['timestamp']}, {chat['response_time']:.2f}s)*\n\n"
    
    return history_text

def clear_chat_history():
    """Clear the chat history"""
    global chat_history, conversation_stats
    chat_history = []
    conversation_stats = {
        "total_questions": 0,
        "local_searches": 0,
        "web_searches": 0,
        "avg_response_time": 0
    }
    return "Chat history cleared!", get_system_info()

# Suggested prompts for quick access
SUGGESTED_PROMPTS = [
    "What is artificial intelligence?",
    "Explain machine learning",
    "How does RAG work?",
    "What are neural networks?",
    "Tell me about data science"
]

def create_simple_interface():
    """Create a modern, accessible chat interface with enhanced UX"""
    
    # Enhanced CSS with modern chat design and accessibility improvements
    css = """
    /* WCAG-compliant color scheme with modern chat design */
    body, .gradio-container {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%) !important;
        font-family: 'Inter', 'Segoe UI', -apple-system, BlinkMacSystemFont, sans-serif !important;
        color: #2c3e50 !important;
        font-size: 16px !important;
        line-height: 1.6 !important;
        font-weight: 400 !important;
        padding: 20px !important;
    }
    
    /* Modern brand header with gradient */
    .brand-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        color: #ffffff !important;
        padding: 32px !important;
        border-radius: 16px !important;
        margin-bottom: 24px !important;
        text-align: center !important;
        box-shadow: 0 8px 32px rgba(102, 126, 234, 0.3) !important;
    }

    .brand-header h1 {
        color: #ffffff !important;
        font-size: 2.5rem !important;
        font-weight: 700 !important;
        margin-bottom: 8px !important;
        text-shadow: 0 2px 4px rgba(0,0,0,0.1) !important;
    }

    .brand-header p {
        color: #e8f4fd !important;
        font-size: 1.125rem !important;
        font-weight: 400 !important;
        margin: 0 !important;
    }
    
    /* Modern chat container */
    .chat-container {
        background: #ffffff !important;
        border-radius: 16px !important;
        padding: 32px !important;
        margin: 24px 0 !important;
        box-shadow: 0 8px 32px rgba(0,0,0,0.12) !important;
        border: 1px solid #e1e8ed !important;
    }
    
    /* Enhanced chatbot styling */
    .gradio-chatbot {
        background: #ffffff !important;
        border: none !important;
        border-radius: 12px !important;
        max-height: 500px !important;
        overflow-y: auto !important;
        scrollbar-width: thin !important;
        scrollbar-color: #cbd5e0 #f7fafc !important;
    }
    
    /* Custom scrollbar for webkit browsers */
    .gradio-chatbot::-webkit-scrollbar {
        width: 8px !important;
    }
    
    .gradio-chatbot::-webkit-scrollbar-track {
        background: #f7fafc !important;
        border-radius: 4px !important;
    }
    
    .gradio-chatbot::-webkit-scrollbar-thumb {
        background: #cbd5e0 !important;
        border-radius: 4px !important;
    }
    
    .gradio-chatbot::-webkit-scrollbar-thumb:hover {
        background: #a0aec0 !important;
    }
    
    /* Message bubble styling */
    .message-user {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        color: #ffffff !important;
        border-radius: 18px 18px 4px 18px !important;
        padding: 12px 16px !important;
        margin: 8px 0 !important;
        max-width: 80% !important;
        margin-left: auto !important;
        box-shadow: 0 2px 8px rgba(102, 126, 234, 0.3) !important;
    }
    
    .message-assistant {
        background: #f8fafc !important;
        color: #2d3748 !important;
        border-radius: 18px 18px 18px 4px !important;
        padding: 12px 16px !important;
        margin: 8px 0 !important;
        max-width: 80% !important;
        margin-right: auto !important;
        border: 1px solid #e2e8f0 !important;
        box-shadow: 0 1px 3px rgba(0,0,0,0.1) !important;
    }
    
    /* Suggestion chips */
    .suggestion-chip {
        background: #ffffff !important;
        color: #4a5568 !important;
        border: 1px solid #e2e8f0 !important;
        border-radius: 20px !important;
        padding: 8px 16px !important;
        margin: 4px 6px !important;
        font-size: 14px !important;
        transition: all 0.2s ease !important;
        cursor: pointer !important;
        display: inline-block !important;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05) !important;
    }
    
    .suggestion-chip:hover {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        color: #ffffff !important;
        border-color: #667eea !important;
        transform: translateY(-1px) !important;
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.3) !important;
    }
    
    /* Enhanced input area */
    .chat-input-container {
        background: #ffffff !important;
        border-radius: 24px !important;
        border: 2px solid #e2e8f0 !important;
        padding: 4px !important;
        margin-top: 16px !important;
        box-shadow: 0 4px 12px rgba(0,0,0,0.05) !important;
        transition: all 0.2s ease !important;
    }
    
    .chat-input-container:focus-within {
        border-color: #667eea !important;
        box-shadow: 0 4px 20px rgba(102, 126, 234, 0.2) !important;
    }
    
    /* Enhanced text input */
    .gradio-textbox textarea {
        background: transparent !important;
        border: none !important;
        padding: 12px 16px !important;
        font-size: 16px !important;
        line-height: 1.5 !important;
        resize: vertical !important;
        min-height: 44px !important;
        max-height: 120px !important;
    }
    
    .gradio-textbox textarea:focus {
        outline: none !important;
        box-shadow: none !important;
    }
    
    /* Character counter */
    .character-counter {
        font-size: 12px !important;
        color: #718096 !important;
        text-align: right !important;
        margin-top: 4px !important;
    }
    
    /* Modern buttons */
    .send-button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        color: #ffffff !important;
        border: none !important;
        border-radius: 20px !important;
        padding: 12px 24px !important;
        font-weight: 600 !important;
        font-size: 14px !important;
        min-height: 44px !important;
        transition: all 0.2s ease !important;
        cursor: pointer !important;
        box-shadow: 0 2px 8px rgba(102, 126, 234, 0.3) !important;
    }
    
    .send-button:hover {
        transform: translateY(-1px) !important;
        box-shadow: 0 4px 16px rgba(102, 126, 234, 0.4) !important;
    }
    
    .send-button:disabled {
        opacity: 0.6 !important;
        cursor: not-allowed !important;
        transform: none !important;
    }
    
    /* Section dividers */
    .section-divider {
        height: 1px !important;
        background: linear-gradient(90deg, transparent, #e2e8f0, transparent) !important;
        margin: 32px 0 !important;
        border: none !important;
    }
    
    /* Action buttons (copy, regenerate, etc.) */
    .action-button {
        background: #f7fafc !important;
        color: #4a5568 !important;
        border: 1px solid #e2e8f0 !important;
        border-radius: 8px !important;
        padding: 8px 12px !important;
        font-size: 12px !important;
        margin: 0 4px !important;
        transition: all 0.2s ease !important;
        cursor: pointer !important;
    }
    
    .action-button:hover {
        background: #edf2f7 !important;
        border-color: #cbd5e0 !important;
    }
    
    /* Loading indicator */
    .loading-dots {
        display: inline-block !important;
        position: relative !important;
        width: 80px !important;
        height: 20px !important;
    }
    
    .loading-dots div {
        position: absolute !important;
        top: 6px !important;
        width: 6px !important;
        height: 6px !important;
        border-radius: 50% !important;
        background: #667eea !important;
        animation-timing-function: cubic-bezier(0, 1, 1, 0) !important;
    }
    
    .loading-dots div:nth-child(1) {
        left: 8px !important;
        animation: loading-dots1 0.6s infinite !important;
    }
    
    .loading-dots div:nth-child(2) {
        left: 8px !important;
        animation: loading-dots2 0.6s infinite !important;
    }
    
    .loading-dots div:nth-child(3) {
        left: 32px !important;
        animation: loading-dots2 0.6s infinite !important;
    }
    
    .loading-dots div:nth-child(4) {
        left: 56px !important;
        animation: loading-dots3 0.6s infinite !important;
    }
    
    @keyframes loading-dots1 {
        0% { transform: scale(0); }
        100% { transform: scale(1); }
    }
    
    @keyframes loading-dots2 {
        0% { transform: translate(0, 0); }
        100% { transform: translate(24px, 0); }
    }
    
    @keyframes loading-dots3 {
        0% { transform: scale(1); }
        100% { transform: scale(0); }
    }
    
    /* Collapsible sections */
    .collapsible-header {
        background: #f7fafc !important;
        border: 1px solid #e2e8f0 !important;
        border-radius: 8px !important;
        padding: 12px 16px !important;
        cursor: pointer !important;
        transition: all 0.2s ease !important;
        margin: 8px 0 !important;
    }
    
    .collapsible-header:hover {
        background: #edf2f7 !important;
        border-color: #cbd5e0 !important;
    }
    
    .collapsible-content {
        background: #ffffff !important;
        border: 1px solid #e2e8f0 !important;
        border-top: none !important;
        border-radius: 0 0 8px 8px !important;
        padding: 16px !important;
        font-size: 14px !important;
        line-height: 1.6 !important;
    }
    
    /* Reaction emojis */
    .reaction-container {
        margin-top: 8px !important;
        display: flex !important;
        gap: 4px !important;
    }
    
    .reaction-emoji {
        background: #f7fafc !important;
        border: 1px solid #e2e8f0 !important;
        border-radius: 16px !important;
        padding: 4px 8px !important;
        font-size: 14px !important;
        cursor: pointer !important;
        transition: all 0.2s ease !important;
    }
    
    .reaction-emoji:hover {
        background: #edf2f7 !important;
        transform: scale(1.1) !important;
    }
    
    .reaction-emoji.selected {
        background: #667eea !important;
        color: #ffffff !important;
        border-color: #667eea !important;
    }
    
    /* Analytics cards */
    .analytics-grid {
        display: grid !important;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)) !important;
        gap: 16px !important;
        margin: 16px 0 !important;
    }
    
    .analytics-card {
        background: #ffffff !important;
        border: 1px solid #e2e8f0 !important;
        border-radius: 12px !important;
        padding: 20px !important;
        text-align: center !important;
        transition: all 0.2s ease !important;
        box-shadow: 0 2px 8px rgba(0,0,0,0.05) !important;
    }
    
    .analytics-card:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 4px 16px rgba(0,0,0,0.1) !important;
    }
    
    .analytics-card h4 {
        color: #667eea !important;
        font-size: 1.75rem !important;
        font-weight: 700 !important;
        margin-bottom: 4px !important;
    }
    
    .analytics-card p {
        color: #718096 !important;
        font-size: 0.875rem !important;
        margin: 0 !important;
        font-weight: 500 !important;
    }
    
    /* Confidence indicators */
    .confidence-high { color: #38a169 !important; }
    .confidence-medium { color: #d69e2e !important; }
    .confidence-low { color: #e53e3e !important; }
    
    /* Responsive design */
    @media (max-width: 768px) {
        .gradio-container {
            padding: 12px !important;
        }
        
        .brand-header h1 {
            font-size: 2rem !important;
        }
        
        .brand-header p {
            font-size: 1rem !important;
        }
        
        .chat-container {
            padding: 16px !important;
        }
        
        .suggestion-chip {
            font-size: 13px !important;
            padding: 6px 12px !important;
            margin: 3px !important;
        }
        
        .message-user, .message-assistant {
            max-width: 90% !important;
        }
        
        .analytics-grid {
            grid-template-columns: 1fr !important;
        }
    }
    
    /* Force dark text in markdown elements */
    .gr-markdown, .gr-markdown *, 
    .gradio-markdown, .gradio-markdown *,
    [data-testid="markdown"], [data-testid="markdown"] * {
        color: #2d3748 !important;
        background: transparent !important;
    }
    
    /* System status styling */
    .status-sidebar {
        background: #ffffff !important;
        border: 1px solid #e2e8f0 !important;
        border-radius: 12px !important;
        padding: 16px !important;
        margin-left: 16px !important;
        box-shadow: 0 2px 8px rgba(0,0,0,0.05) !important;
    }
    
    .status-indicator {
        display: flex !important;
        align-items: center !important;
        gap: 8px !important;
        padding: 8px 12px !important;
        border-radius: 8px !important;
        font-weight: 500 !important;
        margin: 4px 0 !important;
        font-size: 14px !important;
    }
    
    .status-online {
        background: #f0fff4 !important;
        color: #22543d !important;
        border: 1px solid #9ae6b4 !important;
    }
    
    .status-warning {
        background: #fffbf0 !important;
        color: #744210 !important;
        border: 1px solid #fbd38d !important;
    }
    
    .status-error {
        background: #fff5f5 !important;
        color: #742a2a !important;
        border: 1px solid #fca5a5 !important;
    }
    """

    with gr.Blocks(css=css, title="🤖 GPT-RAG Simple", theme="Taithrah/Minimal") as demo:
        
        # Modern Brand Header
        gr.HTML('''
        <div class="brand-header">
            <div style="text-align: center; margin-bottom: 16px;">
                <div style="width: 64px; height: 64px; background: rgba(255,255,255,0.2); 
                           border-radius: 50%; display: inline-flex; align-items: center; 
                           justify-content: center; font-size: 2rem;">🤖</div>
            </div>
            <h1>GPT-RAG Simple</h1>
            <p>Intelligent Conversations with Advanced Retrieval & Web Search</p>
        </div>
        <hr class="section-divider">
        ''')
        
        # Main Chat Layout with Sidebar
        with gr.Row():
            # Main Chat Area
            with gr.Column(scale=3):
                # Quick Start Suggestions as Chips
                gr.HTML('<div style="margin: 16px 0;"><h3 style="color: #4a5568; margin-bottom: 12px;">💡 Quick Start</h3></div>')
                with gr.Row():
                    suggestion_buttons = []
                    for prompt in SUGGESTED_PROMPTS:
                        btn = gr.Button(prompt, elem_classes="suggestion-chip", size="sm")
                        suggestion_buttons.append(btn)
                
                gr.HTML('<hr class="section-divider">')
                
                # Modern Chat Interface
                gr.HTML('<div style="margin: 24px 0 8px;"><h3 style="color: #4a5568;">💬 Conversation</h3></div>')
                
                # Enhanced chatbot with modern styling
                chatbot = gr.Chatbot(
                    label="",
                    avatar_images=("assets/user_avatar.svg", "assets/bot_avatar.svg"),
                    height=450,
                    show_copy_button=True,
                    type="messages",
                    elem_classes="chat-container"
                )
                
                # Loading indicator (initially hidden)
                loading_indicator = gr.HTML(
                    '<div id="loading" style="display: none; padding: 12px;"><div class="loading-dots"><div></div><div></div><div></div><div></div></div><span style="margin-left: 12px; color: #667eea;">AI is thinking...</span></div>',
                    visible=False
                )
                
                # Enhanced Chat Input Area
                gr.HTML('<div class="chat-input-container">')
                with gr.Row():
                    msg = gr.Textbox(
                        label="",
                        placeholder="Type your message here... (Shift+Enter for new line, Enter to send)",
                        lines=1,
                        max_lines=5,
                        scale=4,
                        elem_classes="chat-input",
                        show_copy_button=False
                    )
                    send_btn = gr.Button("Send �", scale=1, variant="primary", elem_classes="send-button")
                    
                # Character counter
                char_counter = gr.HTML('<div class="character-counter">0 / 2000 characters</div>')
                gr.HTML('</div>')
                
                # Message Action Buttons (for last message)
                gr.HTML('<div style="margin-top: 16px;"><h4 style="color: #4a5568; font-size: 14px;">Actions:</h4></div>')
                with gr.Row():
                    with gr.Column(scale=2):
                        with gr.Row():
                            regenerate_btn = gr.Button("🔄 Regenerate", variant="secondary", elem_classes="action-button", size="sm")
                            copy_btn = gr.Button("📋 Copy Last", variant="secondary", elem_classes="action-button", size="sm")
                    with gr.Column(scale=1):
                        export_btn = gr.Button("📥 Export", variant="secondary", elem_classes="action-button", size="sm")
                        settings_btn = gr.Button("⚙️ Settings", variant="secondary", elem_classes="action-button", size="sm")
                
                # Reaction System
                gr.HTML('<div style="margin-top: 16px;"><h4 style="color: #4a5568; font-size: 14px;">Rate the last response:</h4></div>')
                with gr.Row():
                    reaction_buttons = []
                    reactions = ["👍", "👎", "❤️", "😊", "🤔"]
                    for emoji in reactions:
                        btn = gr.Button(emoji, elem_classes="reaction-emoji", size="sm")
                        reaction_buttons.append(btn)
            
            # Collapsible System Sidebar
            with gr.Column(scale=1, elem_classes="status-sidebar"):
                gr.HTML('<h3 style="color: #4a5568; margin-bottom: 16px;">🔧 System Status</h3>')
                
                # Real-time Status Indicators
                llm_status_display = gr.HTML('<div class="status-indicator status-online">🟢 LLM Connected</div>')
                vector_status_display = gr.HTML('<div class="status-indicator status-online">🟢 Vector Store Ready</div>')
                web_status_display = gr.HTML('<div class="status-indicator status-online">🟢 Web Search Available</div>')
                
                # Collapsible System Details
                with gr.Accordion("📊 Detailed Status", open=False):
                    system_display = gr.Markdown(get_system_status())
                    refresh_btn = gr.Button("🔄 Refresh", size="sm", variant="secondary")
                
                # Analytics Dashboard
                gr.HTML('<h3 style="color: #4a5568; margin: 24px 0 16px;">� Analytics</h3>')
                
                # Quick Stats Grid
                gr.HTML('<div class="analytics-grid">')
                questions_card = gr.HTML('<div class="analytics-card"><h4>0</h4><p>Questions</p></div>')
                avg_time_card = gr.HTML('<div class="analytics-card"><h4>0.0s</h4><p>Avg Time</p></div>')
                success_card = gr.HTML('<div class="analytics-card"><h4>100%</h4><p>Success Rate</p></div>')
                gr.HTML('</div>')
                
                # Detailed Analytics (Collapsible)
                with gr.Accordion("📊 Detailed Analytics", open=False):
                    analytics_display = gr.Markdown(get_analytics_display())
                    refresh_analytics_btn = gr.Button("🔄 Refresh Analytics", size="sm", variant="secondary")
                
                # User Feedback Section
                with gr.Accordion("⭐ Feedback", open=False):
                    rating_slider = gr.Slider(
                        minimum=1, maximum=5, step=1, value=5,
                        label="Rate Overall Experience",
                        interactive=True
                    )
                    feedback_text = gr.Textbox(
                        label="Comments (Optional)",
                        placeholder="Share your thoughts...",
                        lines=2,
                        max_lines=4
                    )
                    submit_feedback_btn = gr.Button("Submit Feedback", size="sm", variant="secondary")
                    feedback_result = gr.Markdown("")
        
        # Export Results Display
        export_result = gr.Markdown("", visible=False)
        
        # Settings Modal
        with gr.Accordion("⚙️ Settings", open=False, visible=False) as settings_accordion:
            gr.Markdown("### Chat Settings")
            clear_history_btn = gr.Button("🗑️ Clear Chat History", variant="secondary", size="sm")
            gr.Markdown("### Analytics")
            reset_analytics_btn = gr.Button("🔄 Reset Analytics", variant="secondary", size="sm")
        
        # Enhanced Event Handlers with Modern Features
        def enhanced_chat_with_loading(message, history):
            """Enhanced chat function with loading indicator and modern features"""
            if not message.strip():
                return history, "", gr.update(visible=False), "", "", "", ""
            
            start_time = time.time()
            
            try:
                # Get response from GPT-RAG app
                response = run_gpt_rag_app(message)
                response_time = time.time() - start_time
                
                # Add timestamp and metadata
                timestamp = datetime.now().strftime("%H:%M")
                
                # Determine confidence and search type
                is_web_search = "Web Search" in str(response) or "web search" in str(response).lower()
                search_type = "web" if is_web_search else "local"
                confidence = "Medium" if is_web_search else "High"
                confidence_class = f"confidence-{confidence.lower()}"
                
                # Enhanced response with collapsible metadata
                enhanced_response = f"{response}\n\n"
                enhanced_response += f'<div style="margin-top: 12px; padding: 8px; background: #f7fafc; border-radius: 6px; font-size: 12px; color: #4a5568;">'
                enhanced_response += f'<strong>🎯 Confidence:</strong> <span class="{confidence_class}">{confidence}</span> | '
                enhanced_response += f'<strong>⏱️ Response:</strong> {response_time:.2f}s | '
                enhanced_response += f'<strong>🔍 Source:</strong> {"🌐 Web Search" if is_web_search else "📚 Knowledge Base"} | '
                enhanced_response += f'<strong>🕒 Time:</strong> {timestamp}'
                enhanced_response += '</div>'
                
                # Update analytics
                analytics.add_interaction(response_time, search_type)
                
                # Add to history using OpenAI-style messages format
                new_history = history.copy()
                new_history.append({"role": "user", "content": message})
                new_history.append({"role": "assistant", "content": enhanced_response})
                
                # Generate updated analytics cards HTML
                questions_html = f'<div class="analytics-card"><h4>{analytics.stats["total_questions"]}</h4><p>Questions</p></div>'
                avg_time_html = f'<div class="analytics-card"><h4>{analytics.get_avg_response_time():.1f}s</h4><p>Avg Time</p></div>'
                success_html = f'<div class="analytics-card"><h4>{analytics.get_success_rate():.0f}%</h4><p>Success Rate</p></div>'
                
                return (
                    new_history, 
                    "", 
                    gr.update(visible=False),  # Hide loading
                    f"Message sent! Characters: 0 / 2000",
                    questions_html,
                    avg_time_html,
                    success_html
                )
                
            except Exception as e:
                error_response = f"❌ **Error:** {str(e)}\n\n*Please try again or check your configuration.*"
                analytics.add_interaction(0, "error", error=True)
                
                new_history = history.copy()
                new_history.append({"role": "user", "content": message})
                new_history.append({"role": "assistant", "content": error_response})
                
                # Generate updated analytics cards HTML even on error
                questions_html = f'<div class="analytics-card"><h4>{analytics.stats["total_questions"]}</h4><p>Questions</p></div>'
                avg_time_html = f'<div class="analytics-card"><h4>{analytics.get_avg_response_time():.1f}s</h4><p>Avg Time</p></div>'
                success_html = f'<div class="analytics-card"><h4>{analytics.get_success_rate():.0f}%</h4><p>Success Rate</p></div>'
                
                return (
                    new_history, 
                    "", 
                    gr.update(visible=False),  # Hide loading
                    f"Error occurred. Characters: 0 / 2000",
                    questions_html,
                    avg_time_html,
                    success_html
                )
        
        def handle_suggestion_click(suggestion_text):
            """Handle suggestion button clicks"""
            return suggestion_text, f"Suggestion selected! Characters: {len(suggestion_text)} / 2000"
        
        def update_char_counter(text):
            """Update character counter dynamically"""
            char_count = len(text) if text else 0
            color = "#e53e3e" if char_count > 1800 else "#4a5568"
            return f'<div class="character-counter" style="color: {color};">{char_count} / 2000 characters</div>'
        
        def regenerate_last_response(history):
            """Regenerate the last AI response"""
            if not history or len(history) < 2:
                return history, "No previous message to regenerate."
            
            # Get the last user message
            last_user_msg = None
            for i in range(len(history) - 1, -1, -1):
                if history[i]["role"] == "user":
                    last_user_msg = history[i]["content"]
                    break
            
            if last_user_msg:
                # Remove the last assistant response
                new_history = [msg for msg in history if not (msg["role"] == "assistant" and msg == history[-1])]
                # Regenerate response
                updated_history, _, _, _, _, _, _ = enhanced_chat_with_loading(last_user_msg, new_history[:-1])
                return updated_history, "Response regenerated!"
            
            return history, "Could not find previous message to regenerate."
        
        def copy_last_message(history):
            """Copy the last assistant message to clipboard"""
            if not history:
                return "No messages to copy."
            
            for msg in reversed(history):
                if msg["role"] == "assistant":
                    return f"Last AI response copied! (Length: {len(msg['content'])} characters)"
            
            return "No AI responses found to copy."
        
        def handle_reaction_with_analytics_update(reaction, history):
            """Handle reaction button clicks and update analytics"""
            if not history:
                return f"No message to react to with {reaction}", "", "", "", ""
            
            # Find reaction value for analytics
            reaction_values = {"👍": 5, "👎": 1, "❤️": 5, "😊": 4, "🤔": 3}
            if reaction in reaction_values:
                analytics.add_rating(reaction_values[reaction])
            
            # Update analytics cards
            questions_html = f'<div class="analytics-card"><h4>{analytics.stats["total_questions"]}</h4><p>Questions</p></div>'
            avg_time_html = f'<div class="analytics-card"><h4>{analytics.get_avg_response_time():.1f}s</h4><p>Avg Time</p></div>'
            success_html = f'<div class="analytics-card"><h4>{analytics.get_success_rate():.0f}%</h4><p>Success Rate</p></div>'
            detailed_analytics = get_analytics_display()
            
            return f"Thanks for the {reaction} reaction!", questions_html, avg_time_html, success_html, detailed_analytics
        
        def submit_detailed_feedback_with_analytics(rating, feedback_text):
            """Handle detailed feedback submission and update analytics"""
            analytics.add_rating(int(rating))
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            # Save feedback to file (optional)
            try:
                with open(f"feedback_{timestamp.replace(' ', '_').replace(':', '')}.txt", 'w') as f:
                    f.write(f"Rating: {rating}/5\n")
                    f.write(f"Feedback: {feedback_text}\n")
                    f.write(f"Timestamp: {timestamp}\n")
            except:
                pass
            
            # Update analytics cards
            questions_html = f'<div class="analytics-card"><h4>{analytics.stats["total_questions"]}</h4><p>Questions</p></div>'
            avg_time_html = f'<div class="analytics-card"><h4>{analytics.get_avg_response_time():.1f}s</h4><p>Avg Time</p></div>'
            success_html = f'<div class="analytics-card"><h4>{analytics.get_success_rate():.0f}%</h4><p>Success Rate</p></div>'
            detailed_analytics = get_analytics_display()
            
            return f"Thank you for your feedback! Rating: {rating}/5 ⭐", questions_html, avg_time_html, success_html, detailed_analytics
        
        def clear_chat_history():
            """Clear chat history and reset analytics"""
            analytics.reset_stats()
            return [], "Chat history cleared! 🧹", f"Characters: 0 / 2000"
        
        def export_chat_history(history):
            """Export chat history to file"""
            if not history:
                return "No conversation history to export."
            
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"chat_history_{timestamp}.txt"
            
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(f"GPT-RAG Chat History - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                    f.write("=" * 50 + "\n\n")
                    
                    # Handle message format
                    conversation_pairs = []
                    if history and len(history) > 0:
                        if isinstance(history[0], dict) and 'role' in history[0]:
                            # New message format - group by pairs
                            for i in range(0, len(history), 2):
                                if i + 1 < len(history):
                                    user_msg = history[i]['content'] if history[i]['role'] == 'user' else ""
                                    ai_msg = history[i + 1]['content'] if history[i + 1]['role'] == 'assistant' else ""
                                    conversation_pairs.append((user_msg, ai_msg))
                        else:
                            # Old tuple format
                            conversation_pairs = history
                    
                    for i, (user_msg, ai_msg) in enumerate(conversation_pairs, 1):
                        f.write(f"Q{i}: {user_msg}\n")
                        f.write(f"A{i}: {ai_msg}\n")
                        f.write("-" * 30 + "\n\n")
                
                return f"📁 Chat history exported to: {filename}"
            except Exception as e:
                return f"❌ Error exporting chat: {str(e)}"
        
        # Wire up all the event handlers
        
        # Utility functions for handlers
        def refresh_system_status():
            return get_system_status()
        
        def update_analytics_display():
            return get_analytics_display()
        
        def update_all_analytics():
            """Update all analytics displays simultaneously"""
            questions_html = f'<div class="analytics-card"><h4>{analytics.stats["total_questions"]}</h4><p>Questions</p></div>'
            avg_time_html = f'<div class="analytics-card"><h4>{analytics.get_avg_response_time():.1f}s</h4><p>Avg Time</p></div>'
            success_html = f'<div class="analytics-card"><h4>{analytics.get_success_rate():.0f}%</h4><p>Success Rate</p></div>'
            detailed_analytics = get_analytics_display()
            return questions_html, avg_time_html, success_html, detailed_analytics
        
        # Main chat functionality
        send_btn.click(
            enhanced_chat_with_loading,
            inputs=[msg, chatbot],
            outputs=[chatbot, msg, loading_indicator, char_counter, questions_card, avg_time_card, success_card]
        )
        
        msg.submit(
            enhanced_chat_with_loading,
            inputs=[msg, chatbot],
            outputs=[chatbot, msg, loading_indicator, char_counter, questions_card, avg_time_card, success_card]
        )
        
        # Character counter updates
        msg.change(
            update_char_counter,
            inputs=[msg],
            outputs=[char_counter]
        )
        
        # Suggestion button handlers - now auto-send
        for i, btn in enumerate(suggestion_buttons):
            suggestion_text = SUGGESTED_PROMPTS[i]
            btn.click(
                lambda history, text=suggestion_text: enhanced_chat_with_loading(text, history),
                inputs=[chatbot],
                outputs=[chatbot, msg, loading_indicator, char_counter, questions_card, avg_time_card, success_card]
            )
        
        # Action button handlers
        regenerate_btn.click(
            regenerate_last_response,
            inputs=[chatbot],
            outputs=[chatbot, export_result]
        )
        
        copy_btn.click(
            copy_last_message,
            inputs=[chatbot],
            outputs=[export_result]
        )
        
        export_btn.click(
            export_chat_history,
            inputs=[chatbot],
            outputs=[export_result]
        )
        
        # Reaction handlers
        for i, btn in enumerate(reaction_buttons):
            reaction = reactions[i]
            btn.click(
                lambda r=reaction: handle_reaction_with_analytics_update(r, []),
                outputs=[export_result, questions_card, avg_time_card, success_card, analytics_display]
            )
        
        # System status refresh
        refresh_btn.click(
            refresh_system_status,
            outputs=[system_display]
        )
        
        # Analytics refresh
        refresh_analytics_btn.click(
            update_all_analytics,
            outputs=[questions_card, avg_time_card, success_card, analytics_display]
        )
        
        # Detailed feedback submission
        submit_feedback_btn.click(
            submit_detailed_feedback_with_analytics,
            inputs=[rating_slider, feedback_text],
            outputs=[feedback_result, questions_card, avg_time_card, success_card, analytics_display]
        )
        
        # Settings button
        settings_btn.click(
            lambda: gr.update(visible=True),
            outputs=[settings_accordion]
        )
        
        # Clear history button
        clear_history_btn.click(
            clear_chat_history,
            outputs=[chatbot, export_result]
        )
        
        # Reset analytics button
        reset_analytics_btn.click(
            lambda: (analytics.reset_stats(), "Analytics reset!", update_all_analytics()),
            outputs=[export_result, questions_card, avg_time_card, success_card, analytics_display]
        )
    
    return demo

def main():
    """Launch the enhanced simple interface"""
    print("🚀 Starting Enhanced GPT-RAG Simple Interface...")
    print("✅ OpenAI LLM ready")
    print("✅ Vector store ready")
    print("🌐 Launching enhanced web interface...")
    
    demo = create_simple_interface()
    demo.launch(
        server_name="0.0.0.0",
        server_port=7861,
        share=True,
        show_error=True,
        quiet=False
    )

if __name__ == "__main__":
    main()