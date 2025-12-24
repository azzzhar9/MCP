"""MCP Server Client for Streamable HTTP communication"""
import requests
import json
import os
from typing import Dict, Any, Optional, List

class MCPClient:
    """Client for communicating with MCP server via Streamable HTTP"""
    
    def __init__(self, server_url: Optional[str] = None):
        self.server_url = server_url or os.getenv("MCP_SERVER_URL", "https://vipfapwm3x.us-east-1.awsapprunner.com/mcp")
        self.headers = {
            "Content-Type": "application/json",
            "Accept": "application/json"
        }
        self.request_id = 0
    
    def _get_next_id(self) -> int:
        """Get next request ID"""
        self.request_id += 1
        return self.request_id
    
    def _call(self, method: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Make a JSON-RPC call to the MCP server"""
        payload = {
            "jsonrpc": "2.0",
            "method": method,
            "id": self._get_next_id()
        }
        
        if params:
            payload["params"] = params
        
        try:
            response = requests.post(
                self.server_url,
                json=payload,
                headers=self.headers,
                timeout=15  # Increased timeout for better reliability
            )
            response.raise_for_status()
            result = response.json()
            
            if "error" in result:
                error_msg = result['error'].get('message', 'Unknown error')
                error_code = result['error'].get('code', -1)
                raise Exception(f"MCP Error ({error_code}): {error_msg}")
            
            return result.get("result", {})
        except requests.exceptions.Timeout:
            raise Exception("Request timeout: The server took too long to respond. Please try again.")
        except requests.exceptions.ConnectionError:
            raise Exception("Connection error: Unable to reach the server. Please check your internet connection.")
        except requests.exceptions.HTTPError as e:
            raise Exception(f"Server error ({e.response.status_code}): Please try again later.")
        except requests.exceptions.RequestException as e:
            raise Exception(f"Network error: {str(e)}")
    
    def verify_customer_pin(self, email: str, pin: str) -> str:
        """Verify customer identity with email and PIN"""
        result = self._call("tools/call", {
            "name": "verify_customer_pin",
            "arguments": {
                "email": email,
                "pin": pin
            }
        })
        return result.get("content", [{}])[0].get("text", "")
    
    def get_customer(self, customer_id: str) -> str:
        """Get customer information by ID"""
        result = self._call("tools/call", {
            "name": "get_customer",
            "arguments": {
                "customer_id": customer_id
            }
        })
        return result.get("content", [{}])[0].get("text", "")
    
    def list_products(self, category: Optional[str] = None, is_active: Optional[bool] = None) -> str:
        """List products with optional filters"""
        args = {}
        if category:
            args["category"] = category
        if is_active is not None:
            args["is_active"] = is_active
        
        result = self._call("tools/call", {
            "name": "list_products",
            "arguments": args
        })
        return result.get("content", [{}])[0].get("text", "")
    
    def get_product(self, sku: str) -> str:
        """Get detailed product information by SKU"""
        result = self._call("tools/call", {
            "name": "get_product",
            "arguments": {
                "sku": sku
            }
        })
        return result.get("content", [{}])[0].get("text", "")
    
    def search_products(self, query: str) -> str:
        """Search products by name or description"""
        result = self._call("tools/call", {
            "name": "search_products",
            "arguments": {
                "query": query
            }
        })
        return result.get("content", [{}])[0].get("text", "")
    
    def list_orders(self, customer_id: Optional[str] = None, status: Optional[str] = None) -> str:
        """List orders with optional filters"""
        args = {}
        if customer_id:
            args["customer_id"] = customer_id
        if status:
            args["status"] = status
        
        result = self._call("tools/call", {
            "name": "list_orders",
            "arguments": args
        })
        return result.get("content", [{}])[0].get("text", "")
    
    def get_order(self, order_id: str) -> str:
        """Get detailed order information"""
        result = self._call("tools/call", {
            "name": "get_order",
            "arguments": {
                "order_id": order_id
            }
        })
        return result.get("content", [{}])[0].get("text", "")
    
    def create_order(self, customer_id: str, items: List[Dict[str, Any]]) -> str:
        """Create a new order with items"""
        result = self._call("tools/call", {
            "name": "create_order",
            "arguments": {
                "customer_id": customer_id,
                "items": items
            }
        })
        return result.get("content", [{}])[0].get("text", "")

