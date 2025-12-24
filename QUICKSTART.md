# Quick Start Guide

## For Local Testing

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set environment variable:**
   ```bash
   # Windows PowerShell
   $env:GROQ_API_KEY="your_groq_api_key_here"
   
   # Linux/Mac
   export GROQ_API_KEY="your_groq_api_key_here"
   ```

3. **Run the app:**
   ```bash
   python app.py
   ```

4. **Open browser:**
   Navigate to `http://localhost:7860`

5. **Login with test credentials:**
   - Email: `donaldgarcia@example.net`
   - PIN: `7912`

## For HuggingFace Spaces

1. **Create a new Space** on HuggingFace with Gradio SDK

2. **Upload all files:**
   - app.py
   - chatbot.py
   - mcp_client.py
   - llm_handler.py
   - auth.py
   - requirements.txt
   - README.md

3. **Add environment variable:**
   - Go to Settings → Variables and secrets
   - Add `GROQ_API_KEY` with your Groq API key

4. **Wait for build** (2-5 minutes)

5. **Test your deployed chatbot!**

## Getting a Groq API Key

1. Visit [console.groq.com](https://console.groq.com)
2. Sign up or log in
3. Create an API key
4. Copy and use it in your environment variables

## Test Queries

Once logged in, try:
- "Show me available monitors"
- "Search for printers"
- "What is the price of MON-0054?"
- "Show my orders"
- "What's the status of my order?"

