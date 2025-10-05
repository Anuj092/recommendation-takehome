#!/usr/bin/env python3
"""
Quick system test to verify the recommendation engine works
"""
import requests
import json

def test_api():
    base_url = "http://localhost:5000"
    
    # Test 1: Get products
    print("Testing product catalog...")
    try:
        response = requests.get(f"{base_url}/api/products")
        if response.status_code == 200:
            products = response.json()
            print(f"✅ Products loaded: {len(products)} items")
        else:
            print(f"❌ Products failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Products error: {e}")
        return False
    
    # Test 2: Get recommendations
    print("Testing recommendations...")
    test_data = {
        "preferences": {
            "priceRange": "50-100",
            "categories": ["Electronics"],
            "brands": []
        },
        "browsing_history": [products[0]["id"], products[1]["id"]]
    }
    
    try:
        response = requests.post(
            f"{base_url}/api/recommendations",
            json=test_data,
            headers={"Content-Type": "application/json"}
        )
        if response.status_code == 200:
            recs = response.json()
            print(f"✅ Recommendations generated: {len(recs.get('recommendations', []))} items")
            if recs.get('recommendations'):
                print(f"   First recommendation: {recs['recommendations'][0]['product']['name']}")
        else:
            print(f"❌ Recommendations failed: {response.status_code}")
            print(f"   Response: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Recommendations error: {e}")
        return False
    
    print("🎉 All tests passed!")
    return True

if __name__ == "__main__":
    print("Starting system test...")
    print("Make sure the backend is running on localhost:5000")
    test_api()