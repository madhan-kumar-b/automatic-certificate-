// Quiz Application JavaScript
class QuizApp {
    constructor() {
        this.questions = quizQuestions;
        this.currentQuestion = 0;
        this.userAnswers = new Array(this.questions.length).fill(null);
        this.score = 0;
        this.quizCompleted = false;
        
        this.initializeElements();
        this.setupEventListeners();
        this.displayQuestion();
    }
    
    initializeElements() {
        // Quiz elements
        this.quizContainer = document.getElementById('quiz-container');
        this.resultsContainer = document.getElementById('results-container');
        this.answersReview = document.getElementById('answers-review');
        this.certificateContainer = document.getElementById('certificate-container');
        
        // Question elements
        this.currentQuestionElement = document.getElementById('current-question');
        this.totalQuestionsElement = document.getElementById('total-questions');
        this.questionTextElement = document.getElementById('question-text');
        this.optionsContainer = document.getElementById('options-container');
        
        // Control elements
        this.prevBtn = document.getElementById('prev-btn');
        this.nextBtn = document.getElementById('next-btn');
        this.submitBtn = document.getElementById('submit-btn');
        this.progressFill = document.getElementById('progress-fill');
        
        // Results elements
        this.scoreDisplay = document.getElementById('score-display');
        this.performanceMessage = document.getElementById('performance-message');
        this.viewAnswersBtn = document.getElementById('view-answers-btn');
        this.generateCertificateBtn = document.getElementById('generate-certificate-btn');
        this.retakeQuizBtn = document.getElementById('retake-quiz-btn');
        
        // Answer review elements
        this.answersList = document.getElementById('answers-list');
        this.backToResultsBtn = document.getElementById('back-to-results-btn');
        
        // Certificate elements
        this.certificateName = document.getElementById('certificate-name');
        this.certificateScore = document.getElementById('certificate-score');
        this.certificateDate = document.getElementById('certificate-date');
        this.nameInput = document.getElementById('name-input');
        this.updateNameBtn = document.getElementById('update-name-btn');
        this.downloadCertificateBtn = document.getElementById('download-certificate-btn');
        this.backToResultsCertificateBtn = document.getElementById('back-to-results-certificate-btn');
        
        // Set total questions
        this.totalQuestionsElement.textContent = this.questions.length;
    }
    
