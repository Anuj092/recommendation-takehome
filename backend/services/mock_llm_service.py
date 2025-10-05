import json
import random

class MockLLMService:
    """Mock LLM service for testing without API costs"""
    
    def generate_recommendations(self, user_preferences, browsing_history, all_products):
        """Generate mock recommendations based on simple rules"""
        
        # Filter products based on preferences
        filtered_products = self._filter_products_by_preferences(all_products, user_preferences)
        
        # Get browsed products for context
        browsed_products = [p for p in all_products if p['id'] in browsing_history]
        
        # Select up to 5 products from filtered set
        recommendations = []
        num_recommendations = min(5, len(filtered_products))
        if num_recommendations == 0:
            # Fallback to top-rated products if no matches
            filtered_products = sorted(all_products, key=lambda x: x['rating'], reverse=True)[:5]
            num_recommendations = 5
        
        selected_products = random.sample(filtered_products, num_recommendations)
        
        for i, product in enumerate(selected_products):
            explanation = self._generate_explanation(product, user_preferences, browsed_products)
            confidence = random.randint(7, 10)  # Mock confidence score
            
            recommendations.append({
                "product": product,
                "explanation": explanation,
                "confidence_score": confidence
            })
        
        return {
            "recommendations": recommendations,
            "count": len(recommendations)
        }
    
    def _filter_products_by_preferences(self, all_products, user_preferences):
        """Filter products based on user preferences"""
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
        
        return filtered if filtered else all_products[:10]  # Fallback to first 10 products
    
    def _generate_explanation(self, product, user_preferences, browsed_products):
        """Generate a mock explanation for the recommendation"""
        reasons = []
        
        # Price-based reasoning
        price_range = user_preferences.get('priceRange', 'all')
        if price_range != 'all':
            reasons.append(f"matches your {price_range} price preference")
        
        # Category-based reasoning
        if user_preferences.get('categories') and product['category'] in user_preferences['categories']:
            reasons.append(f"fits your interest in {product['category']}")
        
        # Brand-based reasoning
        if user_preferences.get('brands') and product['brand'] in user_preferences['brands']:
            reasons.append(f"from your preferred brand {product['brand']}")
        
        # Browsing history reasoning
        if browsed_products:
            similar_categories = [p['category'] for p in browsed_products if p['category'] == product['category']]
            if similar_categories:
                reasons.append(f"similar to {product['category']} items you've viewed")
        
        # Rating-based reasoning
        if product['rating'] >= 4.5:
            reasons.append("has excellent customer ratings")
        
        # Default reasoning
        if not reasons:
            reasons.append("highly rated product that matches your profile")
        
        return f"Recommended because it {', '.join(reasons[:2])}. {product['description'][:100]}..."