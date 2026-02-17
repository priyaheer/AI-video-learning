# USAGE EXAMPLES & WALKTHROUGH

## Example 1: Processing an Educational Video

### Step 1: Start the Application
```bash
$ ./run.sh
==================================
Smart Video Learning Tool
==================================

Activating virtual environment...
🚀 Starting application...
==================================

 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```

### Step 2: Open Browser
Navigate to: `http://localhost:5000`

You will see:
```
┌─────────────────────────────────────────────────────────┐
│  🎓 Smart Video Learning Tool                           │
│  Transform YouTube videos into structured learning      │
│  experiences                                             │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│  🔗 Enter YouTube Video URL                             │
│  ┌──────────────────────────────────────────────────┐  │
│  │ https://www.youtube.com/watch?v=...             │  │
│  └──────────────────────────────────────────────────┘  │
│  [ ✨ Generate Learning Content ]                       │
│  ℹ️  Paste any educational YouTube video URL           │
└─────────────────────────────────────────────────────────┘
```

### Step 3: Enter URL and Process
Example URL: `https://www.youtube.com/watch?v=dQw4w9WgXcQ`

Click "Generate Learning Content"

Loading state appears:
```
┌─────────────────────────────────────────────────────────┐
│                   ⟳ Processing...                        │
│  Processing your video... This may take 30-60 seconds   │
│  Fetching transcript and generating AI-powered content  │
└─────────────────────────────────────────────────────────┘
```

### Step 4: View Results

#### Summary Section
```
┌─────────────────────────────────────────────────────────┐
│  📄 Summary                              [ 📋 Copy ]     │
├─────────────────────────────────────────────────────────┤
│  This video provides a comprehensive introduction to    │
│  machine learning concepts. It covers supervised and    │
│  unsupervised learning, neural networks, and practical  │
│  applications in real-world scenarios.                  │
│                                                          │
│  The instructor explains fundamental algorithms...      │
└─────────────────────────────────────────────────────────┘
```

#### Key Learning Points
```
┌─────────────────────────────────────────────────────────┐
│  💡 Key Learning Points                  [ 📋 Copy ]     │
├─────────────────────────────────────────────────────────┤
│  ✓ Machine learning is a subset of artificial          │
│    intelligence                                          │
│  ✓ Supervised learning uses labeled training data      │
│  ✓ Neural networks mimic human brain structure         │
│  ✓ Common applications include image recognition       │
│  ✓ Training data quality is crucial for accuracy       │
└─────────────────────────────────────────────────────────┘
```

#### Quiz Section
```
┌─────────────────────────────────────────────────────────┐
│  ❓ Quiz - Test Your Understanding                      │
│                              [10 Questions] [Score: -]   │
├─────────────────────────────────────────────────────────┤
│  ┌───────────────────────────────────────────────────┐ │
│  │ [Question 1 of 10]                                 │ │
│  │                                                     │ │
│  │ What is the primary difference between supervised  │ │
│  │ and unsupervised learning?                         │ │
│  │                                                     │ │
│  │ ○ A. Supervised learning uses labeled data        │ │
│  │ ● B. Unsupervised learning is faster              │ │
│  │ ○ C. They are the same thing                      │ │
│  │ ○ D. Supervised learning doesn't need data        │ │
│  └───────────────────────────────────────────────────┘ │
│                                                          │
│  [... 9 more questions ...]                             │
│                                                          │
│  [ ✅ Submit Quiz ]                                      │
└─────────────────────────────────────────────────────────┘
```

### Step 5: Submit Quiz

After answering all questions and clicking "Submit Quiz":

