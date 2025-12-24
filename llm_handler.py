"""LLM handler for generating chatbot responses"""
import os
import json
from typing import List, Dict, Optional
from groq import Groq

# #region agent log
def _debug_log(location, message, data, hypothesis_id):
    try:
        with open(r'e:\MCP assmenet\.cursor\debug.log', 'a', encoding='utf-8') as f:
            log_entry = {
                "location": location,
                "message": message,
                "data": data,
                "timestamp": int(os.path.getmtime(__file__) * 1000) if os.path.exists(__file__) else 0,
                "sessionId": "debug-session",
                "runId": "run1",
                "hypothesisId": hypothesis_id
            }
            f.write(json.dumps(log_entry) + '\n')
    except:
        pass
# #endregion

class LLMHandler:
    """Handle LLM interactions using Groq API"""
    
    def __init__(self, api_key: Optional[str] = None):
        api_key = api_key or os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY environment variable is required")
        
        self.client = Groq(api_key=api_key)
        self.model = "llama-3.1-8b-instant"  # Cost-effective flash model
        self.conversation_history: Dict[str, List[Dict[str, str]]] = {}
    
    def _get_system_prompt(self) -> str:
        """Get system prompt for customer support context"""
        return """You are a helpful customer support chatbot for a computer products company.

Capabilities: product search, order lookup, customer info.
Be friendly, professional, and concise. Use provided data to answer questions accurately."""
    
    @staticmethod
    def convert_gradio_history(gradio_history: List) -> List[Dict[str, str]]:
        """
        Convert Gradio chat history format to LLM message format.
        
        Gradio format: [("user_msg", "bot_msg"), ...]
        LLM format: [{"role": "user", "content": "..."}, {"role": "assistant", "content": "..."}]
        
        Args:
            gradio_history: List of tuples from Gradio Chatbot component
            
        Returns:
            List of message dictionaries with 'role' and 'content' keys
        """
        messages = []
        for item in gradio_history:
            if isinstance(item, (list, tuple)) and len(item) == 2:
                user_msg, bot_msg = item
                if user_msg and user_msg.strip():
                    messages.append({"role": "user", "content": str(user_msg).strip()})
                if bot_msg and bot_msg.strip():
                    messages.append({"role": "assistant", "content": str(bot_msg).strip()})
            elif isinstance(item, dict) and 'role' in item and 'content' in item:
                # Already in correct format
                messages.append(item)
        return messages
    
    def get_response(
        self,
        user_message: str,
        session_id: str,
        mcp_data: Optional[str] = None,
        customer_id: Optional[str] = None,
        llm_history=None
    ) -> str:
        """
        Generate LLM response based on user message and context
        
        Args:
            user_message: User's message
            session_id: Unique session identifier
            mcp_data: Data from MCP server calls (if any)
            customer_id: Authenticated customer ID (if available)
        """
        # #region agent log
        _debug_log("llm_handler.py:52", "get_response entry", {
            "user_message": user_message[:50],
            "session_id": session_id,
            "has_mcp_data": mcp_data is not None,
            "customer_id": customer_id
        }, "A")
        # #endregion
        
        # Build messages from provided llm_history or internal history
        if llm_history is not None:
            messages = []
            # Add system prompt
            system_content = self._get_system_prompt()
            if customer_id:
                system_content += f" Customer ID: {customer_id}"
            messages.append({
                "role": "system",
                "content": system_content
            })
            # Add previous chat history
            messages.extend(llm_history)
            # Add user message (with MCP data if any)
            context_message = user_message
            if mcp_data:
                truncated_data = mcp_data[:2000] + "..." if len(mcp_data) > 2000 else mcp_data
                context_message += f"\n\n[System Data]:\n{truncated_data}"
            messages.append({
                "role": "user",
                "content": context_message
            })
        else:
            # Fallback to internal history (legacy)
            if session_id not in self.conversation_history:
                system_content = self._get_system_prompt()
                if customer_id:
                    system_content += f" Customer ID: {customer_id}"
                self.conversation_history[session_id] = [
                    {
                        "role": "system",
                        "content": system_content
                    }
                ]
            context_message = user_message
            if mcp_data:
                truncated_data = mcp_data[:2000] + "..." if len(mcp_data) > 2000 else mcp_data
                context_message += f"\n\n[System Data]:\n{truncated_data}"
            self.conversation_history[session_id].append({
                "role": "user",
                "content": context_message
            })
            messages = self.conversation_history[session_id]
        
        # #region agent log
        _debug_log("llm_handler.py:91", "conversation_history before processing", {
            "history_length": len(self.conversation_history[session_id]),
            "history_types": [type(msg).__name__ for msg in self.conversation_history[session_id]],
            "history_sample": str(self.conversation_history[session_id][:2])[:200]
        }, "A")
        # #endregion
        
        try:
            if llm_history is not None:
                # messages already built above from llm_history, do nothing
                pass
            else:
                # Ensure messages are in correct format (list of dicts with role and content)
                messages = []
                for msg in self.conversation_history[session_id]:
                    if isinstance(msg, dict) and 'role' in msg and 'content' in msg:
                        messages.append({
                            'role': str(msg['role']),
                            'content': str(msg['content'])
                        })
                    elif isinstance(msg, (list, tuple)):
                        # Safety check: if somehow Gradio format got in, convert it
                        converted = self.convert_gradio_history([msg])
                        messages.extend(converted)
                    else:
                        # Skip invalid message formats
                        continue
                # Validate messages before sending to API
                if not messages:
                    return "I'm having trouble processing your message. Please try again."
                # Ensure we have at least a system message
                if not any(msg.get('role') == 'system' for msg in messages):
                    messages.insert(0, {
                        'role': 'system',
                        'content': self._get_system_prompt()
                    })
            # #region agent log
            _debug_log("llm_handler.py:121", "messages before API call", {
                "messages_count": len(messages),
                "messages_types": [type(m).__name__ for m in messages],
                "messages_sample": json.dumps(messages[:2], default=str)[:300],
                "all_are_dicts": all(isinstance(m, dict) for m in messages),
                "all_have_role": all('role' in m for m in messages),
                "all_have_content": all('content' in m for m in messages)
            }, "B")
            # #endregion
            
            # Get response from Groq
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.7,
                max_tokens=512  # Reduced to prevent request size issues
            )
            
            # #region agent log
            _debug_log("llm_handler.py:135", "API response received", {
                "response_type": type(response).__name__,
                "choices_count": len(response.choices) if hasattr(response, 'choices') else 0,
                "message_type": type(response.choices[0].message).__name__ if hasattr(response, 'choices') and len(response.choices) > 0 else None,
                "message_has_content": hasattr(response.choices[0].message, 'content') if hasattr(response, 'choices') and len(response.choices) > 0 else False
            }, "C")
            # #endregion
            
            assistant_message = response.choices[0].message.content
            
            # #region agent log
            _debug_log("llm_handler.py:140", "assistant_message extracted", {
                "assistant_message_type": type(assistant_message).__name__,
                "assistant_message_preview": str(assistant_message)[:100] if assistant_message else None
            }, "C")
            # #endregion
            
            # Add assistant response to history
            assistant_dict = {
                "role": "assistant",
                "content": assistant_message
            }
            self.conversation_history[session_id].append(assistant_dict)
            
            # #region agent log
            _debug_log("llm_handler.py:148", "assistant message stored", {
                "stored_type": type(assistant_dict).__name__,
                "stored_is_dict": isinstance(assistant_dict, dict),
                "history_after_append": [type(m).__name__ for m in self.conversation_history[session_id]]
            }, "D")
            # #endregion
            
            # Limit conversation history to last 6 messages (excluding system message)
            # This prevents request size issues with Groq API
            if len(self.conversation_history[session_id]) > 7:
                # Keep system message and last 6 messages
                self.conversation_history[session_id] = [
                    self.conversation_history[session_id][0]
                ] + self.conversation_history[session_id][-6:]
            
            # #region agent log
            _debug_log("llm_handler.py:160", "get_response success", {
                "returning_message_preview": str(assistant_message)[:100]
            }, "E")
            # #endregion
            
            return assistant_message
        
        except Exception as e:
            # #region agent log
            _debug_log("llm_handler.py:167", "get_response error", {
                "error_type": type(e).__name__,
                "error_message": str(e),
                "error_full": repr(e)
            }, "E")
            # #endregion
            error_msg = str(e)
            # Handle specific message format errors
            if "incompatible with messages format" in error_msg or "messages format" in error_msg.lower():
                # This should never happen with our implementation, but handle gracefully
                return "I encountered a formatting issue. Please try rephrasing your question."
            elif "timeout" in error_msg.lower():
                return "The request took too long to process. Please try again."
            elif "API" in error_msg or "key" in error_msg.lower():
                return "Service temporarily unavailable. Please try again later."
            else:
                return f"I apologize, but I encountered an error: {error_msg[:100]}. Please try again."
    
    def clear_history(self, session_id: str):
        """Clear conversation history for a session"""
        if session_id in self.conversation_history:
            del self.conversation_history[session_id]

