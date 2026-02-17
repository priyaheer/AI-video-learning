"""
Service layer for YouTube transcript extraction
"""
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import (
    TranscriptsDisabled, 
    NoTranscriptFound, 
    VideoUnavailable
)
import re
import logging

logger = logging.getLogger(__name__)


class TranscriptService:
    """Handles YouTube video transcript extraction"""
    
    @staticmethod
    def extract_video_id(url):
        """
        Extract video ID from various YouTube URL formats
        
        Args:
            url (str): YouTube video URL
            
        Returns:
            str: Video ID or None if invalid
        """
        # Support multiple YouTube URL formats (with or without query parameters)
        patterns = [
            r'(?:https?:\/\/)?(?:www\.)?youtube\.com\/watch\?v=([a-zA-Z0-9_-]{11})',
            r'(?:https?:\/\/)?(?:www\.)?youtu\.be\/([a-zA-Z0-9_-]{11})',
            r'(?:https?:\/\/)?(?:www\.)?youtube\.com\/embed\/([a-zA-Z0-9_-]{11})',
            r'(?:https?:\/\/)?(?:www\.)?youtube\.com\/v\/([a-zA-Z0-9_-]{11})',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                video_id = match.group(1)
                logger.info(f"Extracted video ID: {video_id} from URL: {url}")
                return video_id
        
        logger.warning(f"Could not extract video ID from URL: {url}")
        return None
    
    @staticmethod
    def get_transcript(video_url):
        """
        Fetch transcript from YouTube video
        
        Args:
            video_url (str): YouTube video URL
            
        Returns:
            dict: Contains 'success', 'transcript', and 'error' keys
        """
        try:
            # Extract video ID
            video_id = TranscriptService.extract_video_id(video_url)
            
            if not video_id:
                return {
                    'success': False,
                    'error': 'Invalid YouTube URL format. Please use a valid YouTube URL.'
                }
            
            logger.info(f"Fetching transcript for video ID: {video_id}")
            
            # Fetch transcript using the new API (v1.2+)
            # Need to instantiate the class first
            ytapi = YouTubeTranscriptApi()
            transcript_list_obj = ytapi.list(video_id)
            
            # Find English transcript (manually created or auto-generated)
            transcript = None
            for t in transcript_list_obj:
                if t.language_code.startswith('en'):
                    transcript = t
                    logger.info(f"Found English transcript: {t.language_code}")
                    break
            
            # If no English, try any available language
            if not transcript:
                logger.info("No English transcript found, using first available")
                for t in transcript_list_obj:
                    transcript = t
                    logger.info(f"Using transcript: {t.language_code}")
                    break
            
            if not transcript:
                raise NoTranscriptFound(video_id)
            
            # Fetch the actual transcript data
            transcript_data = transcript.fetch()
            
            # Combine transcript segments into full text
            full_transcript = ' '.join([segment.text for segment in transcript_data])
            
            logger.info(f"Successfully fetched transcript ({len(full_transcript)} characters)")
            
            return {
                'success': True,
                'transcript': full_transcript,
                'video_id': video_id
            }
            
        except TranscriptsDisabled:
            logger.error("Transcripts are disabled for this video")
            return {
                'success': False,
                'error': 'Transcripts are disabled for this video. Please try another video with captions enabled.'
            }
        except NoTranscriptFound:
            logger.error("No transcript found for this video")
            return {
                'success': False,
                'error': 'No transcript/captions found for this video. Please ensure the video has subtitles or auto-generated captions.'
            }
        except VideoUnavailable:
            logger.error("Video is unavailable")
            return {
                'success': False,
                'error': 'This video is unavailable or private. Please check the video URL.'
            }
        except Exception as e:
            error_msg = str(e)
            logger.error(f"Error fetching transcript: {error_msg}")
            
            # Provide user-friendly error messages
            if 'no element found' in error_msg.lower() or 'xml' in error_msg.lower():
                return {
                    'success': False,
                    'error': 'YouTube is blocking transcript requests. This can happen due to rate limiting or regional restrictions. Please try:\n1. A different video\n2. Waiting a few minutes\n3. Using a VPN if you\'re in a restricted region'
                }
            elif 'unavailable' in error_msg.lower():
                return {
                    'success': False,
                    'error': 'This video is unavailable. It may be private, deleted, or region-locked.'
                }
            else:
                return {
                    'success': False,
                    'error': f'Error fetching transcript: {error_msg}. Please try a different video with available captions.'
                }
