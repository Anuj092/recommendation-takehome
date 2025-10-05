from flask import Flask, request, jsonify
from flask_cors import CORS
import os

from services.llm_service import LLMService
from services.mock_llm_service import MockLLMService
from services.product_service import ProductService

app = Flask(__name__)
CORS(app)  # Enable CORS

# Initialize services
product_service = ProductService()
llm_service = LLMService()
mock_llm_service = MockLLMService()



@app.route('/api/products', methods=['GET'])
def get_products():
    """
    Return the full product catalog
    """
    products = product_service.get_all_products()
    return jsonify(products)

@app.route('/api/recommendations', methods=['POST'])
def get_recommendations():
    """
    Generate personalized product recommendations based on user preferences
    and browsing history
    """
    try:
        # Input validation
        if not request.is_json:
            return jsonify({"error": "Content-Type must be application/json"}), 400
            
        data = request.get_json()
        if not data:
            return jsonify({"error": "Request body is required"}), 400
            
        user_preferences = data.get('preferences', {})
        browsing_history = data.get('browsing_history', [])
        
        # Validate browsing history format
        if not isinstance(browsing_history, list):
            return jsonify({"error": "browsing_history must be an array"}), 400
        
        # Try real LLM service first, fallback to mock if it fails
        try:
            recommendations = llm_service.generate_recommendations(
                user_preferences,
                browsing_history,
                product_service.get_all_products()
            )
        except Exception as llm_error:
            print(f"LLM API failed, using mock service: {str(llm_error)}")
            recommendations = mock_llm_service.generate_recommendations(
                user_preferences,
                browsing_history,
                product_service.get_all_products()
            )
        
        return jsonify(recommendations)
    
    except ValueError as e:
        return jsonify({"error": f"Invalid input: {str(e)}"}), 400
    except Exception as e:
        return jsonify({"error": "Internal server error"}), 500



if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)