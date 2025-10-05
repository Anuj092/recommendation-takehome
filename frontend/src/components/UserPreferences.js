import React from 'react';

const UserPreferences = ({ preferences, products, onPreferencesChange }) => {
  // Get unique categories and brands from products
  const categories = [...new Set(products.map(p => p.category))];
  const brands = [...new Set(products.map(p => p.brand))];
  
  const handlePriceRangeChange = (e) => {
    onPreferencesChange({ priceRange: e.target.value });
  };
  
  const handleCategoryChange = (category) => {
    const updatedCategories = preferences.categories.includes(category)
      ? preferences.categories.filter(c => c !== category)
      : [...preferences.categories, category];
    onPreferencesChange({ categories: updatedCategories });
  };
  
  const handleBrandChange = (brand) => {
    const updatedBrands = preferences.brands.includes(brand)
      ? preferences.brands.filter(b => b !== brand)
      : [...preferences.brands, brand];
    onPreferencesChange({ brands: updatedBrands });
  };
  
  return (
    <div className="preferences-container">
      <h3>Your Preferences</h3>
      
      <div className="preference-section">
        <label>Price Range:</label>
        <select value={preferences.priceRange} onChange={handlePriceRangeChange}>
          <option value="all">Any Price</option>
          <option value="under-50">Under $50</option>
          <option value="50-100">$50 - $100</option>
          <option value="100-200">$100 - $200</option>
          <option value="over-200">Over $200</option>
        </select>
      </div>
      
      <div className="preference-section">
        <label>Preferred Categories:</label>
        <div className="checkbox-group">
          {categories.map(category => (
            <label key={category} className="checkbox-label">
              <input
                type="checkbox"
                checked={preferences.categories.includes(category)}
                onChange={() => handleCategoryChange(category)}
              />
              {category}
            </label>
          ))}
        </div>
      </div>
      
      <div className="preference-section">
        <label>Preferred Brands:</label>
        <div className="checkbox-group">
          {brands.map(brand => (
            <label key={brand} className="checkbox-label">
              <input
                type="checkbox"
                checked={preferences.brands.includes(brand)}
                onChange={() => handleBrandChange(brand)}
              />
              {brand}
            </label>
          ))}
        </div>
      </div>
      
      <div className="preferences-summary">
        <p><strong>Current Preferences:</strong></p>
        <p>Price: {preferences.priceRange === 'all' ? 'Any' : preferences.priceRange}</p>
        <p>Categories: {preferences.categories.length ? preferences.categories.join(', ') : 'None selected'}</p>
        <p>Brands: {preferences.brands.length ? preferences.brands.join(', ') : 'None selected'}</p>
      </div>
    </div>
  );
};

export default UserPreferences;