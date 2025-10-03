# Computer Science Quiz - Demonstration Script
# This script shows all questions, answers, and generates a certificate

from datetime import datetime
import json

def demonstrate_quiz():
    print("🎯 COMPUTER SCIENCE QUIZ - COMPLETE DEMONSTRATION")
    print("="*70)
    print("📚 This shows all questions with correct answers and explanations")
    print("="*70)

    # Quiz questions and answers
    questions = [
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

    score = 0
    
    # Display all questions and answers
    for i, question in enumerate(questions):
        print(f"\n{'='*70}")
        print(f"📝 QUESTION {i+1} OF {len(questions)}")
        print(f"{'='*70}")
        print(f"\n❓ {question['question']}")
        print("\n📋 Options:")
        
        for j, option in enumerate(question['options']):
            marker = "✅" if j == question['correct'] else "  "
            print(f"   {marker} {chr(65+j)}. {option}")
        
        # Show correct answer
        correct_letter = chr(65 + question['correct'])
        correct_text = question['options'][question['correct']]
        print(f"\n🎯 CORRECT ANSWER: {correct_letter}. {correct_text}")
        print(f"💡 EXPLANATION: {question['explanation']}")
        
        score += 1  # Perfect score for demonstration
    
    # Show final results
    show_results(score, len(questions))
    generate_certificate(score, len(questions))

def show_results(score, total):
    percentage = (score / total) * 100
    
    print(f"\n{'='*70}")
    print("🎉 QUIZ COMPLETED - FINAL RESULTS")
    print(f"{'='*70}")
    print(f"📊 Final Score: {score}/{total} ({percentage:.0f}%)")
    
    if percentage >= 90:
        performance = "🏆 EXCELLENT! Outstanding computer science knowledge!"
        grade = "A+"
        emoji = "🥇"
    elif percentage >= 70:
        performance = "🥈 GOOD JOB! Solid understanding of CS fundamentals!"
        grade = "B+"
        emoji = "🥈"
    elif percentage >= 50:
        performance = "📖 NOT BAD! Keep studying to improve your knowledge!"
        grade = "C+"
        emoji = "🥉"
    else:
        performance = "📚 KEEP LEARNING! There's room for improvement!"
        grade = "D"
        emoji = "📚"
    
    print(f"{emoji} Performance Level: {performance}")
    print(f"🅰️  Final Grade: {grade}")
    print(f"{'='*70}")

def generate_certificate(score, total):
    percentage = (score / total) * 100
    current_date = datetime.now().strftime("%B %d, %Y")
    
    print(f"\n{'='*70}")
    print("📜 GENERATING CERTIFICATE...")
    print(f"{'='*70}")
    
    # Certificate template
    certificate = f"""
    {'='*70}
    
                    🏆 CERTIFICATE OF ACHIEVEMENT 🏆
    
    {'='*70}
    
                           This is to certify that
    
                            QUIZ PARTICIPANT
    
                          has successfully completed the
    
                      COMPUTER SCIENCE KNOWLEDGE QUIZ
    
    {'='*70}
    
                    📊 Score: {score}/{total} ({percentage:.0f}%)
                    📅 Date: {current_date}
                    🎯 Status: {"EXCELLENT PERFORMANCE" if percentage >= 90 else "SUCCESSFULLY COMPLETED"}
    
    {'='*70}
    
                            ________________________
                            Quiz Master
                            Harithira Quiz System
    
    {'='*70}
    """
    
    print(certificate)
    
    # Save certificate data to JSON
    cert_data = {
        "recipient_name": "Quiz Participant",
        "course_title": "Computer Science Knowledge Quiz",
        "score": f"{score}/{total} ({percentage:.0f}%)",
        "date": current_date,
        "status": "Successfully Completed",
        "grade": "A+" if percentage >= 90 else "B+" if percentage >= 70 else "C+" if percentage >= 50 else "D",
        "quiz_topics": [
            "Computer Architecture",
            "Programming Paradigms", 
            "Algorithms & Data Structures",
            "Networking Protocols",
            "Operating Systems",
            "Database Systems"
        ]
    }
    
    with open('certificate_data.json', 'w') as f:
        json.dump(cert_data, f, indent=4)
    
    print("✅ Certificate data saved to 'certificate_data.json'")
    print("🌐 Open 'index.html' in your web browser to:")
    print("   • Take the interactive quiz")
    print("   • Generate a printable certificate")
    print("   • Customize your name on the certificate")
    print("   • Download or print your certificate")

def show_quiz_summary():
    print("\n" + "="*70)
    print("📋 QUIZ SUMMARY & TOPICS COVERED")
    print("="*70)
    
    topics = [
        "🖥️  Computer Architecture (CPU, Hardware Components)",
        "🔧 Programming Paradigms (OOP, Functional, Procedural)",
        "⚡ Algorithm Complexity (Big O Notation, Time Complexity)", 
        "📊 Data Structures (Stack, Queue, Arrays, Trees)",
        "🌐 Network Protocols (HTTP, IP Addressing)",
        "🗂️  Database Concepts (ACID Properties)",
        "💻 Operating Systems (Resource Management)"
    ]
    
    for i, topic in enumerate(topics, 1):
        print(f"{i}. {topic}")
    
    print(f"\n{'='*70}")
    print("🎓 LEARNING OBJECTIVES ACHIEVED:")
    print("   ✅ Fundamental computer science concepts")
    print("   ✅ Programming and algorithm knowledge") 
    print("   ✅ System architecture understanding")
    print("   ✅ Network and database awareness")
    print(f"{'='*70}")

if __name__ == "__main__":
    demonstrate_quiz()
    show_quiz_summary()