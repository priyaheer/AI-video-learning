# Testing Guide

## Manual Testing Checklist

### Setup Testing
- [ ] Virtual environment created successfully
- [ ] All dependencies installed without errors
- [ ] `.env` file configured with valid OpenAI API key
- [ ] Application starts without errors on port 5000

### Frontend Testing

#### Input Validation
- [ ] Empty URL shows appropriate error
- [ ] Invalid URL format shows error
- [ ] Valid YouTube URLs are accepted
  - Test: `https://www.youtube.com/watch?v=VIDEO_ID`
  - Test: `https://youtu.be/VIDEO_ID`
  - Test: `https://www.youtube.com/embed/VIDEO_ID`

#### UI States
- [ ] Loading state appears when processing
- [ ] Loading spinner animates correctly
- [ ] Error state displays properly
- [ ] Retry button works
- [ ] Results section appears after success

#### Results Display
- [ ] Summary section renders correctly
- [ ] Key points appear as bulleted list
- [ ] Quiz renders with exactly 10 questions
- [ ] Each question has 4 options
- [ ] Copy buttons work for summary and key points

### Quiz Functionality

#### Question Interaction
- [ ] Can select answers for all questions
- [ ] Radio buttons work correctly
- [ ] Visual feedback when question is answered
- [ ] Cannot submit until all questions answered

#### Quiz Submission
- [ ] Submit button works
- [ ] Score is calculated correctly
- [ ] Correct answers highlighted in green
- [ ] Incorrect answers highlighted in red
- [ ] Explanations appear after submission
- [ ] All radio buttons disabled after submission

#### Quiz Reset
- [ ] Reset button appears after submission
- [ ] Reset clears all answers
- [ ] Quiz returns to initial state
- [ ] Can retake quiz multiple times

### API Testing

#### Process Video Endpoint
```bash
curl -X POST http://localhost:5000/api/process-video \
  -H "Content-Type: application/json" \
  -d '{"video_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"}'
```

Expected Response:
```json
{
  "success": true,
  "data": {
    "summary": "...",
    "key_points": [...],
    "quiz_questions": [...]
  }
}
```

#### Get Transcript Endpoint
```bash
curl -X POST http://localhost:5000/api/get-transcript \
  -H "Content-Type: application/json" \
  -d '{"video_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"}'
```

#### Health Check
```bash
curl http://localhost:5000/api/health
```

Expected Response:
```json
{
  "status": "healthy",
  "message": "Smart Video Learning Tool API is running"
}
```

### Error Scenarios

#### Video Without Transcript
- [ ] Proper error message displayed
- [ ] User can retry with different video

#### Invalid API Key
- [ ] Application shows configuration error
- [ ] Error message is user-friendly

#### Network Issues
- [ ] Timeout handled gracefully
- [ ] Error message displayed

#### Invalid YouTube URL
- [ ] Client-side validation catches it
- [ ] Error message is clear

### Responsive Design Testing

#### Desktop (1920x1080)
- [ ] Layout looks good
- [ ] All elements properly sized
- [ ] No horizontal scrolling

#### Tablet (768x1024)
- [ ] Layout adapts correctly
- [ ] Buttons stack appropriately
- [ ] Text remains readable

#### Mobile (375x667)
- [ ] All features accessible
- [ ] Input field full width
- [ ] Buttons stack vertically
- [ ] Quiz questions readable

### Browser Compatibility

- [ ] Chrome/Chromium
- [ ] Firefox
- [ ] Safari
- [ ] Edge

### Performance Testing

- [ ] Short video (<5 min) processes in <30 seconds
- [ ] Medium video (5-15 min) processes in <60 seconds
- [ ] Long video (>15 min) shows appropriate loading state
- [ ] No memory leaks during multiple uses
- [ ] Animations are smooth

### Accessibility Testing

- [ ] Keyboard navigation works
- [ ] Tab order is logical
- [ ] Focus indicators visible
- [ ] Color contrast is sufficient
- [ ] Icons have appropriate labels

## Sample Test Videos

Use these educational videos for testing (ensure they have captions):

1. **Khan Academy** - Math or Science topics
2. **TED-Ed** - Short educational animations
3. **Crash Course** - Various subjects
4. **MIT OpenCourseWare** - Lectures

## Known Limitations

- Videos without transcripts/captions will not work
- Very long transcripts (>50,000 chars) are truncated
- OpenAI API rate limits may affect processing
- Processing time depends on transcript length

## Reporting Issues

When reporting bugs, include:
1. Steps to reproduce
2. Expected behavior
3. Actual behavior
4. Browser and OS
5. Console errors (if any)
6. Video URL used (if applicable)
