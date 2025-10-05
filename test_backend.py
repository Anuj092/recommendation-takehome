import requests
import json

def test_backend():
    try:
        # Test products endpoint
        response = requests.get('http://localhost:5000/api/products')
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            products = response.json()
            print(f"Number of products: {len(products)}")
            if products:
                print(f"First product: {products[0]['name']}")
        else:
            print(f"Error: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("Backend server is not running on localhost:5000")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_backend()