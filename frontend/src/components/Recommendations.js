import React from 'react';

const Recommendations = ({ recommendations, isLoading }) => {
  if (isLoading) {
    return (
      <div className="recommendations-container">
        <div className="loading-state">
          <div className="loading-spinner"></div>
          <p>AI is analyzing your preferences and generating personalized recommendations...</p>
        </div>
      </div>
    );
  }
  
  if (recommendations.length === 0) {
    return (
      <div className="recommendations-container">
        <div className="no-recommendations">
          <p>No recommendations yet.</p>
          <p>Set your preferences and browse some products to get personalized AI recommendations!</p>
        </div>
      </div>
    );
  }
  
  return (
    <div className="recommendations-container">
      <div className="recommendations-header">
        <h3>AI-Powered Recommendations</h3>
        <p className="recommendations-subtitle">
          Based on your preferences and browsing history
        </p>
      </div>
      
      <div className="recommendations-list">
        {recommendations.map((rec, index) => (
          <div key={rec.product.id} className="recommendation-card">
            <div className="recommendation-rank">#{index + 1}</div>
            
            <div className="recommendation-content">
              <div className="recommendation-product">
                <h4>{rec.product.name}</h4>
                <p className="rec-brand">{rec.product.brand}</p>
                <p className="rec-category">{rec.product.category}</p>
                <p className="rec-price">${rec.product.price}</p>
                <div className="rec-rating">
                  {'★'.repeat(Math.floor(rec.product.rating))} {rec.product.rating}
                </div>
              </div>
              
              <div className="recommendation-explanation">
                <h5>Why we recommend this:</h5>
                <p>{rec.explanation}</p>
                <div className="confidence-score">
                  <span>Confidence: {rec.confidence_score}/10</span>
                  <div className="confidence-bar">
                    <div 
                      className="confidence-fill" 
                      style={{ width: `${rec.confidence_score * 10}%` }}
                    ></div>
                  </div>
                </div>
              </div>
            </div>
            
            <div className="recommendation-features">
              <h6>Key Features:</h6>
              <ul>
                {rec.product.features.slice(0, 3).map((feature, idx) => (
                  <li key={idx}>{feature}</li>
                ))}
              </ul>
            </div>
          </div>
        ))}
      </div>
      
      <div className="recommendations-footer">
        <p>Recommendations powered by AI analysis of your preferences and behavior patterns.</p>
      </div>
    </div>
  );
};

export default Recommendations;
