# Deployment Guide

## HuggingFace Spaces Deployment

### Step 1: Create a HuggingFace Space

1. Go to [HuggingFace Spaces](https://huggingface.co/spaces)
2. Click "Create new Space"
3. Fill in the details:
   - **Space name**: `customer-support-chatbot` (or your preferred name)
   - **SDK**: `Gradio`
   - **SDK version**: `4.0.0`
   - **Hardware**: `CPU Basic` (free tier is sufficient)
   - **Visibility**: Public or Private

### Step 2: Upload Files

Upload the following files to your Space:

- `app.py` - Main application
- `chatbot.py` - Chatbot logic
- `mcp_client.py` - MCP client
- `llm_handler.py` - LLM handler
- `auth.py` - Authentication module
- `requirements.txt` - Dependencies
- `README.md` - Documentation

### Step 3: Configure Environment Variables

1. Go to your Space settings
2. Navigate to "Variables and secrets"
3. Add the following environment variables:

   - **GROQ_API_KEY**: Your Groq API key (get it from [console.groq.com](https://console.groq.com))
   - **MCP_SERVER_URL**: `https://vipfapwm3x.us-east-1.awsapprunner.com/mcp` (optional, this is the default)

### Step 4: Deploy

1. The Space will automatically build when you push files
2. Wait for the build to complete (usually 2-5 minutes)
3. Your chatbot will be available at: `https://huggingface.co/spaces/<your-username>/<space-name>`

### Step 5: Test

1. Open your deployed Space
2. Use test credentials to login:
   - Email: `donaldgarcia@example.net`
   - PIN: `7912`
3. Try asking questions like:
   - "Show me available monitors"
   - "Search for printers"
   - "Show my orders"

## Local Testing

### Prerequisites

- Python 3.8 or higher
- pip

### Setup

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Create `.env` file:
   ```bash
   cp .env.example .env
   ```

4. Add your Groq API key to `.env`:
   ```
   GROQ_API_KEY=your_key_here
   ```

5. Run the application:
   ```bash
   python app.py
   ```

6. Open `http://localhost:7860` in your browser

## Troubleshooting

### Issue: "GROQ_API_KEY not set"

**Solution**: Make sure you've set the `GROQ_API_KEY` environment variable in your HuggingFace Space settings or `.env` file.

### Issue: "MCP Server connection error"

**Solution**: 
- Check that the MCP server URL is correct
- Verify the server is accessible (it should be publicly accessible)
- Check HuggingFace Space logs for network errors

### Issue: "Authentication failed"

**Solution**: 
- Verify you're using the correct test credentials
- Check that the email format is correct
- Ensure PIN is exactly 4 digits

### Issue: Build fails on HuggingFace

**Solution**:
- Check that all required files are uploaded
- Verify `requirements.txt` has all dependencies
- Check the build logs for specific error messages

## Getting a Groq API Key

1. Go to [console.groq.com](https://console.groq.com)
2. Sign up or log in
3. Navigate to API Keys section
4. Create a new API key
5. Copy the key and add it to your environment variables

## Cost Considerations

- **Groq API**: Very cost-effective, pay-per-use pricing
- **HuggingFace Spaces**: Free tier available, paid tiers for more resources
- **MCP Server**: Provided by the company, no cost

The chatbot uses Groq's `llama-3.1-8b-instant` model which is optimized for speed and cost-effectiveness.

