"""
Main Flask application for Smart Video Learning Tool
"""
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from config import Config
from services.transcript_service import TranscriptService
from services.ai_service import AIService
import logging

# Initialize Flask app
app = Flask(__name__)
app.config.from_object(Config)
CORS(app)  # Enable CORS for frontend-backend communication

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize services
transcript_service = TranscriptService()

# Try to initialize AI service, but handle gracefully if API key is missing
try:
    ai_service = AIService()
    logger.info("AI Service initialized successfully")
except ValueError as e:
    logger.warning(f"AI Service initialization failed: {str(e)}")
    ai_service = None


@app.route('/')
def index():
    """Serve the main application page"""
    return render_template('index.html')


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'message': 'Smart Video Learning Tool API is running'
    })


@app.route('/api/process-video', methods=['POST'])
def process_video():
    """
    Main endpoint to process YouTube video
    
    Request Body:
        {
            "video_url": "https://www.youtube.com/watch?v=VIDEO_ID"
        }
    
    Returns:
        {
            "success": true/false,
            "data": {
                "summary": "...",
                "key_points": [...],
                "quiz_questions": [...]
            },
            "error": "error message if any"
        }
    """
    try:
        # Get video URL from request
        data = request.get_json()
        
        if not data or 'video_url' not in data:
            logger.warning("Request missing video_url")
            return jsonify({
                'success': False,
                'error': 'video_url is required'
            }), 400
        
        video_url = data['video_url']
        logger.info(f"Processing video: {video_url}")
        
        # Check if AI service is available
        if ai_service is None:
            logger.error("AI service not initialized - missing API key")
            return jsonify({
                'success': False,
                'error': 'OpenAI API key not configured. Please add your API key to the .env file.'
            }), 500
        
        # Step 1: Extract transcript
        logger.info("Fetching transcript...")
        transcript_result = transcript_service.get_transcript(video_url)
        
        if not transcript_result['success']:
            logger.error(f"Transcript fetch failed: {transcript_result['error']}")
            return jsonify({
                'success': False,
                'error': transcript_result['error']
            }), 400
        
        transcript = transcript_result['transcript']
        logger.info(f"Transcript fetched successfully ({len(transcript)} characters)")
        
        # Step 2: Generate learning content using AI
        logger.info("Generating learning content with AI...")
        ai_result = ai_service.generate_learning_content(transcript)
        
        if not ai_result['success']:
            logger.error(f"AI generation failed: {ai_result['error']}")
            return jsonify({
                'success': False,
                'error': ai_result['error']
            }), 500
        
        logger.info("Learning content generated successfully")
        
        # Step 3: Return processed content
        return jsonify({
            'success': True,
            'data': ai_result['data']
        })
    
    except Exception as e:
        logger.error(f"Error processing video: {str(e)}", exc_info=True)
        return jsonify({
            'success': False,
            'error': f'Internal server error: {str(e)}'
        }), 500


@app.route('/api/get-transcript', methods=['POST'])
def get_transcript():
    """
    Endpoint to fetch only the transcript (for debugging/testing)
    
    Request Body:
        {
            "video_url": "https://www.youtube.com/watch?v=VIDEO_ID"
        }
    
    Returns:
        {
            "success": true/false,
            "transcript": "...",
            "error": "error message if any"
        }
    """
    try:
        data = request.get_json()
        
        if not data or 'video_url' not in data:
            return jsonify({
                'success': False,
                'error': 'video_url is required'
            }), 400
        
        video_url = data['video_url']
        result = transcript_service.get_transcript(video_url)
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({
        'success': False,
        'error': 'Endpoint not found'
    }), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({
        'success': False,
        'error': 'Internal server error'
    }), 500


if __name__ == '__main__':
    try:
        # Validate configuration
        Config.validate()
        
        # Run Flask app
        app.run(
            host='0.0.0.0',
            port=5000,
            debug=Config.DEBUG
        )
    except ValueError as e:
        logger.error(f"Configuration error: {str(e)}")
        logger.error("Please set OPENAI_API_KEY in .env file")
