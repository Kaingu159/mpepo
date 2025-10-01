import requests
import json

def diagnose_products():
    print("🔍 DIAGNOSING PRODUCT DATA STRUCTURE")
    print("=" * 50)
    
    try:
        response = requests.get("http://127.0.0.1:8000/products")
        
        if response.status_code == 200:
            products = response.json()
            print(f"✅ Found {len(products)} products")
            
            if products:
                print("\n📦 FIRST PRODUCT STRUCTURE:")
                print("-" * 30)
                first_product = products[0]
                for key, value in first_product.items():
                    print(f"  {key}: {value}")
                
                print(f"\n🔑 AVAILABLE KEYS: {list(first_product.keys())}")
                
                # Check if ID exists
                if 'id' in first_product:
                    print("✅ ID field EXISTS")
                else:
                    print("❌ ID field MISSING - This is the problem!")
                
                print(f"\n📋 ALL PRODUCTS:")
                for i, product in enumerate(products):
                    name = product.get('name', 'Unknown')
                    product_id = product.get('id', 'NO_ID')
                    print(f"  {i+1}. {name} (ID: {product_id})")
                    
            else:
                print("❌ No products found!")
                
        else:
            print(f"❌ API Error: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Connection Error: {e}")
        print("Make sure your FastAPI server is running!")

if __name__ == "__main__":
    diagnose_products()