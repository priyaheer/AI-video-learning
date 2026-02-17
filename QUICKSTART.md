# Quick Start Guide

## First Time Setup

1. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure OpenAI API**
   - Copy `.env.example` to `.env`
   - Add your OpenAI API key to `.env`
   - Get API key from: https://platform.openai.com/api-keys

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Access the app**
   - Open browser to: http://localhost:5000

## How to Use

1. Find an educational YouTube video with captions
2. Copy the video URL
3. Paste into the input field
4. Click "Generate Learning Content"
5. Wait ~30-60 seconds for processing
6. Review summary, key points, and take the quiz!

## Example Videos to Try

Use educational videos that have captions/subtitles:
- Khan Academy videos
- TED-Ed videos
- Crash Course videos
- MIT OpenCourseWare lectures

## Troubleshooting

**App won't start?**
- Check if OpenAI API key is set in `.env`
- Verify all dependencies are installed
- Make sure port 5000 is available

**No transcript found?**
- Video must have captions/subtitles enabled
- Try a different video with auto-generated captions

**Processing takes too long?**
- Long videos (>1 hour) may take more time
- Check your internet connection
- Verify OpenAI API is accessible

## Tips for Best Results

- Use videos under 30 minutes for faster processing
- Choose videos with clear, educational content
- Ensure video has good quality captions
- Review the summary before taking the quiz

## Need Help?

Check the main README.md for detailed documentation.
