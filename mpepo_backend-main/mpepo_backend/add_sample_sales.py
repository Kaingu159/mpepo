# add_sample_sales.py
# Run this script to add sample sales data for testing reports
# Place this file in: C:\Users\Dark_Prince\Desktop\mpepo\backend\

import requests
import json
import random
from datetime import datetime, timedelta

BASE_URL = "http://127.0.0.1:8000"

# Sample sales data for Mpepo Kitchen
def generate_sample_sales():
    """Generate realistic sample sales for the restaurant"""
    
    # Available products (from your existing data)
    products = [
        {"name": "Nshima with Chicken", "price": 45.00, "tax_rate": 0.16},
        {"name": "Rice and Beans", "price": 25.00, "tax_rate": 0.16},
        {"name": "Grilled Fish", "price": 60.00, "tax_rate": 0.16},
        {"name": "Vegetable Soup", "price": 20.00, "tax_rate": 0.16},
        {"name": "Coca Cola", "price": 8.00, "tax_rate": 0.16}
    ]
    
    sample_sales = []
    
    # Generate 10 sample sales
    for i in range(1, 11):
        # Random number of items per sale (1-3 items)
        num_items = random.randint(1, 3)
        sale_items = []
        subtotal = 0
        
        # Generate random items for this sale
        selected_products = random.sample(products, num_items)
        
        for j, product in enumerate(selected_products):
            quantity = random.randint(1, 2)  # 1-2 of each item
            line_subtotal = product["price"] * quantity
            line_tax = line_subtotal * product["tax_rate"]
            line_total = line_subtotal + line_tax
            
            sale_item = {
                "name": product["name"],
                "quantity": quantity,
                "price": product["price"],
                "tax_rate": product["tax_rate"],
                "line_subtotal": round(line_subtotal, 2),
                "line_tax": round(line_tax, 2),
                "line_total": round(line_total, 2)
            }
            
            sale_items.append(sale_item)
            subtotal += line_subtotal
        
        # Calculate totals
        tax_total = subtotal * 0.16  # 16% VAT
        total = subtotal + tax_total
        
        sale = {
            "sale_ref": f"SALE-{datetime.now().strftime('%Y%m%d')}-{i:03d}",
            "items": sale_items,
            "subtotal": round(subtotal, 2),
            "tax": round(tax_total, 2),
            "total": round(total, 2)
        }
        
        sample_sales.append(sale)
    
    return sample_sales

def add_sales():
    """Add sample sales to the database"""
    sales = generate_sample_sales()
    
    for sale in sales:
        try:
            response = requests.post(f"{BASE_URL}/sales", json=sale)
            if response.status_code == 200 or response.status_code == 201:
                print(f"✅ Added sale: {sale['sale_ref']} (Total: ZMW {sale['total']})")
            else:
                print(f"❌ Failed to add sale {sale['sale_ref']}: {response.status_code}")
                print(f"Response: {response.text}")
        except requests.exceptions.ConnectionError:
            print("❌ Cannot connect to backend. Make sure it's running on http://127.0.0.1:8000")
            break
        except Exception as e:
            print(f"❌ Error adding sale {sale['sale_ref']}: {str(e)}")

def test_reports():
    """Test the reports endpoints"""
    print("\n" + "="*50)
    print("TESTING REPORTS")
    print("="*50)
    
    # Test daily sales report
    try:
        response = requests.get(f"{BASE_URL}/reports/daily-sales")
        if response.status_code == 200:
            data = response.json()
            print(f"📊 Daily Sales Report:")
            print(f"   - Date: {data['date']}")
            print(f"   - Total Sales: {data['total_sales']}")
            print(f"   - Total Revenue: ZMW {data['total_revenue']}")
            print(f"   - Total Tax: ZMW {data['total_tax']}")
        else:
            print(f"❌ Daily sales report failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Error testing daily sales: {e}")
    
    # Test tax summary report
    try:
        response = requests.get(f"{BASE_URL}/reports/tax-summary")
        if response.status_code == 200:
            data = response.json()
            print(f"\n💰 Tax Summary Report:")
            print(f"   - Total Tax Collected: ZMW {data['total_tax_collected']}")
            print(f"   - Total Sales Amount: ZMW {data['total_sales_amount']}")
            print(f"   - Total Transactions: {data['total_transactions']}")
        else:
            print(f"❌ Tax summary report failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Error testing tax summary: {e}")
    
    # Test product sales report
    try:
        response = requests.get(f"{BASE_URL}/reports/product-sales")
        if response.status_code == 200:
            data = response.json()
            print(f"\n📈 Product Sales Report:")
            print(f"   - Products Analyzed: {data['total_products_analyzed']}")
            for product, stats in data['product_analysis'].items():
                print(f"   - {product}: {stats['total_quantity_sold']} sold, ZMW {stats['total_revenue']} revenue")
        else:
            print(f"❌ Product sales report failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Error testing product sales: {e}")

if __name__ == "__main__":
    print("Adding sample sales data to Mpepo Kitchen POS...")
    add_sales()
    print("\nSample sales added successfully!")
    
    # Test the reports
    test_reports()
    
    print(f"\n🚀 Ready! Visit http://127.0.0.1:8000/docs to test all endpoints!")