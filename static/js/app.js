/**
 * Smart Video Learning Tool - Frontend JavaScript
 * Handles UI interactions and API communication
 */

// ========== Global State ==========
let currentQuizData = null;
let userAnswers = {};
let quizSubmitted = false;

// ========== DOM Elements ==========
const elements = {
    videoUrl: document.getElementById('videoUrl'),
    processBtn: document.getElementById('processBtn'),
    retryBtn: document.getElementById('retryBtn'),
    loadingState: document.getElementById('loadingState'),
    errorState: document.getElementById('errorState'),
    errorMessage: document.getElementById('errorMessage'),
    resultsSection: document.getElementById('resultsSection'),
    summaryContent: document.getElementById('summaryContent'),
    keyPointsList: document.getElementById('keyPointsList'),
    quizContainer: document.getElementById('quizContainer'),
    submitQuizBtn: document.getElementById('submitQuizBtn'),
    resetQuizBtn: document.getElementById('resetQuizBtn'),
    quizScore: document.getElementById('quizScore')
};

// ========== Event Listeners ==========
document.addEventListener('DOMContentLoaded', () => {
    // Process video button
    elements.processBtn.addEventListener('click', handleProcessVideo);
    
    // Enter key in input field
    elements.videoUrl.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            handleProcessVideo();
        }
    });
    
    // Retry button
    elements.retryBtn.addEventListener('click', () => {
        hideError();
        elements.videoUrl.focus();
    });
    
    // Submit quiz button
    elements.submitQuizBtn.addEventListener('click', handleSubmitQuiz);
    
    // Reset quiz button
    elements.resetQuizBtn.addEventListener('click', handleResetQuiz);
    
    // Copy buttons (event delegation)
    document.addEventListener('click', (e) => {
        if (e.target.closest('.copy-btn')) {
            handleCopy(e.target.closest('.copy-btn'));
        }
    });
});

// ========== Main Functions ==========

/**
 * Handle video processing request
 */
async function handleProcessVideo() {
    const videoUrl = elements.videoUrl.value.trim();
    
    // Validate URL
    if (!videoUrl) {
        showError('Please enter a YouTube video URL');
        return;
    }
    
    if (!isValidYouTubeUrl(videoUrl)) {
        showError('Please enter a valid YouTube URL');
        return;
    }
    
    // Reset states
    hideError();
    hideResults();
    showLoading();
    
    try {
        // Call API
        const response = await fetch('/api/process-video', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ video_url: videoUrl })
        });
        
        const data = await response.json();
        
        if (!data.success) {
            throw new Error(data.error || 'Failed to process video');
        }
        
        // Display results
        displayResults(data.data);
        
    } catch (error) {
        console.error('Error processing video:', error);
        showError(error.message || 'An unexpected error occurred. Please try again.');
    } finally {
        hideLoading();
    }
}

/**
 * Display results (summary, key points, quiz)
 */
function displayResults(data) {
    // Display summary
    elements.summaryContent.textContent = data.summary;
    
    // Display key points
    elements.keyPointsList.innerHTML = '';
    data.key_points.forEach(point => {
        const li = document.createElement('li');
        li.textContent = point;
        elements.keyPointsList.appendChild(li);
    });
    
    // Display quiz
    currentQuizData = data.quiz_questions;
    renderQuiz(currentQuizData);
    
    // Reset quiz state
    userAnswers = {};
    quizSubmitted = false;
    elements.submitQuizBtn.style.display = 'inline-flex';
    elements.resetQuizBtn.style.display = 'none';
    elements.quizScore.textContent = '';
    
    // Show results section
    showResults();
    
    // Scroll to results
    setTimeout(() => {
        elements.resultsSection.scrollIntoView({ behavior: 'smooth' });
    }, 100);
}

/**
 * Render quiz questions
 */
function renderQuiz(questions) {
    elements.quizContainer.innerHTML = '';
    
    questions.forEach((question, index) => {
        const questionDiv = document.createElement('div');
        questionDiv.className = 'quiz-question';
        questionDiv.dataset.questionIndex = index;
        
        questionDiv.innerHTML = `
            <div class="question-header">
                <span class="question-number">Question ${index + 1} of ${questions.length}</span>
            </div>
            <div class="question-text">${question.question}</div>
            <ul class="options-list">
                ${question.options.map((option, optionIndex) => `
                    <li class="option-item">
                        <label class="option-label" data-option="${option}">
                            <input 
                                type="radio" 
                                name="question_${index}" 
                                value="${option}"
                                data-question-index="${index}"
                            >
                            <span>${option}</span>
                        </label>
                    </li>
                `).join('')}
            </ul>
            <div class="explanation" data-question-index="${index}">
                <div class="explanation-label">💡 Explanation:</div>
                <div>${question.explanation}</div>
            </div>
        `;
        
        elements.quizContainer.appendChild(questionDiv);
    });
    
    // Add change listeners to radio buttons
    const radioButtons = elements.quizContainer.querySelectorAll('input[type="radio"]');
    radioButtons.forEach(radio => {
        radio.addEventListener('change', handleAnswerChange);
    });
}

/**
 * Handle answer selection
 */
function handleAnswerChange(e) {
    if (quizSubmitted) return;
    
    const questionIndex = parseInt(e.target.dataset.questionIndex);
    const selectedAnswer = e.target.value;
    
    // Store answer
    userAnswers[questionIndex] = selectedAnswer;
    
    // Visual feedback
    const questionDiv = e.target.closest('.quiz-question');
    questionDiv.classList.add('answered');
}

/**
 * Handle quiz submission
 */
