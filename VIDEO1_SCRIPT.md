# Video 1: Problem Understanding & Solution Plan
**Target Duration: 3 minutes**

---

## 🎯 Problem Statement (30 seconds)

**Task:** Build a prototype Customer Support chatbot for a company selling computer products (monitors, printers, etc.)

**Requirements:**
- Authenticate customers using email + PIN
- Answer customer support questions about products
- Use a low-cost LLM (flash/mini model)
- Deploy as a live demo (HuggingFace Spaces)
- Simple UI for easy interaction

**Key Constraint:** 3-hour development window

---

## 🏗️ Solution Architecture (1 minute)

### Four Main Components:

**1. Frontend UI (Gradio)**
- Simple chat interface
- Login form for email + PIN
- Quick deployment to HuggingFace Spaces

**2. Backend Logic (Python)**
- Handles user input
- Validates authentication
- Manages conversation state
- Orchestrates MCP and LLM calls

**3. LLM Layer (Groq - Llama 3.1 8B)**
- Cost-effective flash model
- Understands user intent
- Generates natural responses
- Decides when to call MCP tools

**4. MCP Server Integration**
- Streamable HTTP communication
- Tools for: product search, order lookup, customer verification
- Real-time data fetching from company systems

---

## 🔐 Authentication Flow (20 seconds)

1. User enters email + PIN
2. Credentials verified via MCP server
3. Session created for authenticated customer
4. Chatbot can access customer-specific data (orders, history)

---

## 💡 Example Interactions (20 seconds)

**Authenticated users can:**
- "Show me available monitors"
- "Search for printers"
- "What's the price of MON-0054?"
- "Show my orders"
- "What's the status of my order?"

**Unauthenticated users:**
- Prompted to login first
- Can browse products (public info)

---

## 🚀 Deployment Plan (20 seconds)

**Platform:** HuggingFace Spaces
- Gradio-based deployment
- Environment variables for API keys
- Automatic build and hosting
- Public URL for reviewers

**Deliverables:**
- Live chatbot URL
- GitHub repository
- Documentation and screenshots

---

## ✅ Key Technical Decisions (20 seconds)

1. **Gradio** - Fastest path to deployable UI
2. **Groq API** - Cost-effective, fast inference
3. **MCP Integration** - Proper tool usage, not static responses
4. **Session Management** - Maintains conversation context

---

## 🎬 Closing (10 seconds)

This prototype demonstrates:
- Practical GenAI support chatbot
- Correct MCP usage
- Cost-efficient LLM integration
- Cloud-hosted, accessible demo

**Next:** Video 2 will cover implementation progress and challenges.

---

## 📝 Quick Talking Points

- **Problem:** Build support chatbot in 3 hours
- **Solution:** Gradio UI + Python backend + Groq LLM + MCP integration
- **Key Feature:** Email/PIN authentication via MCP
- **Deployment:** HuggingFace Spaces for easy access
- **Focus:** Architecture clarity over complexity

