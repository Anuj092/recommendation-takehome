import React from 'react';

const BrowsingHistory = ({ history, products, onClearHistory }) => {
  // Get product details for browsed items
  const browsedProducts = history.map(productId => 
    products.find(p => p.id === productId)
  ).filter(Boolean);
  
  return (
    <div className="history-container">
      <div className="history-header">
        <h3>Your Browsing History</h3>
        {history.length > 0 && (
          <button className="clear-history-btn" onClick={onClearHistory}>
            Clear History
          </button>
        )}
      </div>
      
      {browsedProducts.length === 0 ? (
        <p className="no-history">No products viewed yet. Click on products in the catalog to add them to your history.</p>
      ) : (
        <div className="history-list">
          {browsedProducts.map(product => (
            <div key={product.id} className="history-item">
              <div className="history-product-info">
                <h5>{product.name}</h5>
                <p className="history-brand">{product.brand}</p>
                <p className="history-category">{product.category}</p>
                <p className="history-price">${product.price}</p>
                <div className="history-rating">
                  {'★'.repeat(Math.floor(product.rating))} {product.rating}
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
      
      {browsedProducts.length > 0 && (
        <p className="history-count">
          {browsedProducts.length} product{browsedProducts.length !== 1 ? 's' : ''} viewed
        </p>
      )}
    </div>
  );
};

export default BrowsingHistory;