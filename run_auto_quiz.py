import sys
import subprocess

# Run the quiz in auto mode by providing input "2"
process = subprocess.Popen([sys.executable, 'quiz_runner.py'], 
                          stdin=subprocess.PIPE, 
                          stdout=subprocess.PIPE, 
                          stderr=subprocess.PIPE, 
                          text=True)

# Send "2" to select auto mode
stdout, stderr = process.communicate(input="2\n")

print("Quiz Output:")
print("=" * 60)
print(stdout)

if stderr:
    print("\nErrors:")
    print(stderr)