```
┌─────────────────────────────────────────────────────────┐
│  ❓ Quiz - Test Your Understanding                      │
│                      [10 Questions] [Score: 8/10 (80%)] │
├─────────────────────────────────────────────────────────┤
│  ┌───────────────────────────────────────────────────┐ │
│  │ [Question 1 of 10]                                 │ │
│  │                                                     │ │
│  │ What is the primary difference between supervised  │ │
│  │ and unsupervised learning?                         │ │
│  │                                                     │ │
│  │ ✅ A. Supervised learning uses labeled data        │ │
│  │ ○ B. Unsupervised learning is faster              │ │
│  │ ○ C. They are the same thing                      │ │
│  │ ○ D. Supervised learning doesn't need data        │ │
│  │                                                     │ │
│  │ 💡 Explanation:                                    │ │
│  │ Supervised learning requires labeled training     │ │
│  │ data with known outputs, while unsupervised       │ │
│  │ learning finds patterns in unlabeled data.        │ │
│  └───────────────────────────────────────────────────┘ │
│                                                          │
│  [ 🔄 Retake Quiz ]                                      │
└─────────────────────────────────────────────────────────┘
```

Alert message:
```
┌──────────────────────────────────────┐
│  🎉 Great job!                       │
│  You have good understanding!        │
│                                      │
│  Your Score: 8/10 (80%)             │
│                                      │
│            [ OK ]                    │
└──────────────────────────────────────┘
```

---

## Example 2: Error Handling

### Invalid URL
Input: `not-a-valid-url`

Result:
```
┌─────────────────────────────────────────────────────────┐
│  ⚠️ Oops! Something went wrong                          │
│                                                          │
│  Please enter a valid YouTube URL                       │
│                                                          │
│  [ 🔄 Try Again ]                                        │
└─────────────────────────────────────────────────────────┘
```

### Video Without Transcript
Input: `https://www.youtube.com/watch?v=VIDEO_WITHOUT_CC`

Result:
```
┌─────────────────────────────────────────────────────────┐
│  ⚠️ Oops! Something went wrong                          │
│                                                          │
│  No transcript found for this video                     │
│                                                          │
│  [ 🔄 Try Again ]                                        │
└─────────────────────────────────────────────────────────┘
```

---

## Example 3: API Usage (cURL)

### Process Video
```bash
$ curl -X POST http://localhost:5000/api/process-video \
  -H "Content-Type: application/json" \
  -d '{
    "video_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
  }'
```

Response:
```json
{
  "success": true,
  "data": {
    "summary": "This video covers fundamental concepts...",
    "key_points": [
      "First key learning point",
      "Second key learning point",
      "Third key learning point"
    ],
    "quiz_questions": [
      {
        "question": "What is the main topic discussed?",
        "options": [
          "Machine Learning",
          "Web Development",
          "Data Science",
          "Artificial Intelligence"
        ],
        "correct_answer": "Machine Learning",
        "explanation": "The video focuses on ML concepts..."
      }
      // ... 9 more questions
    ]
  }
}
```

### Get Transcript Only
```bash
$ curl -X POST http://localhost:5000/api/get-transcript \
  -H "Content-Type: application/json" \
  -d '{
    "video_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
  }'
```

Response:
```json
{
  "success": true,
  "transcript": "Welcome to this tutorial on machine learning...",
  "video_id": "dQw4w9WgXcQ"
}
```

### Health Check
```bash
$ curl http://localhost:5000/api/health
```

Response:
```json
{
  "status": "healthy",
  "message": "Smart Video Learning Tool API is running"
}
```

---

## Example 4: Python API Client

```python
import requests
import json

# Configuration
API_URL = "http://localhost:5000/api"
VIDEO_URL = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"

# Process video
response = requests.post(
    f"{API_URL}/process-video",
    json={"video_url": VIDEO_URL},
    headers={"Content-Type": "application/json"}
)

# Parse response
data = response.json()

if data["success"]:
    print("✅ Success!")
    print(f"\nSummary:\n{data['data']['summary']}")
    print(f"\nKey Points:")
    for i, point in enumerate(data['data']['key_points'], 1):
        print(f"  {i}. {point}")
    print(f"\nQuiz Questions: {len(data['data']['quiz_questions'])}")
else:
    print(f"❌ Error: {data['error']}")
```

---

## Example 5: JavaScript Fetch

