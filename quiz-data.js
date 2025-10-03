// Computer Science Quiz Questions
const quizQuestions = [
    {
        question: "What does 'CPU' stand for?",
        options: [
            "Central Processing Unit",
            "Computer Personal Unit", 
            "Central Program Unit",
            "Computer Processing Unit"
        ],
        correct: 0,
        explanation: "CPU stands for Central Processing Unit, which is the main component that executes instructions in a computer."
    },
    {
        question: "Which of the following is a programming paradigm?",
        options: [
            "Object-Oriented Programming",
            "Functional Programming",
            "Procedural Programming",
            "All of the above"
        ],
        correct: 3,
        explanation: "All mentioned options (OOP, Functional, and Procedural) are different programming paradigms or approaches to programming."
    },
    {
        question: "What is the time complexity of binary search algorithm?",
        options: [
            "O(n)",
            "O(log n)",
            "O(n²)",
            "O(1)"
        ],
        correct: 1,
        explanation: "Binary search has O(log n) time complexity because it divides the search space in half with each iteration."
    },
    {
        question: "Which data structure follows Last In First Out (LIFO) principle?",
        options: [
            "Queue",
            "Array",
            "Stack",
            "Linked List"
        ],
        correct: 2,
        explanation: "Stack follows the LIFO principle where the last element added is the first one to be removed."
    },
    {
        question: "What does 'HTTP' stand for?",
        options: [
            "HyperText Transfer Protocol",
            "High Transfer Text Protocol",
            "HyperText Transport Protocol",
            "High Text Transfer Protocol"
        ],
        correct: 0,
        explanation: "HTTP stands for HyperText Transfer Protocol, which is used for transferring web pages on the internet."
    },
    {
        question: "Which sorting algorithm has the best average-case time complexity?",
        options: [
            "Bubble Sort",
            "Selection Sort",
            "Merge Sort",
            "Insertion Sort"
        ],
        correct: 2,
        explanation: "Merge Sort has O(n log n) time complexity in all cases (best, average, and worst), making it one of the most efficient sorting algorithms."
    },
    {
        question: "What is the primary purpose of an operating system?",
        options: [
            "To manage hardware resources",
            "To provide user interface",
            "To run applications",
            "All of the above"
        ],
        correct: 3,
        explanation: "An operating system manages hardware resources, provides user interfaces, runs applications, and handles system security and file management."
    },
    {
        question: "In database terminology, what does 'ACID' represent?",
        options: [
            "Atomicity, Consistency, Isolation, Durability",
            "Access, Control, Integration, Data",
            "Automatic, Consistent, Independent, Durable",
            "Advanced, Centralized, Integrated, Database"
        ],
        correct: 0,
        explanation: "ACID represents Atomicity, Consistency, Isolation, and Durability - the four key properties of database transactions."
    },
    {
        question: "What is the maximum number of nodes at level 'k' in a binary tree?",
        options: [
            "2^k",
            "2^(k-1)",
            "2^(k+1)",
            "k^2"
        ],
        correct: 0,
        explanation: "In a binary tree, the maximum number of nodes at level k is 2^k (assuming the root is at level 0)."
    },
    {
        question: "Which of the following is NOT a valid IP address?",
        options: [
            "192.168.1.1",
            "10.0.0.1", 
            "256.1.1.1",
            "127.0.0.1"
        ],
        correct: 2,
        explanation: "256.1.1.1 is not valid because each octet in an IPv4 address must be between 0 and 255. 256 exceeds this range."
    }
];

// Export for use in main script
if (typeof module !== 'undefined' && module.exports) {
    module.exports = quizQuestions;
}