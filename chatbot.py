"""Main chatbot logic integrating MCP, LLM, and authentication"""
import re
from typing import Optional, Tuple
from mcp_client import MCPClient
from llm_handler import LLMHandler
from auth import CustomerAuth

class Chatbot:
    """Main chatbot class that orchestrates MCP, LLM, and authentication"""
    
    def __init__(self):
        self.mcp_client = MCPClient()
        self.llm_handler = LLMHandler()
        self.auth = CustomerAuth(self.mcp_client)
    
    def extract_customer_id_from_verification(self, verification_result: str) -> Optional[str]:
        """Extract customer ID from verification result"""
        # Try various patterns to extract customer ID
        patterns = [
            r'Customer ID:\s*([a-f0-9-]{36})',
            r'ID:\s*([a-f0-9-]{36})',
            r'customer_id["\']?\s*[:=]\s*["\']?([a-f0-9-]{36})',
            r'([a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, verification_result, re.IGNORECASE)
            if match:
                return match.group(1)
        
        return None
    
    def authenticate_customer(self, email: str, pin: str) -> Tuple[bool, str]:
        """Authenticate customer and return (success, message)"""
        success, customer_id, error = self.auth.authenticate(email, pin)
        
        if success:
            # If customer_id wasn't extracted, try to get it from verification result
            if not customer_id:
                try:
                    result = self.mcp_client.verify_customer_pin(email, pin)
                    customer_id = self.extract_customer_id_from_verification(result)
                    if customer_id:
                        self.auth.authenticated_customers[email]["customer_id"] = customer_id
                except:
                    pass
            
            if customer_id:
                return True, f"Authentication successful! Welcome, {email}."
            else:
                return True, f"Authentication successful! Welcome, {email}."
        else:
            return False, error or "Authentication failed"
    
    def process_message(
        self,
        message: str,
        email: Optional[str],
        session_id: str,
        llm_history=None
    ) -> str:
        """
        Process user message and generate response
        
        Args:
            message: User's message
            email: Authenticated customer email (None if not authenticated)
            session_id: Session identifier
        """
        if not message or not message.strip():
            return "Please enter a message."
        
        # Check if user is authenticated
        customer_id = None
        if email and self.auth.is_authenticated(email):
            customer_id = self.auth.get_customer_id(email)
        
        # Determine if we need to call MCP tools based on message content
        mcp_data = None
        message_lower = message.lower()
        
        try:
            # Product-related queries
            if any(keyword in message_lower for keyword in ["product", "item", "monitor", "printer", "computer", "sku", "inventory", "stock", "price", "buy", "purchase"]):
                if "search" in message_lower or "find" in message_lower:
                    # Extract search query
                    query_match = re.search(r'(?:search|find).*?for\s+(.+?)(?:\?|$)', message_lower)
                    if not query_match:
                        query_match = re.search(r'(?:search|find)\s+(.+?)(?:\?|$)', message_lower)
                    if query_match:
                        query = query_match.group(1).strip()
                        mcp_data = self.mcp_client.search_products(query)
                    else:
                        # Try to extract product name from message
                        words = message.split()
                        for i, word in enumerate(words):
                            if word.lower() in ["for", "about", "show"] and i + 1 < len(words):
                                query = " ".join(words[i+1:])
                                mcp_data = self.mcp_client.search_products(query)
                                break
                        if not mcp_data:
                            mcp_data = self.mcp_client.list_products()
                elif "sku" in message_lower or re.search(r'[A-Z]{3}-\d{4}', message):
                    # Extract SKU
                    sku_match = re.search(r'([A-Z]{3}-\d{4})', message.upper())
                    if sku_match:
                        sku = sku_match.group(1)
                        mcp_data = self.mcp_client.get_product(sku)
                    else:
                        mcp_data = self.mcp_client.list_products()
                else:
                    # List products or get category
                    category_match = re.search(r'(?:category|type)\s+(.+?)(?:\?|$)', message_lower)
                    if category_match:
                        category = category_match.group(1).strip()
                        mcp_data = self.mcp_client.list_products(category=category)
                    else:
                        mcp_data = self.mcp_client.list_products()
            
            # Order-related queries (require authentication)
            elif any(keyword in message_lower for keyword in ["order", "purchase history", "my orders", "order status", "track"]):
                if not customer_id:
                    return "Please authenticate first to view your orders. Use your email and PIN to login."
                
                if "order id" in message_lower or re.search(r'order\s+[a-f0-9-]{36}', message_lower, re.IGNORECASE):
                    # Extract order ID
                    order_id_match = re.search(r'([a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})', message_lower)
                    if order_id_match:
                        order_id = order_id_match.group(1)
                        mcp_data = self.mcp_client.get_order(order_id)
                    else:
                        mcp_data = self.mcp_client.list_orders(customer_id=customer_id)
                else:
                    # List customer orders
                    status_match = re.search(r'status\s+(.+?)(?:\?|$)', message_lower)
                    if status_match:
                        status = status_match.group(1).strip()
                        mcp_data = self.mcp_client.list_orders(customer_id=customer_id, status=status)
                    else:
                        mcp_data = self.mcp_client.list_orders(customer_id=customer_id)
            
            # Customer info queries
            elif any(keyword in message_lower for keyword in ["my account", "customer info", "my information"]):
                if not customer_id:
                    return "Please authenticate first to view your account information."
                mcp_data = self.mcp_client.get_customer(customer_id)
        
        except Exception as e:
            # If MCP call fails, log error but continue with LLM response
            error_msg = str(e)
            if "timeout" in error_msg.lower():
                mcp_data = "Note: Unable to retrieve product information at this time due to a timeout. Please try again."
            elif "connection" in error_msg.lower() or "Network" in error_msg:
                mcp_data = "Note: Unable to connect to product database. Please check your connection and try again."
            else:
                mcp_data = f"Note: Unable to retrieve data at this time. Error: {error_msg[:100]}"
        
        # Generate LLM response with context
        response = self.llm_handler.get_response(
            user_message=message,
            session_id=session_id,
            mcp_data=mcp_data,
            customer_id=customer_id,
            llm_history=llm_history
        )
        
        return response
    
    def clear_session(self, session_id: str):
        """Clear session data"""
        self.llm_handler.clear_history(session_id)

