# HuggingFace Spaces Deployment Checklist

## Pre-Deployment

### 1. Verify All Files
- [ ] `app.py` - Main application file
- [ ] `chatbot.py` - Chatbot logic
- [ ] `mcp_client.py` - MCP client
- [ ] `llm_handler.py` - LLM handler
- [ ] `auth.py` - Authentication
- [ ] `requirements.txt` - Dependencies
- [ ] `README.md` - Documentation (with HuggingFace config)

### 2. Test Locally
- [ ] Application runs without errors
- [ ] Login works with test credentials
- [ ] Chat functionality works
- [ ] MCP server calls succeed
- [ ] Error handling works

### 3. Environment Variables
- [ ] `GROQ_API_KEY` - Your Groq API key
- [ ] `MCP_SERVER_URL` - MCP server URL (optional, has default)

---

## Deployment Steps

### Step 1: Create HuggingFace Space

1. Go to [HuggingFace Spaces](https://huggingface.co/spaces)
2. Click "Create new Space"
3. Fill in details:
   - **Space name**: `customer-support-chatbot` (or your choice)
   - **SDK**: `Gradio`
   - **SDK version**: `4.0.0`
   - **Hardware**: `CPU Basic` (free tier)
   - **Visibility**: `Public`
4. Click "Create Space"

### Step 2: Upload Files

**Method 1: Web UI**
1. Go to "Files and versions" tab
2. Click "Add file" → "Upload file"
3. Upload each file:
   - `app.py`
   - `chatbot.py`
   - `mcp_client.py`
   - `llm_handler.py`
   - `auth.py`
   - `requirements.txt`
   - `README.md`

**Method 2: Git (Recommended)**
```bash
# Clone the Space repository
git clone https://huggingface.co/spaces/YOUR_USERNAME/customer-support-chatbot
cd customer-support-chatbot

# Copy your files
cp /path/to/your/project/*.py .
cp /path/to/your/project/requirements.txt .
cp /path/to/your/project/README.md .

# Commit and push
git add .
git commit -m "Initial deployment"
git push
```

### Step 3: Configure Environment Variables

1. Go to Space Settings
2. Navigate to "Variables and secrets"
3. Click "New variable"
4. Add:
   - **Name**: `GROQ_API_KEY`
   - **Value**: Your Groq API key
   - **Type**: Secret
5. Click "Add variable"
6. (Optional) Add `MCP_SERVER_URL` if you want to override default

### Step 4: Wait for Build

1. Go to "Logs" tab
2. Watch the build process
3. Wait for "Your Space is built!" message
4. Usually takes 2-5 minutes

### Step 5: Test Deployment

1. Go to your Space URL: `https://huggingface.co/spaces/YOUR_USERNAME/customer-support-chatbot`
2. Test login with test credentials
3. Test chat functionality
4. Verify MCP integration works
5. Test error handling

---

## Post-Deployment

### Verification Checklist

- [ ] Space is accessible publicly
- [ ] Application loads without errors
- [ ] Login works
- [ ] Chat works
- [ ] MCP server calls succeed
- [ ] Error messages are user-friendly
- [ ] UI is responsive

### Common Issues

**Issue: Build fails**
- Check `requirements.txt` syntax
- Verify all dependencies are listed
- Check Python version compatibility

**Issue: Application crashes**
- Check logs in "Logs" tab
- Verify environment variables are set
- Check for import errors

**Issue: API errors**
- Verify `GROQ_API_KEY` is set correctly
- Check API key has available quota
- Verify network connectivity

**Issue: MCP connection fails**
- Verify MCP server URL is correct
- Check MCP server is accessible
- Review timeout settings

---

## Deployment URL Format

Your deployment URL will be:
```
https://huggingface.co/spaces/YOUR_USERNAME/SPACE_NAME
```

Example:
```
https://huggingface.co/spaces/muhammad/customer-support-chatbot
```

---

## For Video 3

When recording, show:
- HuggingFace Spaces dashboard
- Your deployed Space
- Live chatbot in action
- Environment variables (mask API keys!)
- Build logs (if relevant)

---

## Maintenance

### Keep Space Running

- Space will stay active as long as it's used
- Free tier has usage limits
- Consider upgrading if needed for extended demo period

### Update Deployment

1. Make changes locally
2. Test locally
3. Push to Space repository
4. Wait for rebuild
5. Test updated version

---

## Troubleshooting

If deployment fails:

1. **Check Logs**: Review build logs for errors
2. **Verify Files**: Ensure all required files are uploaded
3. **Check Dependencies**: Verify `requirements.txt` is correct
4. **Environment Variables**: Confirm all required variables are set
5. **Test Locally**: Ensure it works locally first

---

## Success Criteria

Your deployment is successful when:
- ✅ Space builds without errors
- ✅ Application is accessible
- ✅ All features work as expected
- ✅ No runtime errors
- ✅ User-friendly error messages display correctly