    setupEventListeners() {
        this.prevBtn.addEventListener('click', () => this.previousQuestion());
        this.nextBtn.addEventListener('click', () => this.nextQuestion());
        this.submitBtn.addEventListener('click', () => this.submitQuiz());
        
        this.viewAnswersBtn.addEventListener('click', () => this.showAnswersReview());
        this.generateCertificateBtn.addEventListener('click', () => this.showCertificate());
        this.retakeQuizBtn.addEventListener('click', () => this.retakeQuiz());
        
        this.backToResultsBtn.addEventListener('click', () => this.showResults());
        this.backToResultsCertificateBtn.addEventListener('click', () => this.showResults());
        
        this.updateNameBtn.addEventListener('click', () => this.updateCertificateName());
        this.downloadCertificateBtn.addEventListener('click', () => this.downloadCertificate());
        
        // Enter key support for name input
        this.nameInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                this.updateCertificateName();
            }
        });
    }
    
    displayQuestion() {
        const question = this.questions[this.currentQuestion];
        
        // Update question counter
        this.currentQuestionElement.textContent = this.currentQuestion + 1;
        
        // Update question text
        this.questionTextElement.textContent = question.question;
        
        // Clear and populate options
        this.optionsContainer.innerHTML = '';
        question.options.forEach((option, index) => {
            const optionButton = document.createElement('button');
            optionButton.className = 'option';
            optionButton.textContent = `${String.fromCharCode(65 + index)}. ${option}`;
            optionButton.addEventListener('click', () => this.selectOption(index));
            
            // Mark as selected if user has already answered
            if (this.userAnswers[this.currentQuestion] === index) {
                optionButton.classList.add('selected');
            }
            
            this.optionsContainer.appendChild(optionButton);
        });
        
        // Update navigation buttons
        this.prevBtn.disabled = this.currentQuestion === 0;
        
        // Show submit button on last question, next button otherwise
        if (this.currentQuestion === this.questions.length - 1) {
            this.nextBtn.style.display = 'none';
            this.submitBtn.style.display = 'inline-block';
        } else {
            this.nextBtn.style.display = 'inline-block';
            this.submitBtn.style.display = 'none';
        }
        
        // Update progress bar
        const progress = ((this.currentQuestion + 1) / this.questions.length) * 100;
        this.progressFill.style.width = `${progress}%`;
    }
    
    selectOption(optionIndex) {
        // Remove previous selection
        const options = this.optionsContainer.querySelectorAll('.option');
        options.forEach(option => option.classList.remove('selected'));
        
        // Add selection to clicked option
        options[optionIndex].classList.add('selected');
        
        // Store user's answer
        this.userAnswers[this.currentQuestion] = optionIndex;
    }
    
    previousQuestion() {
        if (this.currentQuestion > 0) {
            this.currentQuestion--;
            this.displayQuestion();
        }
    }
    
    nextQuestion() {
        if (this.currentQuestion < this.questions.length - 1) {
            this.currentQuestion++;
            this.displayQuestion();
        }
    }
    
    submitQuiz() {
        // Check if all questions are answered
        const unanswered = this.userAnswers.findIndex(answer => answer === null);
        if (unanswered !== -1) {
            alert(`Please answer question ${unanswered + 1} before submitting.`);
            this.currentQuestion = unanswered;
            this.displayQuestion();
            return;
        }
        
        // Calculate score
        this.score = 0;
        this.userAnswers.forEach((answer, index) => {
            if (answer === this.questions[index].correct) {
                this.score++;
            }
        });
        
        this.quizCompleted = true;
        this.showResults();
    }
    
    showResults() {
        this.hideAllContainers();
        this.resultsContainer.style.display = 'block';
        
        // Display score
        const percentage = Math.round((this.score / this.questions.length) * 100);
        this.scoreDisplay.textContent = `${this.score}/${this.questions.length} (${percentage}%)`;
        
        // Display performance message
        let message, messageClass;
        if (percentage >= 90) {
            message = "Excellent! You have outstanding knowledge of computer science concepts.";
            messageClass = "excellent";
        } else if (percentage >= 70) {
            message = "Good job! You have a solid understanding of computer science fundamentals.";
            messageClass = "good";
        } else if (percentage >= 50) {
            message = "Not bad! Consider reviewing some computer science concepts to improve your knowledge.";
            messageClass = "average";
        } else {
            message = "Keep studying! There's room for improvement in your computer science knowledge.";
            messageClass = "poor";
        }
        
        this.performanceMessage.textContent = message;
        this.performanceMessage.className = `performance-message ${messageClass}`;
    }
    
    showAnswersReview() {
        this.hideAllContainers();
        this.answersReview.style.display = 'block';
        
        // Generate answers review
        this.answersList.innerHTML = '';
        this.questions.forEach((question, index) => {
            const answerItem = document.createElement('div');
            const isCorrect = this.userAnswers[index] === question.correct;
            
            answerItem.className = `answer-item ${isCorrect ? 'correct' : 'incorrect'}`;
            
            const userAnswerText = this.userAnswers[index] !== null 
                ? question.options[this.userAnswers[index]] 
                : 'No answer selected';
            
            answerItem.innerHTML = `
                <div class="answer-question">Question ${index + 1}: ${question.question}</div>
                <div class="answer-details">
                    <div class="your-answer ${isCorrect ? '' : 'incorrect-answer'}">
                        Your answer: ${userAnswerText}
                    </div>
                    <div class="correct-answer">
                        Correct answer: ${question.options[question.correct]}
                    </div>
                    <div class="explanation">
                        <strong>Explanation:</strong> ${question.explanation}
                    </div>
                </div>
            `;
            
            this.answersList.appendChild(answerItem);
        });
    }
    
    showCertificate() {
        this.hideAllContainers();
        this.certificateContainer.style.display = 'block';
        
        // Set certificate details
        const percentage = Math.round((this.score / this.questions.length) * 100);
        this.certificateScore.textContent = `${this.score}/${this.questions.length} (${percentage}%)`;
        this.certificateDate.textContent = new Date().toLocaleDateString('en-US', {
            year: 'numeric',
            month: 'long',
            day: 'numeric'
        });
        
        // Set default name if empty
        if (!this.certificateName.textContent.trim()) {
            this.certificateName.textContent = 'Quiz Participant';
        }
    }
    
    updateCertificateName() {
        const name = this.nameInput.value.trim();
        if (name) {
            this.certificateName.textContent = name;
            this.nameInput.value = '';
        } else {
            alert('Please enter a valid name.');
        }
    }
    
    downloadCertificate() {
        // Hide certificate actions for printing
        const actions = document.querySelector('.certificate-actions');
        const originalDisplay = actions.style.display;
        actions.style.display = 'none';
        
        // Print certificate
        window.print();
        
        // Restore certificate actions
        setTimeout(() => {
            actions.style.display = originalDisplay;
        }, 1000);
    }
    
    retakeQuiz() {
        // Reset quiz state
        this.currentQuestion = 0;
        this.userAnswers = new Array(this.questions.length).fill(null);
        this.score = 0;
        this.quizCompleted = false;
        
        // Show quiz and update display
        this.hideAllContainers();
        this.quizContainer.style.display = 'block';
        this.displayQuestion();
    }
    
    hideAllContainers() {
        this.quizContainer.style.display = 'none';
        this.resultsContainer.style.display = 'none';
        this.answersReview.style.display = 'none';
        this.certificateContainer.style.display = 'none';
    }
}

// Auto-answer function for demonstration
function autoAnswerQuiz() {
    const app = window.quizApp;
    if (!app) return;
    
    // Automatically select correct answers
    const correctAnswers = quizQuestions.map(q => q.correct);
    
    let questionIndex = 0;
    const answerInterval = setInterval(() => {
        if (questionIndex >= correctAnswers.length) {
            clearInterval(answerInterval);
            // Submit the quiz after a short delay
            setTimeout(() => {
                app.submitQuiz();
            }, 500);
            return;
        }
        
        // Go to the question
        app.currentQuestion = questionIndex;
        app.displayQuestion();
        
        // Select the correct answer
        setTimeout(() => {
            app.selectOption(correctAnswers[questionIndex]);
            questionIndex++;
        }, 300);
        
    }, 800);
}

// Initialize quiz when page loads
document.addEventListener('DOMContentLoaded', () => {
    window.quizApp = new QuizApp();
    
    // Add a button to auto-answer for demonstration
    const header = document.querySelector('header');
    const autoAnswerBtn = document.createElement('button');
    autoAnswerBtn.textContent = 'Auto-Answer Quiz (Demo)';
    autoAnswerBtn.className = 'btn btn-info';
    autoAnswerBtn.style.marginTop = '10px';
    autoAnswerBtn.addEventListener('click', autoAnswerQuiz);
    header.appendChild(autoAnswerBtn);
});