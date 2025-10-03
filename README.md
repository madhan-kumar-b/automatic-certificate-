# Computer Science Quiz & Certificate Generator

A comprehensive quiz application that tests computer science knowledge and generates certificates for successful completion.

## 🎯 Features

- **Interactive Quiz**: 10 computer science questions covering various topics
- **Multiple Choice**: Easy-to-use interface with A, B, C, D options
- **Automatic Scoring**: Real-time score calculation and performance feedback
- **Answer Review**: Detailed explanations for all questions
- **Certificate Generation**: Printable certificates for successful completion
- **Responsive Design**: Works on desktop and mobile devices
- **Auto-Demo Mode**: Demonstration mode showing correct answers

## 📚 Topics Covered

1. **Computer Architecture**: CPU, hardware components
2. **Programming Paradigms**: OOP, Functional, Procedural programming
3. **Algorithms**: Time complexity, sorting, searching
4. **Data Structures**: Stack, Queue, Arrays, Trees
5. **Networking**: HTTP, IP addresses, protocols
6. **Operating Systems**: Resource management, system functions
7. **Databases**: ACID properties, database concepts

## 🚀 How to Use

### Web Interface (Recommended)

1. **Open the Quiz**: Double-click `index.html` or open it in a web browser
2. **Take the Quiz**: Answer all 10 questions by clicking your preferred option
3. **Navigate**: Use Previous/Next buttons to review questions
4. **Submit**: Click "Submit Quiz" after answering all questions
5. **View Results**: See your score and performance feedback
6. **Review Answers**: Click "View Correct Answers" to see explanations
7. **Generate Certificate**: Click "Generate Certificate" if you pass
8. **Download Certificate**: Enter your name and download/print the certificate

### Python Command Line

1. **Run the Python script**:
   ```bash
   python quiz_runner.py
   ```
2. **Choose Mode**:
   - Interactive Mode: Answer questions yourself
   - Auto Mode: See demonstration with correct answers
3. **Follow prompts**: Answer questions when prompted
4. **View Results**: See your score and certificate data

### Auto-Demo Feature

- Click "Auto-Answer Quiz (Demo)" on the web interface
- Watch as the system automatically selects correct answers
- Perfect for demonstration purposes

## 🏆 Scoring System

- **Excellent (90-100%)**: A+ grade, outstanding knowledge
- **Good (70-89%)**: B+ grade, solid understanding  
- **Average (50-69%)**: C+ grade, room for improvement
- **Below Average (<50%)**: D grade, needs more study

## 📜 Certificate Features

- **Personalized**: Add your name to the certificate
- **Professional Design**: Clean, printable layout
- **Score Display**: Shows your exact score and percentage
- **Date Stamped**: Includes completion date
- **Downloadable**: Print or save as PDF

## 🛠️ Technical Details

### Files Structure
```
harithraproject/
├── index.html          # Main quiz interface
├── styles.css          # Styling and responsive design
├── script.js           # Quiz logic and interactions
├── quiz-data.js        # Question database
├── quiz_runner.py      # Python command-line version
└── README.md          # This file
```

### Technologies Used
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **Backend**: Python 3.x
- **Styling**: Custom CSS with gradients and animations
- **Data**: JSON format for questions and answers

## 🎓 Sample Questions

The quiz includes questions like:
- What does 'CPU' stand for?
- Which sorting algorithm has the best average-case time complexity?
- What is the time complexity of binary search?
- Which data structure follows LIFO principle?

## 🎨 Customization

### Adding Questions
Edit `quiz-data.js` to add new questions:
```javascript
{
    question: "Your question here?",
    options: ["Option A", "Option B", "Option C", "Option D"],
    correct: 0, // Index of correct answer (0-3)
    explanation: "Explanation of the correct answer"
}
```

### Styling
Modify `styles.css` to change:
- Color schemes
- Fonts and typography
- Layout and spacing
- Animation effects

### Certificate Design
Customize the certificate by editing the CSS classes:
- `.certificate`: Main certificate container
- `.certificate-header`: Title and border design
- `.recipient-name`: Name styling
- `.certificate-signature`: Signature area

## 🎯 Usage Examples

### For Educators
- Use as a computer science assessment tool
- Generate certificates for course completion
- Review mode helps students learn from mistakes

### For Students
- Self-assessment of computer science knowledge
- Study tool with detailed explanations
- Certificate as proof of knowledge

### For Recruiters
- Quick technical screening tool
- Standardized CS knowledge assessment
- Generate certificates for successful candidates

## 🔧 Browser Compatibility

- **Chrome**: Full support
- **Firefox**: Full support
- **Safari**: Full support
- **Edge**: Full support
- **Mobile Browsers**: Responsive design works on all devices

## 📱 Mobile Features

- Touch-friendly interface
- Responsive design for all screen sizes
- Easy navigation on mobile devices
- Certificate generation works on mobile

## ⚡ Performance

- Fast loading with optimized CSS/JS
- No external dependencies
- Works offline once loaded
- Smooth animations and transitions

## 🎉 Getting Started

1. **Download** all files to a folder
2. **Open** `index.html` in any web browser
3. **Start** taking the quiz immediately
4. **Generate** your certificate upon completion

No installation required - just open and use!

---

**Made with ❤️ for Computer Science Education**