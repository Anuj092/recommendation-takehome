import requests
import json

def test_recommendations():
    url = "http://localhost:5000/api/recommendations"
    
    # Test data
    test_request = {
        "preferences": {
            "priceRange": "50-100",
            "categories": ["Electronics"],
            "brands": ["SoundWave"]
        },
        "browsing_history": ["prod002", "prod009"]
    }
    
    try:
        response = requests.post(url, json=test_request)
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"Recommendations count: {data.get('count', 0)}")
            
            for i, rec in enumerate(data.get('recommendations', [])[:2]):
                print(f"\n{i+1}. {rec['product']['name']}")
                print(f"   Price: ${rec['product']['price']}")
                print(f"   Explanation: {rec['explanation'][:100]}...")
        else:
            print(f"Error: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("Backend server not running on localhost:5000")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_recommendations()