import requests
import time

# Wait a moment for server to start
time.sleep(3)

try:
    response = requests.get('http://localhost:5000/api/products')
    if response.status_code == 200:
        products = response.json()
        print(f"SUCCESS: Got {len(products)} products from API")
        print(f"First product: {products[0]['name']}")
    else:
        print(f"ERROR: API returned status {response.status_code}")
except Exception as e:
    print(f"ERROR: Cannot connect to backend - {str(e)}")
    print("Make sure backend is running on port 5000")