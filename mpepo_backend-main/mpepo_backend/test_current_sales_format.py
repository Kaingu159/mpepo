import requests
import json
from datetime import datetime

def test_sales_endpoint():
    print("🧪 TESTING CURRENT SALES ENDPOINT FORMAT")
    print("=" * 50)
    
    base_url = "http://127.0.0.1:8000"
    
    # First, get available products
    try:
        response = requests.get(f"{base_url}/products")
        if response.status_code == 200:
            products = response.json()
            print(f"✅ Found {len(products)} products")
            
            if len(products) >= 2:
                # Test different sale formats to see what works
                test_formats = [
                    # Format 1: What the schema shows
                    {
                        "sale_ref": f"SALE-{datetime.now().strftime('%Y%m%d-%H%M%S')}",
                        "items": [
                            {
                                "product_id": products[0]["id"],
                                "quantity": 2,
                                "price": products[0]["price"]
                            },
                            {
                                "product_id": products[1]["id"], 
                                "quantity": 1,
                                "price": products[1]["price"]
                            }
                        ],
                        "subtotal": (products[0]["price"] * 2) + products[1]["price"],
                        "tax": ((products[0]["price"] * 2) + products[1]["price"]) * 0.16,
                        "total": ((products[0]["price"] * 2) + products[1]["price"]) * 1.16
                    },
                    
                    # Format 2: Simple format
                    {
                        "sale_ref": f"SALE-{datetime.now().strftime('%Y%m%d-%H%M%S')}-2",
                        "items": [
                            {"product_id": products[0]["id"], "quantity": 2}
                        ],
                        "subtotal": products[0]["price"] * 2,
                        "tax": products[0]["price"] * 2 * 0.16,
                        "total": products[0]["price"] * 2 * 1.16
                    },
                    
                    # Format 3: What we used before
                    {
                        "items": [
                            {"product_id": products[0]["id"], "quantity": 1}
                        ],
                        "tax_rate": 16.0,
                        "discount": 0.0
                    }
                ]
                
                for i, sale_data in enumerate(test_formats, 1):
                    print(f"\n🧪 Testing Format {i}:")
                    print(f"Data: {json.dumps(sale_data, indent=2)}")
                    
                    try:
                        response = requests.post(f"{base_url}/sales", json=sale_data)
                        print(f"Status: {response.status_code}")
                        
                        if response.status_code == 200:
                            result = response.json()
                            print(f"✅ SUCCESS! Sale created:")
                            print(f"   {json.dumps(result, indent=2)}")
                            break
                        elif response.status_code == 422:
                            print(f"❌ Validation Error:")
                            error_detail = response.json()
                            print(f"   {json.dumps(error_detail, indent=2)}")
                        else:
                            print(f"❌ Error: {response.status_code}")
                            print(f"   Response: {response.text}")
                            
                    except Exception as e:
                        print(f"❌ Request failed: {e}")
                        
            else:
                print("❌ Need at least 2 products to test")
                
        else:
            print(f"❌ Could not get products: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Error: {e}")

def check_sales_schema():
    print(f"\n📋 CHECKING SALES SCHEMA FROM API DOCS")
    print("=" * 50)
    
    try:
        response = requests.get("http://127.0.0.1:8000/openapi.json")
        if response.status_code == 200:
            openapi_spec = response.json()
            
            # Look for sales POST endpoint
            paths = openapi_spec.get("paths", {})
            sales_post = paths.get("/sales", {}).get("post", {})
            
            if sales_post:
                request_body = sales_post.get("requestBody", {})
                content = request_body.get("content", {})
                json_content = content.get("application/json", {})
                schema = json_content.get("schema", {})
                
                print("📋 Expected Sales POST Schema:")
                print(json.dumps(schema, indent=2))
            else:
                print("❌ Could not find sales POST endpoint schema")
        else:
            print("❌ Could not get API schema")
            
    except Exception as e:
        print(f"❌ Error getting schema: {e}")

if __name__ == "__main__":
    test_sales_endpoint()
    check_sales_schema()
    
    print(f"\n🎯 NEXT STEPS:")
    print("1. See which format works")
    print("2. Update Flutter app to use correct format") 
    print("3. Test successful sale creation")