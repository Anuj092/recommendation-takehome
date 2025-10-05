import requests
import json

def test_broad_recommendations():
    url = "http://localhost:5000/api/recommendations"
    
    # Test with broader criteria
    test_request = {
        "preferences": {
            "priceRange": "all",
            "categories": [],
            "brands": []
        },
        "browsing_history": ["prod001", "prod002"]
    }
    
    try:
        response = requests.post(url, json=test_request)
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"Recommendations count: {data.get('count', 0)}")
            
            for i, rec in enumerate(data.get('recommendations', [])):
                print(f"\n{i+1}. {rec['product']['name']}")
                print(f"   Category: {rec['product']['category']}")
                print(f"   Price: ${rec['product']['price']}")
                print(f"   Score: {rec['confidence_score']}/10")
        else:
            print(f"Error: {response.text}")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_broad_recommendations()