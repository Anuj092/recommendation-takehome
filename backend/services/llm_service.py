import openai
from config import config

class LLMService:
    """
    Service to handle interactions with the LLM API
    """
    
    def __init__(self):
        """
        Initialize the LLM service with configuration
        """
        openai.api_key = config['OPENAI_API_KEY']
        self.model_name = config['MODEL_NAME']
        self.max_tokens = config['MAX_TOKENS']
        self.temperature = config['TEMPERATURE']
    
    def generate_recommendations(self, user_preferences, browsing_history, all_products):
        """
        Generate personalized product recommendations based on user preferences and browsing history
        
        Parameters:
        - user_preferences (dict): User's stated preferences
        - browsing_history (list): List of product IDs the user has viewed
        - all_products (list): Full product catalog
        
        Returns:
        - dict: Recommended products with explanations
        """
        # TODO: Implement LLM-based recommendation logic
        # This is where your prompt engineering expertise will be evaluated
        
        # Get browsed products details
        browsed_products = []
        for product_id in browsing_history:
            for product in all_products:
                if product["id"] == product_id:
                    browsed_products.append(product)
                    break
        
        # Create a prompt for the LLM
        # IMPLEMENT YOUR PROMPT ENGINEERING HERE
        prompt = self._create_recommendation_prompt(user_preferences, browsed_products, all_products)
        
        # Call the LLM API
        try:
            response = openai.ChatCompletion.create(
                model=self.model_name,
                messages=[
                    {"role": "system", "content": "You are a helpful eCommerce product recommendation assistant."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=self.max_tokens,
                temperature=self.temperature
            )
            
            # Parse the LLM response to extract recommendations
            # IMPLEMENT YOUR RESPONSE PARSING LOGIC HERE
            recommendations = self._parse_recommendation_response(response.choices[0].message.content, all_products)
            
            return recommendations
            
        except Exception as e:
            # Handle any errors from the LLM API
            print(f"Error calling LLM API: {str(e)}")
            raise Exception(f"Failed to generate recommendations: {str(e)}")
    
    def _create_recommendation_prompt(self, user_preferences, browsed_products, all_products):
        """
        Create a prompt for the LLM to generate recommendations
        
        This is where you should implement your prompt engineering strategy.
        
        Parameters:
        - user_preferences (dict): User's stated preferences
        - browsed_products (list): Products the user has viewed
        - all_products (list): Full product catalog
        
        Returns:
        - str: Prompt for the LLM
        """
        # Filter products based on preferences to reduce token usage
        filtered_products = self._filter_products_by_preferences(all_products, user_preferences)
        
        prompt = """You are an expert eCommerce recommendation engine. Analyze user preferences and browsing behavior to recommend the most relevant products.

USER PROFILE:
"""
        
        # Add user preferences
        if user_preferences.get('priceRange') and user_preferences['priceRange'] != 'all':
            prompt += f"Price Range: {user_preferences['priceRange']}\n"
        if user_preferences.get('categories'):
            prompt += f"Preferred Categories: {', '.join(user_preferences['categories'])}\n"
        if user_preferences.get('brands'):
            prompt += f"Preferred Brands: {', '.join(user_preferences['brands'])}\n"
        
        # Add browsing history analysis
        if browsed_products:
            prompt += "\nBROWSING HISTORY ANALYSIS:\n"
            categories = [p['category'] for p in browsed_products]
            price_range = [p['price'] for p in browsed_products]
            brands = [p['brand'] for p in browsed_products]
            
            prompt += f"Recently viewed {len(browsed_products)} products\n"
            prompt += f"Categories of interest: {', '.join(set(categories))}\n"
            if price_range:
                prompt += f"Price range viewed: ${min(price_range):.2f} - ${max(price_range):.2f}\n"
            prompt += f"Brands explored: {', '.join(set(brands))}\n"
            
            prompt += "\nRecent products viewed:\n"
            for product in browsed_products[-3:]:  # Last 3 products
                prompt += f"- {product['name']} ({product['category']}, ${product['price']}, {product['rating']}★)\n"
        
        # Add available products (filtered)
        prompt += f"\nAVAILABLE PRODUCTS ({len(filtered_products)} relevant items):\n"
        for product in filtered_products:
            prompt += f"ID: {product['id']} | {product['name']} | {product['category']} | ${product['price']} | {product['rating']}★ | {product['brand']}\n"
        
        # Instructions for recommendations
        prompt += """\nTASK: Recommend exactly 5 products that best match the user's profile. Consider:
1. Preference alignment (categories, brands, price range)
2. Browsing behavior patterns
3. Product ratings and quality
4. Complementary items to browsing history
5. Value for money

RESPONSE FORMAT (JSON only):
[
  {
    "product_id": "prod001",
    "explanation": "Specific reason why this product matches user preferences and behavior",
    "score": 9
  }
]

Provide exactly 5 recommendations with confidence scores 1-10."""
        
        return prompt
    
    def _parse_recommendation_response(self, llm_response, all_products):
        """
        Parse the LLM response to extract product recommendations
        
        Parameters:
        - llm_response (str): Raw response from the LLM
        - all_products (list): Full product catalog to match IDs with full product info
        
        Returns:
        - dict: Structured recommendations
        """
        try:
            import json
            import re
            
            # Clean the response and extract JSON
            cleaned_response = llm_response.strip()
            
            # Try multiple JSON extraction methods
            json_data = None
            
            # Method 1: Direct JSON parsing
            try:
                json_data = json.loads(cleaned_response)
            except:
                # Method 2: Extract JSON array from text
                json_match = re.search(r'\[.*\]', cleaned_response, re.DOTALL)
                if json_match:
                    try:
                        json_data = json.loads(json_match.group())
                    except:
                        pass
            
            if not json_data:
                return {
                    "recommendations": [],
                    "error": "Could not parse JSON from LLM response"
                }
            
            # Validate and enrich recommendations
            recommendations = []
            product_dict = {p['id']: p for p in all_products}
            
            for rec in json_data[:5]:  # Limit to 5 recommendations
                product_id = rec.get('product_id')
                if product_id in product_dict:
                    recommendations.append({
                        "product": product_dict[product_id],
                        "explanation": rec.get('explanation', 'Recommended based on your preferences'),
                        "confidence_score": min(10, max(1, rec.get('score', 5)))
                    })
            
            return {
                "recommendations": recommendations,
                "count": len(recommendations)
            }
            
        except Exception as e:
            print(f"Error parsing LLM response: {str(e)}")
            return {
                "recommendations": [],
                "error": f"Failed to parse recommendations: {str(e)}"
            }
    
    def _filter_products_by_preferences(self, all_products, user_preferences):
        """
        Filter products based on user preferences to reduce token usage
        """
        filtered = all_products.copy()
        
        # Filter by categories if specified
        if user_preferences.get('categories'):
            filtered = [p for p in filtered if p['category'] in user_preferences['categories']]
        
        # Filter by brands if specified
        if user_preferences.get('brands'):
            filtered = [p for p in filtered if p['brand'] in user_preferences['brands']]
        
        # Filter by price range if specified
        price_range = user_preferences.get('priceRange', 'all')
        if price_range != 'all':
            if price_range == 'under-50':
                filtered = [p for p in filtered if p['price'] < 50]
            elif price_range == '50-100':
                filtered = [p for p in filtered if 50 <= p['price'] <= 100]
            elif price_range == '100-200':
                filtered = [p for p in filtered if 100 <= p['price'] <= 200]
            elif price_range == 'over-200':
                filtered = [p for p in filtered if p['price'] > 200]
        
        # If too many products, sort by rating and take top 30
        if len(filtered) > 30:
            filtered = sorted(filtered, key=lambda x: x['rating'], reverse=True)[:30]
        
        return filtered