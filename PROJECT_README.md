# AI-Powered Product Recommendation Engine

A full-stack application that leverages Large Language Models (LLMs) to generate personalized product recommendations based on user preferences and browsing behavior.

## 🚀 Features

- **AI-Powered Recommendations**: Uses OpenAI GPT-3.5-turbo for intelligent product suggestions
- **User Preference System**: Capture user preferences for categories, brands, and price ranges
- **Browsing History Tracking**: Track user interactions with products for better recommendations
- **Interactive Product Catalog**: Browse and filter products with real-time updates
- **Responsive Design**: Clean, modern interface that works on all devices
- **Real-time Explanations**: AI provides reasoning for each recommendation

## 🏗️ Architecture

### Backend (FastAPI)
- **FastAPI** REST API with automatic documentation
- **LLM Service** with optimized prompt engineering
- **Product Service** for catalog management
- **Environment-based configuration**

### Frontend (React)
- **React 18** with functional components and hooks
- **Component-based architecture** for maintainability
- **Responsive CSS Grid** layout
- **Real-time state management**

## 📋 Prerequisites

- **Python 3.8+**
- **Node.js 16+**
- **OpenAI API Key**

## 🛠️ Setup Instructions

### Backend Setup

1. **Navigate to backend directory**
   ```bash
   cd backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate virtual environment**
   - Windows: `venv\\Scripts\\activate`
   - macOS/Linux: `source venv/bin/activate`

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Configure environment variables**
   - Copy `.env.example` to `.env`
   - Add your OpenAI API key:
   ```
   OPENAI_API_KEY=your_actual_api_key_here
   MODEL_NAME=gpt-3.5-turbo
   MAX_TOKENS=1500
   TEMPERATURE=0.7
   DATA_PATH=data/products.json
   ```

6. **Run the backend server**
   ```bash
   python app.py
   ```
   
   The API will be available at `http://localhost:5000`

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Start development server**
   ```bash
   npm start
   ```
   
   The application will open at `http://localhost:3000`

## 🎯 Usage Guide

### 1. Set Your Preferences
- Select your preferred price range
- Choose categories of interest
- Pick favorite brands

### 2. Browse Products
- Explore the product catalog
- Click on products to add them to your browsing history
- Use filters to narrow down products

### 3. Get AI Recommendations
- Click "Get Personalized Recommendations"
- AI analyzes your preferences and browsing behavior
- Receive 5 personalized recommendations with explanations

## 🧠 Prompt Engineering Strategy

The LLM service uses a sophisticated prompt engineering approach:

### Context Building
- **User Profile Analysis**: Extracts patterns from preferences and browsing history
- **Product Filtering**: Reduces token usage by pre-filtering relevant products
- **Behavioral Insights**: Analyzes price ranges, category preferences, and brand affinity

### Prompt Structure
1. **System Role**: Establishes AI as an expert recommendation engine
2. **User Profile**: Detailed preference and behavior analysis
3. **Product Catalog**: Filtered, relevant product information
4. **Task Instructions**: Clear guidelines for recommendation generation
5. **Response Format**: Structured JSON output specification

### Key Optimizations
- **Token Management**: Smart filtering to stay within context limits
- **Confidence Scoring**: 1-10 scale for recommendation quality
- **Explanation Generation**: Clear reasoning for each suggestion
- **Fallback Handling**: Robust error handling and parsing

## 📊 API Endpoints

### GET `/api/products`
Returns the complete product catalog.

**Response:**
```json
[
  {
    "id": "prod001",
    "name": "Ultra-Comfort Running Shoes",
    "category": "Footwear",
    "price": 89.99,
    "brand": "SportsFlex",
    "rating": 4.7,
    "description": "...",
    "features": ["..."],
    "tags": ["..."]
  }
]
```

### POST `/api/recommendations`
Generates personalized recommendations based on user data.

**Request:**
```json
{
  "preferences": {
    "priceRange": "50-100",
    "categories": ["Electronics", "Sports"],
    "brands": ["SoundWave", "FitTech"]
  },
  "browsing_history": ["prod002", "prod007"]
}
```

**Response:**
```json
{
  "recommendations": [
    {
      "product": { /* full product object */ },
      "explanation": "This product matches your interest in electronics...",
      "confidence_score": 9
    }
  ],
  "count": 5
}
```

## 🎨 Component Architecture

### Core Components

- **App.js**: Main application container with state management
- **Catalog.js**: Product grid with filtering and interaction
- **UserPreferences.js**: Preference form with real-time updates
- **BrowsingHistory.js**: History display with clear functionality
- **Recommendations.js**: AI recommendation display with explanations

### State Management
- **Products**: Complete catalog loaded on mount
- **User Preferences**: Real-time preference tracking
- **Browsing History**: Click-based product tracking
- **Recommendations**: AI-generated suggestions with metadata

## 🔧 Configuration

### Backend Configuration (config.py)
```python
config = {
    'OPENAI_API_KEY': os.getenv('OPENAI_API_KEY'),
    'MODEL_NAME': os.getenv('MODEL_NAME', 'gpt-3.5-turbo'),
    'MAX_TOKENS': int(os.getenv('MAX_TOKENS', 1500)),
    'TEMPERATURE': float(os.getenv('TEMPERATURE', 0.7)),
    'DATA_PATH': os.getenv('DATA_PATH', 'data/products.json')
}
```

### Frontend Configuration
- **Proxy**: Configured to route API calls to backend
- **Build**: Optimized production builds
- **Development**: Hot reload for rapid development

## 📱 Responsive Design

The application is fully responsive with breakpoints at:
- **Desktop**: 1200px+ (Full grid layout)
- **Tablet**: 768px-1199px (Stacked layout)
- **Mobile**: <768px (Single column)

## 🚀 Deployment Options

### Backend Deployment
- **Heroku**: `Procfile` ready
- **AWS Lambda**: Serverless deployment
- **Docker**: Container-ready setup

### Frontend Deployment
- **Vercel**: Zero-config deployment
- **Netlify**: Static site hosting
- **AWS S3**: Static website hosting

## 🧪 Testing

### Backend Testing
```bash
cd backend
python -m pytest tests/
```

### Frontend Testing
```bash
cd frontend
npm test
```

## 🔒 Security Considerations

- **API Key Protection**: Environment variables only
- **Input Validation**: Pydantic models for request validation
- **CORS Configuration**: Controlled cross-origin requests
- **Error Handling**: Secure error messages

## 📈 Performance Optimizations

### Backend
- **Product Filtering**: Reduces LLM token usage
- **Caching**: Ready for Redis implementation
- **Async Operations**: FastAPI async support

### Frontend
- **Component Optimization**: Efficient re-rendering
- **State Management**: Minimal state updates
- **CSS Grid**: Hardware-accelerated layouts

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Implement changes with tests
4. Submit a pull request

## 📄 License

This project is licensed under the MIT License.

## 🆘 Troubleshooting

### Common Issues

**Backend won't start:**
- Check Python version (3.8+)
- Verify virtual environment activation
- Ensure all dependencies installed

**Frontend won't connect:**
- Verify backend is running on port 5000
- Check proxy configuration in package.json
- Ensure no CORS issues

**No recommendations generated:**
- Verify OpenAI API key is valid
- Check API quota and billing
- Review console for error messages

**Styling issues:**
- Clear browser cache
- Check CSS file imports
- Verify responsive breakpoints

## 📞 Support

For questions or issues:
- Check the troubleshooting section
- Review API documentation at `http://localhost:5000/docs`
- Create an issue in the repository

---

Built with ❤️ for the i95dev AI Engineering Intern Assessment