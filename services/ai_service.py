"""
Service layer for AI-powered content generation using Groq
"""
from groq import Groq
from config import Config
import json
import logging

logger = logging.getLogger(__name__)


class AIService:
    """Handles AI-powered content generation"""
    
    def __init__(self):
        """Initialize Groq client"""
        if not Config.GROQ_API_KEY or 'your_' in Config.GROQ_API_KEY.lower():
            logger.error("Groq API key is not configured properly!")
            raise ValueError("Groq API key is missing or invalid. Please set GROQ_API_KEY in .env file")
        
        self.client = Groq(api_key=Config.GROQ_API_KEY)
        logger.info("AI Service initialized successfully with Groq")
    
    def generate_learning_content(self, transcript):
        """
        Generate summary, key points, and quiz questions from transcript
        
        Args:
            transcript (str): Video transcript text
            
        Returns:
            dict: Contains summary, key_points, and quiz_questions
        """
        try:
            # Truncate transcript if too long
            if len(transcript) > Config.MAX_TRANSCRIPT_LENGTH:
                logger.warning(f"Transcript too long ({len(transcript)} chars), truncating to {Config.MAX_TRANSCRIPT_LENGTH}")
                transcript = transcript[:Config.MAX_TRANSCRIPT_LENGTH]
            
            # Create prompt for AI
            prompt = self._create_prompt(transcript)
            
            logger.info("Calling Groq API...")
            
            # Call Groq API with llama model
            response = self.client.chat.completions.create(
                model="llama-3.3-70b-versatile",  # Fast and high quality model
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert educational content creator. Your task is to analyze video transcripts and create structured learning materials. Always base your output STRICTLY on the transcript content provided - do not add external information or hallucinate facts."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.7,
                max_tokens=2000
            )
            
            logger.info("Groq API call successful, parsing response...")
            
            # Parse response
            content = response.choices[0].message.content
            parsed_content = self._parse_ai_response(content)
            
            logger.info("Content successfully generated and parsed")
            
            return {
                'success': True,
                'data': parsed_content
            }
            
        except Exception as e:
            logger.error(f"Unexpected error in AI generation: {str(e)}", exc_info=True)
            return {
                'success': False,
                'error': f'Error generating content: {str(e)}'
            }
    
    def _create_prompt(self, transcript):
        """
        Create structured prompt for AI
        
        Args:
            transcript (str): Video transcript
            
        Returns:
            str: Formatted prompt
        """
        return f"""
Analyze the following educational video transcript and create a comprehensive learning package.

TRANSCRIPT:
{transcript}

Please provide the output in the following JSON format:

{{
  "summary": "A concise, exam-oriented summary (3-5 paragraphs) covering the main concepts",
  "key_points": [
    "First key learning point",
    "Second key learning point",
    "Third key learning point",
    "(Continue with all important points)"
  ],
  "quiz_questions": [
    {{
      "question": "Question text here?",
      "options": ["Option A", "Option B", "Option C", "Option D"],
      "correct_answer": "Option B",
      "explanation": "Brief explanation of why this is correct"
    }}
  ]
}}

CRITICAL REQUIREMENTS:
1. Generate EXACTLY {Config.QUIZ_QUESTIONS_COUNT} quiz questions - no more, no less
2. All content must be strictly based on the transcript - DO NOT add external information
3. Quiz questions should test understanding of concepts discussed in the video
4. Each question must have 4 options (A, B, C, D)
5. Include the correct answer and a brief explanation
6. Make questions progressively challenging (easy to moderate to hard)
7. Focus on conceptual understanding, not just facts

Return ONLY valid JSON, no additional text.
"""
    
    def _parse_ai_response(self, content):
        """
        Parse and validate AI response
        
        Args:
            content (str): AI response content
            
        Returns:
            dict: Parsed content with summary, key_points, quiz_questions
        """
        try:
            # Extract JSON from response (in case there's extra text)
            start_idx = content.find('{')
            end_idx = content.rfind('}') + 1
            json_str = content[start_idx:end_idx]
            
            parsed = json.loads(json_str)
            
            # Validate structure
            if 'summary' not in parsed or 'key_points' not in parsed or 'quiz_questions' not in parsed:
                raise ValueError("Missing required fields in AI response")
            
            # Ensure exactly 10 quiz questions
            if len(parsed['quiz_questions']) != Config.QUIZ_QUESTIONS_COUNT:
                # Adjust if needed
                if len(parsed['quiz_questions']) > Config.QUIZ_QUESTIONS_COUNT:
                    parsed['quiz_questions'] = parsed['quiz_questions'][:Config.QUIZ_QUESTIONS_COUNT]
                else:
                    raise ValueError(f"AI generated {len(parsed['quiz_questions'])} questions, expected {Config.QUIZ_QUESTIONS_COUNT}")
            
            return parsed
            
        except json.JSONDecodeError:
            raise ValueError("Failed to parse AI response as JSON")
