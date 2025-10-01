# add_sample_data.py
# Run this script to add sample products to your database
# Place this file in: C:\Users\Dark_Prince\Desktop\mpepo\backend\

import requests
import json
import sys
import os

# Add the app directory to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'app'))

# Your backend URL
BASE_URL = "http://127.0.0.1:8000"

# Sample products for Mpepo Kitchen
sample_products = [
    {
        "name": "Nshima with Chicken",
        "description": "Traditional Zambian staple with grilled chicken",
        "price": 45.00,
        "tax_rate": 0.16,  # 16% VAT
        "stock": 50
    },
    {
        "name": "Rice and Beans",
        "description": "Steamed rice served with beans in tomato sauce",
        "price": 25.00,
        "tax_rate": 0.16,
        "stock": 30
    },
    {
        "name": "Grilled Fish",
        "description": "Fresh tilapia grilled with local spices",
        "price": 60.00,
        "tax_rate": 0.16,
        "stock": 20
    },
    {
        "name": "Vegetable Soup",
        "description": "Mixed vegetables in rich broth",
        "price": 20.00,
        "tax_rate": 0.16,
        "stock": 40
    },
    {
        "name": "Coca Cola",
        "description": "330ml soft drink",
        "price": 8.00,
        "tax_rate": 0.16,
        "stock": 100
    }
]

def add_products():
    """Add sample products to the database"""
    for product in sample_products:
        try:
            response = requests.post(f"{BASE_URL}/products", json=product)
            if response.status_code == 200 or response.status_code == 201:
                print(f"✅ Added: {product['name']}")
            else:
                print(f"❌ Failed to add {product['name']}: {response.status_code}")
                print(f"Response: {response.text}")
        except requests.exceptions.ConnectionError:
            print("❌ Cannot connect to backend. Make sure it's running on http://127.0.0.1:8000")
            break
        except Exception as e:
            print(f"❌ Error adding {product['name']}: {str(e)}")

if __name__ == "__main__":
    print("Adding sample products to Mpepo Kitchen POS...")
    add_products()
    print("Done!")