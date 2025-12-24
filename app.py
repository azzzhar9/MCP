"""Main Gradio application for Customer Support Chatbot"""
import gradio as gr
import os
import uuid
from dotenv import load_dotenv
from chatbot import Chatbot

# Load environment variables
load_dotenv()

# Initialize chatbot
chatbot = Chatbot()

# Store sessions
sessions = {}

def get_session_id(email: str) -> str:
    """Get or create session ID for user"""
    if email not in sessions:
        sessions[email] = str(uuid.uuid4())
    return sessions[email]

def login(email: str, pin: str):
    """Handle customer login"""
    if not email or not pin:
        return "Please enter both email and PIN.", gr.update(visible=True), gr.update(visible=False), gr.update(value="")
    
    success, message = chatbot.authenticate_customer(email, pin)
    
    if success:
        session_id = get_session_id(email)
        return (
            f"✓ {message}",
            gr.update(visible=False),  # Hide login
            gr.update(visible=True),   # Show chat
            gr.update(value="")        # Clear PIN
        )
    else:
        return (
            f"✗ {message}",
            gr.update(visible=True),   # Keep login visible
            gr.update(visible=False),  # Hide chat
            gr.update(value="")        # Clear PIN
        )

def chat(message: str, history: list, email: str):
    """Handle chat messages"""
    if not message or not message.strip():
        return history, ""
    
    if not email or not chatbot.auth.is_authenticated(email):
        history.append([message, "Please login first using your email and PIN to start chatting."])
        return history, ""
    
    session_id = get_session_id(email)

    try:
        # Convert Gradio history to LLM message format
        llm_history = chatbot.llm_handler.convert_gradio_history(history)
        # Pass converted history to process_message
        response = chatbot.process_message(message, email, session_id, llm_history)
        # Update history
        history.append([message, response])
    except Exception as e:
        # Handle unexpected errors gracefully
        error_msg = str(e)
        if "timeout" in error_msg.lower():
            response = "I'm having trouble processing your request right now. Please try again in a moment."
        elif "API" in error_msg or "key" in error_msg.lower():
            response = "Service temporarily unavailable. Please try again later."
        else:
            response = "I encountered an unexpected error. Please try rephrasing your question or try again later."
        history.append([message, response])

    return history, ""

def logout(email: str):
    """Handle logout"""
    if email:
        chatbot.auth.logout(email)
        if email in sessions:
            session_id = sessions[email]
            chatbot.clear_session(session_id)
            del sessions[email]
    
    return (
        "",  # Clear email
        "",  # Clear PIN
        "Logged out successfully.",
        gr.update(visible=True),   # Show login
        gr.update(visible=False),  # Hide chat
        []   # Clear chat history
    )

# Create Gradio interface
with gr.Blocks(title="Customer Support Chatbot") as demo:
    gr.Markdown(
        """
        # 🖥️ Computer Products Customer Support
        
        Welcome! Please login with your email and PIN to get started.
        """
    )
    
    with gr.Row():
        with gr.Column(scale=1):
            gr.Markdown("### Login")
            email_input = gr.Textbox(
                label="Email",
                placeholder="your.email@example.com",
                type="text"
            )
            pin_input = gr.Textbox(
                label="PIN",
                placeholder="1234",
                type="password",
                max_lines=1
            )
            login_btn = gr.Button("Login", variant="primary")
            logout_btn = gr.Button("Logout", variant="secondary")
            status_text = gr.Markdown("")
        
        with gr.Column(scale=2, visible=False) as chat_column:
            gr.Markdown("### Chat with Support")
            chatbot_ui = gr.Chatbot(
                label="Conversation",
                height=500
            )
            msg_input = gr.Textbox(
                label="Message",
                placeholder="Type your message here...",
                show_label=False,
                container=False
            )
            send_btn = gr.Button("Send", variant="primary")
            clear_btn = gr.Button("Clear Chat")
    
    # Event handlers
    login_btn.click(
        fn=login,
        inputs=[email_input, pin_input],
        outputs=[status_text, gr.Column(visible=True), chat_column, pin_input]
    )
    
    msg_input.submit(
        fn=chat,
        inputs=[msg_input, chatbot_ui, email_input],
        outputs=[chatbot_ui, msg_input]
    )
    
    send_btn.click(
        fn=chat,
        inputs=[msg_input, chatbot_ui, email_input],
        outputs=[chatbot_ui, msg_input]
    )
    
    clear_btn.click(
        fn=lambda: ([], ""),
        outputs=[chatbot_ui, msg_input]
    )
    
    logout_btn.click(
        fn=logout,
        inputs=[email_input],
        outputs=[email_input, pin_input, status_text, gr.Column(visible=True), chat_column, chatbot_ui]
    )
    
    # Add some example queries
    gr.Markdown(
        """
        ### 💡 Example Queries:
        - "Show me available monitors"
        - "Search for printers"
        - "What is the price of MON-0054?"
        - "Show my orders"
        - "What's the status of my order?"
        """
    )

if __name__ == "__main__":
    # Check for required environment variables
    if not os.getenv("GROQ_API_KEY"):
        print("Warning: GROQ_API_KEY not set. Please set it in your .env file or environment variables.")
    
    # Launch the app
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.getenv("GRADIO_SERVER_PORT", 7860)),
        share=False,
        theme=gr.themes.Soft()
    )

