// Sample texts for typing test
const sampleTexts = [
    "The quick brown fox jumps over the lazy dog. Programming is an art that requires patience and practice.",
    "Data structures and algorithms form the foundation of computer science. Understanding them is crucial for any developer.",
    "JavaScript is a versatile language used for web development. It allows developers to create interactive and dynamic websites.",
    "Practice makes perfect when it comes to typing. Consistent practice will improve your speed and accuracy over time.",
    "Computer science involves problem solving and logical thinking. Algorithms help us solve complex problems efficiently."
];

// DSA: Using a Queue-like structure to manage text
class TextQueue {
    constructor(text) {
        this.text = text;
        this.currentIndex = 0;
        this.chars = text.split('');
    }
    
    getCurrentChar() {
        return this.chars[this.currentIndex];
    }
    
    getRemainingText() {
        return this.text.substring(this.currentIndex);
    }
    
    moveNext() {
        if (this.currentIndex < this.chars.length) {
            this.currentIndex++;
        }
    }
    
    isComplete() {
        return this.currentIndex >= this.chars.length;
    }
    
    getProgress() {
        return this.currentIndex;
    }
}

// DSA: Using a Map to track statistics
class TypingStats {
    constructor() {
        this.totalChars = 0;
        this.correctChars = 0;
        this.incorrectChars = 0;
        this.startTime = null;
        this.endTime = null;
    }
    
    recordChar(isCorrect) {
        this.totalChars++;
        if (isCorrect) {
            this.correctChars++;
        } else {
            this.incorrectChars++;
        }
    }
    
    start() {
        this.startTime = Date.now();
    }
    
    stop() {
        this.endTime = Date.now();
    }
    
    getElapsedTime() {
        if (!this.startTime) return 0;
        const end = this.endTime || Date.now();
        return (end - this.startTime) / 1000; // in seconds
    }
    
    calculateWPM() {
        const timeInMinutes = this.getElapsedTime() / 60;
        if (timeInMinutes === 0) return 0;
        // Standard: 5 characters = 1 word
        const wordsTyped = this.correctChars / 5;
        return Math.round(wordsTyped / timeInMinutes);
    }
    
    calculateAccuracy() {
        if (this.totalChars === 0) return 0;
        return Math.round((this.correctChars / this.totalChars) * 100);
    }
}

// Global state
let textQueue = null;
let stats = null;
let timerInterval = null;
let timeLeft = 30;
let isActive = false;

const textDisplay = document.getElementById('textDisplay');
const inputArea = document.getElementById('inputArea');
const startBtn = document.getElementById('startBtn');
const timerDisplay = document.querySelector('.timer');
const wpmDisplay = document.getElementById('wpm');
const accuracyDisplay = document.getElementById('accuracy');

// Algorithm: Random text selection
function getRandomText() {
    const randomIndex = Math.floor(Math.random() * sampleTexts.length);
    return sampleTexts[randomIndex];
}

// Algorithm: Render text with highlighting
function renderText() {
    if (!textQueue) return;
    
    const text = textQueue.text;
    const currentIndex = textQueue.getProgress();
    const userInput = inputArea.value;
    
    let html = '';
    
    for (let i = 0; i < text.length; i++) {
        let char = text[i];
        let className = '';
        
        if (i < userInput.length) {
            // Already typed
            if (text[i] === userInput[i]) {
                className = 'correct';
            } else {
                className = 'incorrect';
            }
        } else if (i === userInput.length) {
            // Current position
            className = 'current';
        }
        
        html += `<span class="${className}">${char === ' ' ? '&nbsp;' : char}</span>`;
    }
    
    textDisplay.innerHTML = html;
}

// Algorithm: Timer countdown
function startTimer() {
    timerInterval = setInterval(() => {
        timeLeft--;
        timerDisplay.textContent = timeLeft;
        
        if (timeLeft <= 0) {
            endTest();
        }
    }, 1000);
}

// Algorithm: Process user input
function processInput() {
    if (!isActive || !textQueue) return;
    
    const userInput = inputArea.value;
    const expectedText = textQueue.text;
    const currentIndex = userInput.length - 1;
    
    if (currentIndex >= 0 && currentIndex < expectedText.length) {
        const isCorrect = userInput[currentIndex] === expectedText[currentIndex];
        stats.recordChar(isCorrect);
        
        // Update WPM and accuracy in real-time
        updateStats();
    }
    
    renderText();
    
    // Check if user completed the text
    if (userInput.length >= expectedText.length) {
        // Text completed, but timer continues
        inputArea.disabled = true;
    }
}

// Algorithm: Update statistics display
function updateStats() {
    const wpm = stats.calculateWPM();
    const accuracy = stats.calculateAccuracy();
    
    wpmDisplay.textContent = wpm;
    accuracyDisplay.textContent = accuracy + '%';
}

// Algorithm: Start the test
function startTest() {
    const text = getRandomText();
    textQueue = new TextQueue(text);
    stats = new TypingStats();
    
    timeLeft = 30;
    isActive = true;
    
    inputArea.value = '';
    inputArea.disabled = false;
    startBtn.disabled = true;
    
    stats.start();
    startTimer();
    renderText();
    inputArea.focus();
}

// Algorithm: End the test
function endTest() {
    isActive = false;
    stats.stop();
    
    if (timerInterval) {
        clearInterval(timerInterval);
        timerInterval = null;
    }
    
    inputArea.disabled = true;
    startBtn.disabled = false;
    
    updateStats();
    
    // Show final results
    alert(`Test Complete!\nWPM: ${stats.calculateWPM()}\nAccuracy: ${stats.calculateAccuracy()}%`);
}

// Event listeners
startBtn.addEventListener('click', startTest);

inputArea.addEventListener('input', () => {
    if (isActive) {
        processInput();
    }
});

// Prevent default behavior for certain keys
inputArea.addEventListener('keydown', (e) => {
    if (e.key === 'Tab' || (e.key === 'Enter' && !e.shiftKey)) {
        e.preventDefault();
    }
});


