"""Customer authentication module"""
import re
from typing import Optional, Dict, Any
from mcp_client import MCPClient

class CustomerAuth:
    """Handle customer authentication with email and PIN"""
    
    def __init__(self, mcp_client: MCPClient):
        self.mcp_client = mcp_client
        self.authenticated_customers: Dict[str, Dict[str, Any]] = {}
    
    def validate_email(self, email: str) -> bool:
        """Basic email validation"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))
    
    def validate_pin(self, pin: str) -> bool:
        """Validate PIN is 4 digits"""
        return bool(re.match(r'^\d{4}$', pin))
    
    def authenticate(self, email: str, pin: str) -> tuple[bool, Optional[str], Optional[str]]:
        """
        Authenticate customer with email and PIN
        
        Returns:
            (success, customer_id, error_message)
        """
        # Validate inputs
        email = email.strip() if email else ""
        pin = pin.strip() if pin else ""
        
        if not email or not pin:
            return False, None, "Please enter both your email address and PIN to continue."
        
        if not self.validate_email(email):
            return False, None, "Please enter a valid email address (e.g., yourname@example.com)."
        
        if not self.validate_pin(pin):
            return False, None, "PIN must be exactly 4 digits. Please check and try again."
        
        # Try to verify with MCP server
        try:
            result = self.mcp_client.verify_customer_pin(email, pin)
            
            # Extract customer ID from result
            # Format: "Customer ID: 41c2903a-f1a5-47b7-a81d-86b50ade220f"
            import re
            customer_id_match = re.search(r'Customer ID:\s*([a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})', result, re.IGNORECASE)
            if not customer_id_match:
                # Try alternative format
                customer_id_match = re.search(r'([a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})', result, re.IGNORECASE)
            
            if customer_id_match:
                customer_id = customer_id_match.group(1)
                self.authenticated_customers[email] = {
                    "customer_id": customer_id,
                    "email": email,
                    "authenticated": True
                }
                return True, customer_id, None
            else:
                # If verification succeeded but we can't extract ID
                return False, None, "Authentication failed: Could not retrieve customer ID"
        
        except Exception as e:
            error_msg = str(e)
            if "CustomerNotFoundError" in error_msg or "PIN incorrect" in error_msg or "not found" in error_msg.lower():
                return False, None, "The email or PIN you entered is incorrect. Please check your credentials and try again."
            elif "timeout" in error_msg.lower() or "connection" in error_msg.lower():
                return False, None, "Unable to connect to the server. Please check your internet connection and try again."
            elif "Network error" in error_msg:
                return False, None, "Network connection issue. Please try again in a moment."
            else:
                return False, None, "We encountered an issue verifying your credentials. Please try again."
    
    def get_customer_id(self, email: str) -> Optional[str]:
        """Get customer ID for authenticated customer"""
        if email in self.authenticated_customers:
            return self.authenticated_customers[email].get("customer_id")
        return None
    
    def is_authenticated(self, email: str) -> bool:
        """Check if customer is authenticated"""
        return email in self.authenticated_customers and self.authenticated_customers[email].get("authenticated", False)
    
    def logout(self, email: str):
        """Logout customer"""
        if email in self.authenticated_customers:
            del self.authenticated_customers[email]

