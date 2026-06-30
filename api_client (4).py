"""
API Client for communicating with FastAPI backend
"""

import requests
import streamlit as st
from typing import List, Dict, Optional
import json

class APIClient:
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url

    def check_health(self) -> bool:
        """Check if API is running"""
        try:
            response = requests.get(f"{self.base_url}/health", timeout=5)
            return response.status_code == 200
        except:
            return False

    # ==================== USER ENDPOINTS ====================

    def create_user(self, email: str, phone_number: str, username: str, full_name: str, password: str) -> Dict:
        """Create a new user (alias for register_user)"""
        return self.register_user(email, phone_number, username, full_name, password)

    def register_user(self, email: str, phone_number: str, username: str, full_name: str, password: str) -> Dict:
        """Register a new user"""
        try:
            response = requests.post(
                f"{self.base_url}/auth/register",
                json={
                    "email": email,
                    "phone_number": phone_number,
                    "username": username,
                    "full_name": full_name,
                    "password": password
                }
            )
            if response.status_code == 201:
                return {"success": True, "data": response.json()}
            else:
                return {"success": False, "error": response.json().get("detail", "Unknown error")}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def login_user(self, username: str, password: str) -> Dict:
        """Login user with username and password"""
        try:
            response = requests.post(
                f"{self.base_url}/auth/login",
                json={
                    "username": username,
                    "password": password
                }
            )
            if response.status_code == 200:
                return {"success": True, "data": response.json()}
            else:
                return {"success": False, "error": response.json().get("detail", "Invalid credentials")}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def get_user(self, user_id: int) -> Dict:
        """Get user by ID"""
        try:
            response = requests.get(f"{self.base_url}/users/{user_id}")
            if response.status_code == 200:
                return {"success": True, "data": response.json()}
            else:
                return {"success": False, "error": "User not found"}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def get_all_users(self) -> Dict:
        """Get all users"""
        try:
            response = requests.get(f"{self.base_url}/users")
            if response.status_code == 200:
                return {"success": True, "data": response.json()}
            else:
                return {"success": False, "data": []}
        except Exception as e:
            return {"success": False, "data": []}

    # ==================== PRODUCT ENDPOINTS ====================

    def get_all_products(self, category: Optional[str] = None, limit: int = 20) -> Dict:
        """Get all products with optional filtering"""
        try:
            params = {"limit": limit}
            if category:
                params["category"] = category
            response = requests.get(f"{self.base_url}/products", params=params)
            if response.status_code == 200:
                return {"success": True, "data": response.json()}
            else:
                return {"success": False, "data": []}
        except Exception as e:
            return {"success": False, "data": []}

    def get_product(self, product_id: int) -> Dict:
        """Get product by ID"""
        try:
            response = requests.get(f"{self.base_url}/products/{product_id}")
            if response.status_code == 200:
                return {"success": True, "data": response.json()}
            else:
                return {"success": False, "error": "Product not found"}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def create_product(self, name: str, description: str, price: float, 
                      stock: int, category: str) -> Dict:
        """Create a new product"""
        try:
            response = requests.post(
                f"{self.base_url}/products",
                json={
                    "name": name,
                    "description": description,
                    "price": price,
                    "stock": stock,
                    "category": category
                }
            )
            if response.status_code == 201:
                return {"success": True, "data": response.json()}
            else:
                return {"success": False, "error": response.json().get("detail", "Unknown error")}
        except Exception as e:
            return {"success": False, "error": str(e)}

    # ==================== CART ENDPOINTS ====================

    def get_cart(self, user_id: int) -> Dict:
        """Get user's cart"""
        try:
            response = requests.get(f"{self.base_url}/users/{user_id}/cart")
            if response.status_code == 200:
                return {"success": True, "data": response.json()}
            else:
                return {"success": False, "data": {"items": []}}
        except Exception as e:
            return {"success": False, "data": {"items": []}}

    def add_to_cart(self, user_id: int, product_id: int, quantity: int) -> Dict:
        """Add item to cart"""
        try:
            response = requests.post(
                f"{self.base_url}/users/{user_id}/cart/items",
                json={
                    "product_id": product_id,
                    "quantity": quantity
                }
            )
            if response.status_code == 200:
                return {"success": True, "data": response.json()}
            else:
                error_detail = response.json().get("detail", "Unknown error")
                return {"success": False, "error": error_detail}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def remove_from_cart(self, cart_item_id: int) -> Dict:
        """Remove item from cart"""
        try:
            response = requests.delete(f"{self.base_url}/cart/items/{cart_item_id}")
            if response.status_code == 200:
                return {"success": True, "data": response.json()}
            else:
                return {"success": False, "error": "Failed to remove item"}
        except Exception as e:
            return {"success": False, "error": str(e)}

    # ==================== ORDER ENDPOINTS ====================

    def create_order(self, user_id: int, items: List[Dict]) -> Dict:
        """Create a new order"""
        try:
            response = requests.post(
                f"{self.base_url}/users/{user_id}/orders",
                json={"items": items}
            )
            if response.status_code == 201:
                return {"success": True, "data": response.json()}
            else:
                error_detail = response.json().get("detail", "Unknown error")
                return {"success": False, "error": error_detail}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def get_user_orders(self, user_id: int) -> Dict:
        """Get all orders for a user"""
        try:
            response = requests.get(f"{self.base_url}/users/{user_id}/orders")
            if response.status_code == 200:
                return {"success": True, "data": response.json()}
            else:
                return {"success": False, "data": []}
        except Exception as e:
            return {"success": False, "data": []}

    def get_order(self, order_id: int) -> Dict:
        """Get order by ID"""
        try:
            response = requests.get(f"{self.base_url}/orders/{order_id}")
            if response.status_code == 200:
                return {"success": True, "data": response.json()}
            else:
                return {"success": False, "error": "Order not found"}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def update_order_status(self, order_id: int, status: str) -> Dict:
        """Update order status"""
        try:
            response = requests.put(
                f"{self.base_url}/orders/{order_id}",
                json={"status": status}
            )
            if response.status_code == 200:
                return {"success": True, "data": response.json()}
            else:
                return {"success": False, "error": "Failed to update order"}
        except Exception as e:
            return {"success": False, "error": str(e)}

    # ==================== STATS ENDPOINTS ====================

    def get_stats(self) -> Dict:
        """Get dashboard statistics"""
        try:
            response = requests.get(f"{self.base_url}/stats")
            if response.status_code == 200:
                return {"success": True, "data": response.json()}
            else:
                return {"success": False, "data": {}}
        except Exception as e:
            return {"success": False, "data": {}}


# Initialize API client
@st.cache_resource
def get_api_client() -> APIClient:
    """Get cached API client"""
    return APIClient()