function handleSubmitQuiz() {
    // Check if all questions are answered
    const totalQuestions = currentQuizData.length;
    const answeredQuestions = Object.keys(userAnswers).length;
    
    if (answeredQuestions < totalQuestions) {
        alert(`Please answer all ${totalQuestions} questions before submitting.\nYou have answered ${answeredQuestions} out of ${totalQuestions}.`);
        return;
    }
    
    // Calculate score
    let correctCount = 0;
    
    currentQuizData.forEach((question, index) => {
        const userAnswer = userAnswers[index];
        const correctAnswer = question.correct_answer;
        const isCorrect = userAnswer === correctAnswer;
        
        if (isCorrect) {
            correctCount++;
        }
        
        // Visual feedback for each question
        const questionDiv = elements.quizContainer.querySelector(`[data-question-index="${index}"]`);
        const labels = questionDiv.querySelectorAll('.option-label');
        
        labels.forEach(label => {
            const option = label.dataset.option;
            const radio = label.querySelector('input[type="radio"]');
            
            // Disable all radios
            radio.disabled = true;
            
            // Mark correct answer
            if (option === correctAnswer) {
                label.classList.add('correct');
            }
            
            // Mark incorrect user answer
            if (option === userAnswer && !isCorrect) {
                label.classList.add('incorrect');
            }
        });
        
        // Show explanation
        const explanation = questionDiv.querySelector('.explanation');
        explanation.classList.add('show');
    });
    
    // Display score
    const percentage = Math.round((correctCount / totalQuestions) * 100);
    elements.quizScore.textContent = `Score: ${correctCount}/${totalQuestions} (${percentage}%)`;
    
    // Update UI
    quizSubmitted = true;
    elements.submitQuizBtn.style.display = 'none';
    elements.resetQuizBtn.style.display = 'inline-flex';
    
    // Scroll to top of quiz
    elements.quizContainer.scrollIntoView({ behavior: 'smooth' });
    
    // Show congratulations message
    showScoreMessage(correctCount, totalQuestions, percentage);
}

/**
 * Show score message
 */
function showScoreMessage(correct, total, percentage) {
    let message = '';
    let emoji = '';
    
    if (percentage >= 90) {
        emoji = '🎉';
        message = 'Outstanding! You have excellent understanding!';
    } else if (percentage >= 70) {
        emoji = '👏';
        message = 'Great job! You have good understanding!';
    } else if (percentage >= 50) {
        emoji = '👍';
        message = 'Good effort! Review the material to improve.';
    } else {
        emoji = '📚';
        message = 'Keep learning! Review the content and try again.';
    }
    
    setTimeout(() => {
        alert(`${emoji} ${message}\n\nYour Score: ${correct}/${total} (${percentage}%)`);
    }, 500);
}

/**
 * Handle quiz reset
 */
function handleResetQuiz() {
    // Reset state
    userAnswers = {};
    quizSubmitted = false;
    
    // Re-render quiz
    renderQuiz(currentQuizData);
    
    // Update UI
    elements.submitQuizBtn.style.display = 'inline-flex';
    elements.resetQuizBtn.style.display = 'none';
    elements.quizScore.textContent = '';
    
    // Scroll to top of quiz
    elements.quizContainer.scrollIntoView({ behavior: 'smooth' });
}

/**
 * Handle copy to clipboard
 */
function handleCopy(button) {
    const target = button.dataset.target;
    let textToCopy = '';
    
    if (target === 'summary') {
        textToCopy = elements.summaryContent.textContent;
    } else if (target === 'keypoints') {
        const points = Array.from(elements.keyPointsList.children)
            .map((li, index) => `${index + 1}. ${li.textContent}`)
            .join('\n');
        textToCopy = points;
    }
    
    // Copy to clipboard
    navigator.clipboard.writeText(textToCopy).then(() => {
        // Visual feedback
        const originalText = button.innerHTML;
        button.innerHTML = '<i class="fas fa-check"></i> Copied!';
        
        setTimeout(() => {
            button.innerHTML = originalText;
        }, 2000);
    }).catch(err => {
        console.error('Failed to copy:', err);
        alert('Failed to copy to clipboard');
    });
}

// ========== UI State Functions ==========

/**
 * Show loading state
 */
function showLoading() {
    elements.loadingState.style.display = 'block';
    elements.processBtn.disabled = true;
}

/**
 * Hide loading state
 */
function hideLoading() {
    elements.loadingState.style.display = 'none';
    elements.processBtn.disabled = false;
}

/**
 * Show error message
 */
function showError(message) {
    elements.errorMessage.textContent = message;
    elements.errorState.style.display = 'block';
}

/**
 * Hide error message
 */
function hideError() {
    elements.errorState.style.display = 'none';
}

/**
 * Show results section
 */
function showResults() {
    elements.resultsSection.style.display = 'block';
}

/**
 * Hide results section
 */
function hideResults() {
    elements.resultsSection.style.display = 'none';
}

// ========== Utility Functions ==========

/**
 * Validate YouTube URL
 */
function isValidYouTubeUrl(url) {
    const patterns = [
        /^(https?:\/\/)?(www\.)?youtube\.com\/watch\?v=[a-zA-Z0-9_-]{11}/,
        /^(https?:\/\/)?(www\.)?youtu\.be\/[a-zA-Z0-9_-]{11}/,
        /^(https?:\/\/)?(www\.)?youtube\.com\/embed\/[a-zA-Z0-9_-]{11}/
    ];
    
    return patterns.some(pattern => pattern.test(url));
}

/**
 * Log debug information (for development)
 */
function debug(...args) {
    if (window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1') {
        console.log('[DEBUG]', ...args);
    }
}

// Initialize
debug('Smart Video Learning Tool initialized');
