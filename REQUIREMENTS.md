# Project Requirements to Run

## ✅ What's Already Installed

- ✅ Python 3.13.9
- ✅ All Python dependencies (gradio, groq, requests, python-dotenv)
- ✅ All project files (app.py, chatbot.py, mcp_client.py, etc.)

## ❌ What You Need to Provide

### 1. Groq API Key (REQUIRED)

**Why:** The chatbot uses Groq's LLM API to generate responses.

**How to get it:**
1. Go to [console.groq.com](https://console.groq.com)
2. Sign up or log in (it's free)
3. Navigate to "API Keys" section
4. Click "Create API Key"
5. Copy the key

**How to set it:**

**Option A: Environment Variable (Recommended)**
```powershell
# Windows PowerShell
$env:GROQ_API_KEY="your_api_key_here"
python app.py
```

**Option B: Create .env file**
1. Create a file named `.env` in the project directory
2. Add this line:
   ```
   GROQ_API_KEY=your_api_key_here
   ```
3. Run: `python app.py`

**Option C: Set in HuggingFace Spaces (for deployment)**
- Go to Space Settings → Variables and secrets
- Add `GROQ_API_KEY` with your key

### 2. MCP Server URL (OPTIONAL)

The MCP server URL is already set as default:
- Default: `https://vipfapwm3x.us-east-1.awsapprunner.com/mcp`

You only need to change this if the server URL changes. You can set it in `.env`:
```
MCP_SERVER_URL=https://vipfapwm3x.us-east-1.awsapprunner.com/mcp
```

## 🚀 Quick Start

1. **Get Groq API Key** from [console.groq.com](https://console.groq.com)

2. **Set the API key:**
   ```powershell
   $env:GROQ_API_KEY="your_key_here"
   ```

3. **Run the app:**
   ```powershell
   python app.py
   ```

4. **Open browser:**
   - Navigate to: `http://localhost:7860`

5. **Login with test credentials:**
   - Email: `donaldgarcia@example.net`
   - PIN: `7912`

## 📋 Test Credentials

You can use any of these test accounts:

| Email | PIN |
|-------|-----|
| donaldgarcia@example.net | 7912 |
| michellejames@example.com | 1520 |
| laurahenderson@example.org | 1488 |
| spenceamanda@example.org | 2535 |
| glee@example.net | 4582 |
| williamsthomas@example.net | 4811 |
| justin78@example.net | 9279 |
| jason31@example.com | 1434 |
| samuel81@example.com | 4257 |
| williamleon@example.net | 9928 |

## ⚠️ Common Issues

### Error: "GROQ_API_KEY environment variable is required"
**Solution:** Set the API key using one of the methods above.

### Error: "Network error" or "MCP connection error"
**Solution:** 
- Check your internet connection
- Verify the MCP server URL is correct
- The server should be publicly accessible

### Error: "Authentication failed"
**Solution:**
- Make sure you're using the correct test credentials
- Email format must be exact (case-sensitive)
- PIN must be exactly 4 digits

## 💰 Cost Information

- **Groq API**: Free tier available, very cost-effective pay-per-use
- **MCP Server**: Provided by company, no cost
- **HuggingFace Spaces**: Free tier available for deployment

The chatbot uses Groq's `llama-3.1-8b-instant` model which is optimized for speed and low cost.

