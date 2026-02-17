╔════════════════════════════════════════════════════════════════╗
║         SMART VIDEO LEARNING TOOL - DEVELOPER GUIDE           ║
║                    Quick Reference Card                        ║
╚════════════════════════════════════════════════════════════════╝

📦 QUICK SETUP
══════════════
1. Install dependencies:     pip install -r requirements.txt
2. Configure API key:        Edit .env file
3. Run application:          ./run.sh  or  python app.py
4. Open browser:             http://localhost:5000

🔧 PROJECT STRUCTURE
════════════════════
app.py                      → Main Flask app & API routes
config.py                   → Configuration management
services/
  ├── transcript_service.py → YouTube API integration
  └── ai_service.py        → OpenAI integration
templates/index.html        → Frontend UI
static/
  ├── css/styles.css       → Styling
  └── js/app.js            → Client-side logic

🌐 API ENDPOINTS
════════════════
GET  /                      → Serve main page
GET  /api/health           → Health check
POST /api/process-video    → Process video & generate content
POST /api/get-transcript   → Get transcript only

REQUEST FORMAT:
{
  "video_url": "https://www.youtube.com/watch?v=VIDEO_ID"
}

RESPONSE FORMAT:
{
  "success": true,
  "data": {
    "summary": "...",
    "key_points": ["...", "..."],
    "quiz_questions": [{...}, {...}]
  }
}

🔑 ENVIRONMENT VARIABLES
═══════════════════════
OPENAI_API_KEY             → Required: Your OpenAI API key
FLASK_ENV                  → Optional: development/production
FLASK_DEBUG                → Optional: True/False
SECRET_KEY                 → Optional: Flask secret key

📁 KEY FILES TO EDIT
════════════════════
BACKEND LOGIC:
  services/ai_service.py   → Modify AI prompts or processing
  services/transcript_service.py → Modify transcript extraction
  config.py                → Change app settings

FRONTEND:
  templates/index.html     → Modify HTML structure
  static/css/styles.css    → Modify styling
  static/js/app.js         → Modify client logic

API ROUTES:
  app.py                   → Add/modify endpoints

🎨 CUSTOMIZATION POINTS
═══════════════════════
AI Model:
  File: services/ai_service.py
  Line: model="gpt-3.5-turbo"
  Change to: gpt-4, gpt-4-turbo, etc.

Quiz Question Count:
  File: config.py
  Line: QUIZ_QUESTIONS_COUNT = 10
  Change to: Any number

Max Transcript Length:
  File: config.py
  Line: MAX_TRANSCRIPT_LENGTH = 50000
  Change to: Any number

Color Theme:
  File: static/css/styles.css
  Lines: 8-20 (CSS variables)
  Modify: --primary-color, --secondary-color, etc.

🐛 DEBUGGING
════════════
Enable Debug Mode:
  Set in .env: FLASK_DEBUG=True

View Console Logs:
  Backend: Check terminal running Flask
  Frontend: Check browser Developer Tools → Console

Test API Manually:
  curl -X POST http://localhost:5000/api/process-video \
    -H "Content-Type: application/json" \
    -d '{"video_url": "YOUR_URL"}'

Common Issues:
  ❌ "No transcript found"    → Video has no captions
  ❌ "API key error"          → Check .env file
  ❌ "Port in use"            → Kill process on port 5000
  ❌ "Module not found"       → Run pip install -r requirements.txt

🧪 TESTING
══════════
Manual Testing:
  See: TESTING.md

Test Videos:
  Use educational videos with captions
  Khan Academy, TED-Ed, Crash Course

API Testing:
  curl http://localhost:5000/api/health

Browser Testing:
  Chrome, Firefox, Safari, Edge

📊 PERFORMANCE
══════════════
Processing Time:
  Short videos (<5 min):   ~20-30 seconds
  Medium videos (5-15 min): ~40-60 seconds
  Long videos (>15 min):    ~60-90 seconds

Optimization Tips:
  • Use videos with shorter transcripts
  • Limit transcript length in config.py
  • Consider caching processed videos
  • Use faster OpenAI models

🔐 SECURITY CHECKLIST
═════════════════════
✅ API keys in .env (not in code)
✅ .env in .gitignore
✅ Input validation on all endpoints
✅ CORS properly configured
✅ Error messages don't expose internals
✅ HTTPS in production (use reverse proxy)

📝 CODE STYLE
═════════════
Python:
  • PEP 8 compliant
  • Docstrings for functions
  • Type hints recommended
  • Comments for complex logic

JavaScript:
  • ES6+ syntax
  • Const/let (no var)
  • JSDoc comments
  • Meaningful variable names

CSS:
  • BEM-like naming
  • CSS variables for theming
  • Mobile-first approach
  • Comments for sections

🚀 DEPLOYMENT
═════════════
Development:
  python app.py

Production:
  Use WSGI server (gunicorn, uwsgi)
  Example: gunicorn -w 4 -b 0.0.0.0:5000 app:app

Environment Variables:
  Set FLASK_ENV=production
  Set FLASK_DEBUG=False
  Use strong SECRET_KEY

Recommended Stack:
  Nginx → Gunicorn → Flask App
  Or: Deploy to Heroku, Railway, Render

🔄 GIT WORKFLOW
═══════════════
Initialize:
  git init
  git add .
  git commit -m "Initial commit"

Create .env:
  cp .env.example .env
  # Add to .gitignore (already done)

Never commit:
  • .env file
  • __pycache__/
  • venv/
  • API keys

📚 DOCUMENTATION
════════════════
README.md              → Complete project documentation
QUICKSTART.md          → Quick setup guide
ARCHITECTURE.md        → System architecture
TESTING.md             → Testing guidelines
PROJECT_SUMMARY.md     → Comprehensive summary
FILE_TREE.md           → Project structure
DEVELOPER_GUIDE.md     → This file

💡 TIPS & TRICKS
════════════════
• Use Chrome DevTools for debugging frontend
• Check Flask logs for backend errors
• Test with multiple video lengths
• Use educational videos for best results
• Copy error messages when asking for help
• Read comments in code for understanding
• Start with QUICKSTART.md if new

🎯 COMMON TASKS
═══════════════
Add new API endpoint:
  1. Add route in app.py
  2. Add handler function
  3. Return JSON response
  4. Test with curl

Modify AI prompt:
  1. Edit services/ai_service.py
  2. Find _create_prompt() method
  3. Modify prompt text
  4. Test output

Change UI styling:
  1. Edit static/css/styles.css
  2. Modify CSS variables or components
  3. Refresh browser (Ctrl+F5)

Add new quiz features:
  1. Modify static/js/app.js
  2. Update quiz rendering or scoring logic
  3. Update templates/index.html if needed

📞 SUPPORT RESOURCES
════════════════════
OpenAI Docs:           https://platform.openai.com/docs
Flask Docs:            https://flask.palletsprojects.com/
YouTube API:           GitHub - youtube-transcript-api
Font Awesome:          https://fontawesome.com/icons

🏆 BEST PRACTICES
═════════════════
✅ Always test locally before deploying
✅ Keep dependencies updated
✅ Write meaningful commit messages
✅ Document code changes
✅ Handle errors gracefully
✅ Validate user input
✅ Use environment variables for config
✅ Follow security best practices
✅ Write clean, readable code
✅ Test on multiple browsers

╔════════════════════════════════════════════════════════════════╗
║  Ready to start? Run: ./run.sh or python app.py               ║
║  Need help? Check: README.md or QUICKSTART.md                 ║
╚════════════════════════════════════════════════════════════════╝
