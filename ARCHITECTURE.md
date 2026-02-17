"""
Project Structure Visualization and Documentation

Smart Video Learning Tool - AI-Based
=====================================

Directory Structure:
--------------------
Smart-Video-Learning-Tool-AI-Based/
│
├── app.py                          # Main Flask application entry point
│   ├── Routes: /, /api/process-video, /api/get-transcript, /api/health
│   ├── Initializes services and Flask app
│   └── Handles request/response cycle
│
├── config.py                       # Configuration management
│   ├── Loads environment variables
│   ├── Defines app settings
│   └── Validation logic
│
├── requirements.txt                # Python dependencies
│
├── .env.example                   # Environment variables template
├── .gitignore                     # Git ignore rules
├── README.md                      # Full documentation
├── QUICKSTART.md                  # Quick setup guide
│
├── services/                      # Business logic layer
│   ├── __init__.py               # (auto-created by Python)
│   ├── transcript_service.py     # YouTube transcript extraction
│   │   ├── extract_video_id()   # Parse YouTube URLs
│   │   └── get_transcript()     # Fetch video transcript
│   │
│   └── ai_service.py             # OpenAI integration
│       ├── generate_learning_content()  # Main AI processing
│       ├── _create_prompt()             # Prompt engineering
│       └── _parse_ai_response()         # JSON parsing & validation
│
├── templates/                     # HTML templates (Jinja2)
│   └── index.html                # Main application page
│       ├── Header section
│       ├── Input section
│       ├── Loading/Error states
│       ├── Results section (Summary, Key Points, Quiz)
│       └── Footer
│
└── static/                        # Static assets
    ├── css/
    │   └── styles.css            # Application styling
    │       ├── CSS variables
    │       ├── Global styles
    │       ├── Component styles
    │       └── Responsive design
    │
    └── js/
        └── app.js                # Frontend JavaScript
            ├── Event listeners
            ├── API communication
            ├── UI state management
            ├── Quiz logic
            └── Utility functions

Data Flow:
----------
1. User enters YouTube URL → Frontend (app.js)
2. Frontend sends POST request → Backend (app.py)
3. Backend extracts transcript → TranscriptService
4. Backend generates content → AIService → OpenAI API
5. Backend returns JSON → Frontend
6. Frontend renders results → User sees summary, key points, quiz

Key Technologies:
-----------------
Backend:
- Flask: Web framework
- YouTube Transcript API: Video transcript extraction
- OpenAI API: AI content generation
- Python-dotenv: Environment management

Frontend:
- HTML5: Structure
- CSS3: Styling (modern, responsive)
- Vanilla JavaScript: Logic and interactivity
- Font Awesome: Icons

API Architecture:
-----------------
POST /api/process-video
- Input: { video_url: string }
- Output: { success: bool, data: {summary, key_points, quiz_questions} }
- Purpose: Main endpoint for complete video processing

POST /api/get-transcript
- Input: { video_url: string }
- Output: { success: bool, transcript: string }
- Purpose: Debug/testing endpoint for transcript only

GET /api/health
- Output: { status: string, message: string }
- Purpose: Health check

Security Features:
------------------
- Environment variables for sensitive data
- CORS configuration
- Input validation
- Error handling without data exposure
- API key protection

Performance Optimizations:
--------------------------
- Transcript length limiting (50,000 chars)
- Efficient DOM manipulation
- Debounced user interactions
- CSS animations with GPU acceleration
- Lazy loading of quiz questions

Error Handling:
---------------
- Invalid YouTube URLs
- Missing transcripts
- API failures
- Network errors
- Malformed responses
- User-friendly error messages

Best Practices Implemented:
---------------------------
✓ Modular architecture (separation of concerns)
✓ Service layer pattern
✓ Configuration management
✓ Comprehensive error handling
✓ Input validation
✓ Security considerations
✓ Responsive design
✓ Code documentation
✓ RESTful API design
✓ Clean code principles

Future Enhancement Areas:
-------------------------
- User authentication
- Database integration
- Caching layer
- Rate limiting
- Analytics tracking
- Multi-language support
- Export functionality
- Progress tracking
"""
