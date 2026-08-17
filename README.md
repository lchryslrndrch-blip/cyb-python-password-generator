## cyb-python-password-generator
A password generator that has a customizable length. Based on a tutorial from Code with Josh: How to Generate Secure Random Passwords in Python [String &amp; Secrets] - Easy Edition. 

https://www.youtube.com/watch?v=yEqgL7jzpGY

This project is part of my early journey into Python programming and
cybersecurity, focusing on secure password generation and basic
security concepts.
## Features:
- custom password length
- uses python's 'secrets' module for security-oriented randomness
- password length is limited to 8-32 characters
## HOW IT WORKS
The program allows the user to choose a password length and generates a random password from the desired length
The program uses 'secrets.choice()' rather than 'random.choice()'. This is because 'secrets' is designed for making cryptographically stronger random values.
## REQUIREMENTS
- Python 3.x
- no external libraries are required.
## HOW TO RUN
1. Clone this repository
2. Open a terminal in the project folder
3. Run:
 ```bash
python password_generator.py
```
4. Enter your desired password length
## WHAT I LEARNT
While making this project, I practiced:
- Functions
- Conditional statements
- Loops
- String manipulation
- User input
- Python's secrets module
- Basic password-generation concepts
This is my first coding project ever
## Disclaimer
This project is intended for educational purposes and is not intended to replace a professional password manager. 
