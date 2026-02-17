# Smart Video Learning Tool - AI-Based

An AI-powered web application that transforms educational YouTube videos into comprehensive learning packages with summaries, key points, and interactive quizzes.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--3.5-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 🎯 Features

- **📹 YouTube Video Processing**: Extract transcripts from any YouTube video with available captions
- **📝 AI-Generated Summary**: Get concise, exam-oriented summaries of video content
- **💡 Key Learning Points**: Automatically extracted bullet-point highlights
- **📊 Interactive Quiz**: Exactly 10 MCQ questions generated based on video content
- **✨ Modern UI**: Clean, responsive interface with smooth animations
- **📋 Copy to Clipboard**: Easy copying of summaries and key points
- **🎨 Score Tracking**: Instant feedback and performance metrics

## 🏗️ Architecture

```
Smart-Video-Learning-Tool-AI-Based/
├── app.py                      # Main Flask application
├── config.py                   # Configuration management
├── requirements.txt            # Python dependencies
├── .env.example               # Environment variables template
├── .gitignore                 # Git ignore rules
│
├── services/                  # Business logic layer
│   ├── transcript_service.py  # YouTube transcript extraction
│   └── ai_service.py          # OpenAI integration
│
├── templates/                 # HTML templates
│   └── index.html            # Main application page
│
└── static/                    # Static assets
    ├── css/
    │   └── styles.css        # Application styles
    └── js/
        └── app.js            # Frontend JavaScript logic
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- OpenAI API key
- Modern web browser

### Installation

1. **Clone the repository**
   ```bash
   cd Smart-Video-Learning-Tool-AI-Based
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` and add your OpenAI API key:
   ```
   OPENAI_API_KEY=your_actual_api_key_here
   ```

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Open in browser**
   ```
   http://localhost:5000
   ```

## 📖 Usage

1. **Enter YouTube URL**: Paste any educational YouTube video URL
2. **Click "Generate Learning Content"**: Wait 30-60 seconds for processing
3. **Review Summary**: Read the AI-generated concise summary
4. **Study Key Points**: Review highlighted learning concepts
5. **Take Quiz**: Answer 10 questions to test your understanding
6. **Submit**: Get instant feedback with explanations

## 🔧 API Endpoints

### Process Video
```http
POST /api/process-video
Content-Type: application/json

{
  "video_url": "https://www.youtube.com/watch?v=VIDEO_ID"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "summary": "...",
    "key_points": ["...", "..."],
    "quiz_questions": [
      {
        "question": "...",
        "options": ["A", "B", "C", "D"],
        "correct_answer": "B",
        "explanation": "..."
      }
    ]
  }
}
```

### Get Transcript Only
```http
POST /api/get-transcript
Content-Type: application/json

{
  "video_url": "https://www.youtube.com/watch?v=VIDEO_ID"
}
```

### Health Check
```http
GET /api/health
```

## 🛠️ Technology Stack

### Backend
- **Flask** - Web framework
- **YouTube Transcript API** - Transcript extraction
- **OpenAI GPT-3.5** - AI content generation
- **Python-dotenv** - Environment management

### Frontend
- **HTML5** - Structure
- **CSS3** - Modern styling with animations
- **Vanilla JavaScript** - DOM manipulation and API calls
- **Font Awesome** - Icons

## ⚙️ Configuration

Edit `config.py` to customize:

- `MAX_TRANSCRIPT_LENGTH`: Maximum transcript characters (default: 50,000)
- `QUIZ_QUESTIONS_COUNT`: Number of quiz questions (default: 10)
- `OPENAI_MODEL`: AI model to use (default: gpt-3.5-turbo)

## 🎨 Features Deep Dive

### AI Content Generation
The system uses OpenAI's GPT-3.5 with carefully crafted prompts to:
- Generate summaries strictly based on transcript content
- Extract conceptual key points (not just facts)
- Create exactly 10 questions testing understanding
- Provide explanations for each answer

### Error Handling
- Invalid YouTube URLs
- Videos without transcripts
- API failures
- Network errors
- Comprehensive user feedback

### Responsive Design
- Mobile-friendly interface
- Adaptive layouts for all screen sizes
- Touch-optimized interactions

## 🔒 Security Considerations

- API keys stored in environment variables
- CORS configured for security
- Input validation on all endpoints
- Error messages don't expose sensitive data

## 🐛 Troubleshooting

### "No transcript found"
- Ensure video has captions/subtitles enabled
- Try videos with auto-generated captions

### "OpenAI API Error"
- Check API key is valid
- Verify you have API credits
- Check internet connection

### Port already in use
```bash
# Change port in app.py or kill existing process
lsof -ti:5000 | xargs kill -9
```

## 📈 Future Enhancements

- [ ] Support for multiple languages
- [ ] PDF export of learning content
- [ ] User accounts and progress tracking
- [ ] Video timestamp references in quiz questions
- [ ] Support for playlists
- [ ] Difficulty level selection for quizzes
- [ ] Flashcard generation

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License.

## 👨‍💻 Author

Built with ❤️ for better learning experiences

## 🙏 Acknowledgments

- OpenAI for GPT-3.5 API
- YouTube Transcript API contributors
- Flask community
- All open-source contributors

## 📞 Support

For issues and questions:
- Open an issue on GitHub
- Check existing documentation
- Review API error messages

---

**Note**: This tool requires an OpenAI API key. Usage may incur costs based on OpenAI's pricing. Always review the video transcript before assuming accuracy.
