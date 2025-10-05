import React, { useState } from 'react';

const Catalog = ({ products, onProductClick, browsingHistory }) => {
  const [filter, setFilter] = useState({ category: 'all', priceRange: 'all' });
  
  // Get unique categories for filter
  const categories = ['all', ...new Set(products.map(p => p.category))];
  
  // Filter products based on current filter
  const filteredProducts = products.filter(product => {
    const categoryMatch = filter.category === 'all' || product.category === filter.category;
    let priceMatch = true;
    
    if (filter.priceRange !== 'all') {
      const price = product.price;
      switch (filter.priceRange) {
        case 'under-50': priceMatch = price < 50; break;
        case '50-100': priceMatch = price >= 50 && price <= 100; break;
        case '100-200': priceMatch = price >= 100 && price <= 200; break;
        case 'over-200': priceMatch = price > 200; break;
        default: priceMatch = true;
      }
    }
    
    return categoryMatch && priceMatch;
  });
  
  return (
    <div className="catalog-container">
      <div className="catalog-filters">
        <select 
          value={filter.category} 
          onChange={(e) => setFilter({...filter, category: e.target.value})}
        >
          {categories.map(cat => (
            <option key={cat} value={cat}>
              {cat === 'all' ? 'All Categories' : cat}
            </option>
          ))}
        </select>
        
        <select 
          value={filter.priceRange} 
          onChange={(e) => setFilter({...filter, priceRange: e.target.value})}
        >
          <option value="all">All Prices</option>
          <option value="under-50">Under $50</option>
          <option value="50-100">$50 - $100</option>
          <option value="100-200">$100 - $200</option>
          <option value="over-200">Over $200</option>
        </select>
      </div>
      
      <div className="products-grid">
        {filteredProducts.map(product => (
          <div 
            key={product.id} 
            className={`product-card ${browsingHistory.includes(product.id) ? 'viewed' : ''}`}
            onClick={() => onProductClick(product.id)}
          >
            <div className="product-info">
              <h4>{product.name}</h4>
              <p className="product-brand">{product.brand}</p>
              <p className="product-category">{product.category}</p>
              <p className="product-price">${product.price}</p>
              <div className="product-rating">
                {'★'.repeat(Math.floor(product.rating))} {product.rating}
              </div>
              <p className="product-description">{product.description}</p>
              {browsingHistory.includes(product.id) && (
                <span className="viewed-badge">Viewed</span>
              )}
            </div>
          </div>
        ))}
      </div>
      
      {filteredProducts.length === 0 && (
        <p className="no-products">No products match your current filters.</p>
      )}
    </div>
  );
};

export default Catalog;