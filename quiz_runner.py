# Computer Science Quiz Runner
# This script demonstrates the quiz functionality

import time
import json
from datetime import datetime

class QuizDemo:
    def __init__(self):
        # Quiz questions and answers (same as in JavaScript)
        self.questions = [
            {
                "question": "What does 'CPU' stand for?",
                "options": [
                    "Central Processing Unit",
                    "Computer Personal Unit", 
                    "Central Program Unit",
                    "Computer Processing Unit"
                ],
                "correct": 0,
                "explanation": "CPU stands for Central Processing Unit, which is the main component that executes instructions in a computer."
            },
            {
                "question": "Which of the following is a programming paradigm?",
                "options": [
                    "Object-Oriented Programming",
                    "Functional Programming",
                    "Procedural Programming",
                    "All of the above"
                ],
                "correct": 3,
                "explanation": "All mentioned options (OOP, Functional, and Procedural) are different programming paradigms or approaches to programming."
            },
            {
                "question": "What is the time complexity of binary search algorithm?",
                "options": [
                    "O(n)",
                    "O(log n)",
                    "O(n²)",
                    "O(1)"
                ],
                "correct": 1,
                "explanation": "Binary search has O(log n) time complexity because it divides the search space in half with each iteration."
            },
            {
                "question": "Which data structure follows Last In First Out (LIFO) principle?",
                "options": [
                    "Queue",
                    "Array",
                    "Stack",
                    "Linked List"
                ],
                "correct": 2,
                "explanation": "Stack follows the LIFO principle where the last element added is the first one to be removed."
            },
            {
                "question": "What does 'HTTP' stand for?",
                "options": [
                    "HyperText Transfer Protocol",
                    "High Transfer Text Protocol",
                    "HyperText Transport Protocol",
                    "High Text Transfer Protocol"
                ],
                "correct": 0,
                "explanation": "HTTP stands for HyperText Transfer Protocol, which is used for transferring web pages on the internet."
            },
            {
                "question": "Which sorting algorithm has the best average-case time complexity?",
                "options": [
                    "Bubble Sort",
                    "Selection Sort",
                    "Merge Sort",
                    "Insertion Sort"
                ],
                "correct": 2,
                "explanation": "Merge Sort has O(n log n) time complexity in all cases (best, average, and worst), making it one of the most efficient sorting algorithms."
            },
            {
                "question": "What is the primary purpose of an operating system?",
                "options": [
                    "To manage hardware resources",
                    "To provide user interface",
                    "To run applications",
                    "All of the above"
                ],
                "correct": 3,
                "explanation": "An operating system manages hardware resources, provides user interfaces, runs applications, and handles system security and file management."
            },
            {
                "question": "In database terminology, what does 'ACID' represent?",
                "options": [
                    "Atomicity, Consistency, Isolation, Durability",
                    "Access, Control, Integration, Data",
                    "Automatic, Consistent, Independent, Durable",
                    "Advanced, Centralized, Integrated, Database"
                ],
                "correct": 0,
                "explanation": "ACID represents Atomicity, Consistency, Isolation, and Durability - the four key properties of database transactions."
            },
            {
                "question": "What is the maximum number of nodes at level 'k' in a binary tree?",
                "options": [
                    "2^k",
                    "2^(k-1)",
                    "2^(k+1)",
                    "k^2"
                ],
                "correct": 0,
                "explanation": "In a binary tree, the maximum number of nodes at level k is 2^k (assuming the root is at level 0)."
            },
            {
                "question": "Which of the following is NOT a valid IP address?",
                "options": [
                    "192.168.1.1",
                    "10.0.0.1", 
                    "256.1.1.1",
                    "127.0.0.1"
                ],
                "correct": 2,
                "explanation": "256.1.1.1 is not valid because each octet in an IPv4 address must be between 0 and 255. 256 exceeds this range."
            }
        ]
        
        self.user_answers = []
        self.score = 0
    
    def display_question(self, question_num, question):
        print(f"\n{'='*60}")
        print(f"Question {question_num + 1} of {len(self.questions)}")
        print(f"{'='*60}")
        print(f"\n{question['question']}\n")
        
        for i, option in enumerate(question['options']):
            print(f"{chr(65 + i)}. {option}")
        
        print(f"\n{'='*60}")
    
    def run_quiz_auto(self):
        print("🎯 COMPUTER SCIENCE QUIZ - AUTO MODE")
        print("📚 This demonstrates the quiz with correct answers")
        print("\n" + "="*60)
        
        for i, question in enumerate(self.questions):
            self.display_question(i, question)
            
            # Automatically select correct answer
            correct_answer = question['correct']
            answer_letter = chr(65 + correct_answer)
            
            print(f"\n✅ Auto-selecting: {answer_letter}. {question['options'][correct_answer]}")
            print(f"📖 Explanation: {question['explanation']}")
            
            self.user_answers.append(correct_answer)
            if correct_answer == question['correct']:
                self.score += 1
                print("✓ Correct!")
            else:
                print("✗ Incorrect!")
            
            time.sleep(1)  # Pause for readability
        
        self.show_results()
    
    def run_quiz_interactive(self):
        print("🎯 COMPUTER SCIENCE QUIZ - INTERACTIVE MODE")
        print("📚 Answer each question by selecting A, B, C, or D")
        print("\n" + "="*60)
        
        for i, question in enumerate(self.questions):
            self.display_question(i, question)
            
            # Get user input
            while True:
                answer = input("\nYour answer (A/B/C/D): ").upper().strip()
                if answer in ['A', 'B', 'C', 'D']:
                    answer_index = ord(answer) - ord('A')
                    self.user_answers.append(answer_index)
                    
                    if answer_index == question['correct']:
                        self.score += 1
                        print("✓ Correct!")
                    else:
                        print("✗ Incorrect!")
                        print(f"Correct answer: {chr(65 + question['correct'])}. {question['options'][question['correct']]}")
                    
                    print(f"📖 Explanation: {question['explanation']}")
                    break
                else:
                    print("Please enter A, B, C, or D")
        
        self.show_results()
    
    def show_results(self):
        percentage = round((self.score / len(self.questions)) * 100)
        
        print(f"\n{'='*60}")
        print("🎉 QUIZ RESULTS")
        print(f"{'='*60}")
        print(f"📊 Score: {self.score}/{len(self.questions)} ({percentage}%)")
        
        if percentage >= 90:
            performance = "🏆 Excellent! Outstanding computer science knowledge!"
            grade = "A+"
        elif percentage >= 70:
            performance = "🥈 Good job! Solid understanding of CS fundamentals!"
            grade = "B+"
        elif percentage >= 50:
            performance = "📖 Not bad! Keep studying to improve your knowledge!"
            grade = "C+"
        else:
            performance = "📚 Keep learning! There's room for improvement!"
            grade = "D"
        
        print(f"🎯 Performance: {performance}")
        print(f"🅰️  Grade: {grade}")
        
        # Generate certificate data
        self.generate_certificate_data(percentage, grade)
    
    def generate_certificate_data(self, percentage, grade):
        certificate_data = {
            "recipient_name": "Quiz Participant",
            "course_title": "Computer Science Knowledge Quiz",
            "score": f"{self.score}/{len(self.questions)} ({percentage}%)",
            "grade": grade,
            "date": datetime.now().strftime("%B %d, %Y"),
            "completion_status": "Successfully Completed" if percentage >= 50 else "Participated"
        }
        
        # Save certificate data
        with open('certificate_data.json', 'w') as f:
            json.dump(certificate_data, f, indent=2)
        
        print(f"\n📜 Certificate data saved to 'certificate_data.json'")
        print(f"🌐 Open 'index.html' in a web browser to generate and download your certificate!")
        
        self.display_certificate_preview(certificate_data)
    
    def display_certificate_preview(self, cert_data):
        print(f"\n{'='*60}")
        print("📜 CERTIFICATE PREVIEW")
        print(f"{'='*60}")
        print(f"""
        🏆 CERTIFICATE OF ACHIEVEMENT 🏆
        
        This is to certify that
        
        {cert_data['recipient_name'].upper()}
        
        has {cert_data['completion_status'].lower()} the
        
        COMPUTER SCIENCE KNOWLEDGE QUIZ
        
        Score: {cert_data['score']}
        Grade: {cert_data['grade']}
        Date: {cert_data['date']}
        
        ________________________________
        Quiz Master - Harithira Quiz System
        """)
        print(f"{'='*60}")

def main():
    print("🖥️  Welcome to the Computer Science Quiz System!")
    print("\nChoose your mode:")
    print("1. Interactive Mode (Answer questions yourself)")
    print("2. Auto Mode (See correct answers)")
    
    while True:
        choice = input("\nEnter your choice (1 or 2): ").strip()
        if choice in ['1', '2']:
            break
        print("Please enter 1 or 2")
    
    quiz = QuizDemo()
    
    if choice == '1':
        quiz.run_quiz_interactive()
    else:
        quiz.run_quiz_auto()

if __name__ == "__main__":
    main()