```javascript
// Process video
async function processVideo(videoUrl) {
    try {
        const response = await fetch('/api/process-video', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ video_url: videoUrl })
        });
        
        const data = await response.json();
        
        if (data.success) {
            console.log('✅ Success!');
            console.log('Summary:', data.data.summary);
            console.log('Key Points:', data.data.key_points);
            console.log('Quiz Questions:', data.data.quiz_questions.length);
            return data.data;
        } else {
            console.error('❌ Error:', data.error);
            return null;
        }
    } catch (error) {
        console.error('❌ Network error:', error);
        return null;
    }
}

// Usage
const videoUrl = 'https://www.youtube.com/watch?v=dQw4w9WgXcQ';
const result = await processVideo(videoUrl);
```

---

## Example 6: Common Use Cases

### Use Case 1: Student Study Aid
**Scenario:** Student wants to study from a 20-minute lecture video

**Steps:**
1. Find educational video on YouTube
2. Copy video URL
3. Paste into Smart Video Learning Tool
4. Review generated summary (saves 15 minutes)
5. Study key points for exam preparation
6. Take quiz to test understanding
7. Review explanations for wrong answers

**Benefits:**
- Condenses 20 min video → 5 min summary
- Identifies main concepts
- Self-assessment via quiz
- Learn from explanations

### Use Case 2: Teacher Lesson Planning
**Scenario:** Teacher preparing lesson from educational content

**Steps:**
1. Find relevant educational videos
2. Process multiple videos
3. Copy summaries and key points
4. Use quiz questions for student assessment
5. Adapt content for lesson plan

**Benefits:**
- Quick content overview
- Ready-made quiz questions
- Structured learning points
- Time-saving

### Use Case 3: Self-Learner
**Scenario:** Professional learning new technology

**Steps:**
1. Process tutorial videos
2. Create learning notes from summaries
3. Track understanding with quizzes
4. Retake quizzes until mastery

**Benefits:**
- Structured learning path
- Self-paced study
- Progress tracking
- Concept reinforcement

---

## Example 7: Performance Benchmarks

### Processing Times (Average)

| Video Length | Transcript Size | Processing Time |
|--------------|-----------------|-----------------|
| 5 minutes    | ~1,000 words    | 20-30 seconds   |
| 10 minutes   | ~2,000 words    | 30-45 seconds   |
| 15 minutes   | ~3,000 words    | 45-60 seconds   |
| 20 minutes   | ~4,000 words    | 60-75 seconds   |
| 30 minutes   | ~6,000 words    | 75-90 seconds   |

*Note: Times vary based on OpenAI API response time and network speed*

### Typical Output Sizes

| Component       | Approximate Size  |
|-----------------|-------------------|
| Summary         | 100-300 words     |
| Key Points      | 5-10 points       |
| Quiz Questions  | Exactly 10        |
| Options/Question| Exactly 4         |
| Explanations    | 20-50 words each  |

---

## Tips for Best Results

### ✅ DO:
- Use videos with clear, educational content
- Choose videos with good quality captions
- Process videos under 30 minutes for faster results
- Review summary before taking quiz
- Read explanations after quiz submission

### ❌ DON'T:
- Use videos without transcripts
- Process very long videos (>1 hour)
- Expect perfect results with poor audio quality
- Submit quiz without reading questions carefully
- Rely solely on generated content for critical exams

---

## Troubleshooting Common Issues

### Issue: "Processing takes too long"
**Solution:** 
- Check internet connection
- Try shorter video
- Verify OpenAI API is accessible

### Issue: "No transcript found"
**Solution:**
- Ensure video has captions enabled
- Try video with auto-generated captions
- Check if video is publicly accessible

### Issue: "Copy button doesn't work"
**Solution:**
- Check browser permissions for clipboard
- Use modern browser (Chrome, Firefox, Edge)
- Try manual copy (Ctrl+C / Cmd+C)

### Issue: "Quiz won't submit"
**Solution:**
- Ensure all 10 questions are answered
- Check JavaScript console for errors
- Refresh page and try again

---

**For more examples and detailed documentation, see:**
- README.md - Complete documentation
- QUICKSTART.md - Getting started guide
- TESTING.md - Testing scenarios
