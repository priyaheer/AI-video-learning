"""
Service layer for YouTube Data API v3
Official API with OAuth support for production use
"""
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
import os
import pickle
import logging
from config import Config

logger = logging.getLogger(__name__)

# YouTube API scopes
SCOPES = ['https://www.googleapis.com/auth/youtube.force-ssl']


class YouTubeAPIService:
    """Handles YouTube Data API v3 operations"""
    
    def __init__(self):
        """Initialize YouTube API client"""
        self.youtube = None
        self.credentials = None
        self._initialize_api()
    
    def _initialize_api(self):
        """Initialize YouTube API with credentials"""
        try:
            # Check if using API key (simpler) or OAuth (more features)
            if Config.YOUTUBE_API_KEY:
                # Simple API key method (no OAuth needed)
                logger.info("Initializing YouTube API with API Key")
                self.youtube = build('youtube', 'v3', developerKey=Config.YOUTUBE_API_KEY)
            else:
                # OAuth method (for accessing user-specific data)
                logger.info("Initializing YouTube API with OAuth")
                self.credentials = self._get_credentials()
                self.youtube = build('youtube', 'v3', credentials=self.credentials)
        except Exception as e:
            logger.error(f"Failed to initialize YouTube API: {str(e)}")
            raise
    
    def _get_credentials(self):
        """Get user credentials from storage or initiate OAuth flow"""
        creds = None
        token_file = 'token.pickle'
        
        # Load credentials from file if exists
        if os.path.exists(token_file):
            with open(token_file, 'rb') as token:
                creds = pickle.load(token)
        
        # If no valid credentials, let user log in
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                if not os.path.exists('credentials.json'):
                    raise FileNotFoundError(
                        "credentials.json not found. Please download it from Google Cloud Console"
                    )
                flow = InstalledAppFlow.from_client_secrets_file(
                    'credentials.json', SCOPES)
                creds = flow.run_local_server(port=0)
            
            # Save credentials for next run
            with open(token_file, 'wb') as token:
                pickle.dump(creds, token)
        
        return creds
    
    def get_video_captions(self, video_id):
        """
        Get captions/transcripts for a YouTube video
        
        Args:
            video_id (str): YouTube video ID
            
        Returns:
            dict: Contains 'success', 'transcript', and 'error' keys
        """
        try:
            logger.info(f"Fetching captions for video ID: {video_id}")
            
            # Step 1: List available caption tracks
            captions_response = self.youtube.captions().list(
                part='snippet',
                videoId=video_id
            ).execute()
            
            if not captions_response.get('items'):
                return {
                    'success': False,
                    'error': 'No captions available for this video'
                }
            
            # Step 2: Find English caption track (prioritize)
            caption_id = None
            for item in captions_response['items']:
                language = item['snippet']['language']
                if language.startswith('en'):
                    caption_id = item['id']
                    logger.info(f"Found English caption track: {language}")
                    break
            
            # If no English, use first available
            if not caption_id:
                caption_id = captions_response['items'][0]['id']
                logger.info(f"Using first available caption: {captions_response['items'][0]['snippet']['language']}")
            
            # Step 3: Download caption content
            caption_content = self.youtube.captions().download(
                id=caption_id,
                tfmt='srt'  # SubRip format (text with timestamps)
            ).execute()
            
            # Step 4: Parse SRT format to extract text
            transcript_text = self._parse_srt(caption_content)
            
            logger.info(f"Successfully fetched caption ({len(transcript_text)} characters)")
            
            return {
                'success': True,
                'transcript': transcript_text,
                'video_id': video_id
            }
            
        except HttpError as e:
            error_reason = e.error_details[0]['reason'] if e.error_details else 'Unknown'
            logger.error(f"YouTube API error: {error_reason}")
            
            if error_reason == 'forbidden':
                return {
                    'success': False,
                    'error': 'Caption download requires OAuth authentication. Please check your credentials.'
                }
            elif error_reason == 'videoNotFound':
                return {
                    'success': False,
                    'error': 'Video not found or is unavailable'
                }
            else:
                return {
                    'success': False,
                    'error': f'YouTube API error: {error_reason}'
                }
        except Exception as e:
            logger.error(f"Error fetching captions: {str(e)}")
            return {
                'success': False,
                'error': f'Error fetching captions: {str(e)}'
            }
    
    def _parse_srt(self, srt_content):
        """
        Parse SRT subtitle format to extract plain text
        
        Args:
            srt_content (str or bytes): SRT formatted caption content
            
        Returns:
            str: Plain text transcript
        """
        # Convert bytes to string if needed
        if isinstance(srt_content, bytes):
            srt_content = srt_content.decode('utf-8')
        
        lines = srt_content.split('\n')
        transcript_lines = []
        
        for line in lines:
            line = line.strip()
            # Skip empty lines, sequence numbers, and timestamps
            if line and not line.isdigit() and '-->' not in line:
                transcript_lines.append(line)
        
        return ' '.join(transcript_lines)
    
    def get_video_info(self, video_id):
        """
        Get video metadata (title, description, etc.)
        
        Args:
            video_id (str): YouTube video ID
            
        Returns:
            dict: Video information
        """
        try:
            video_response = self.youtube.videos().list(
                part='snippet,contentDetails',
                id=video_id
            ).execute()
            
            if not video_response.get('items'):
                return None
            
            video = video_response['items'][0]
            return {
                'title': video['snippet']['title'],
                'description': video['snippet']['description'],
                'channel': video['snippet']['channelTitle'],
                'published_at': video['snippet']['publishedAt']
            }
        except Exception as e:
            logger.error(f"Error fetching video info: {str(e)}")
            return None
