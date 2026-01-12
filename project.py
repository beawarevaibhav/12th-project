print("WELCOME TO CYBER SECURITY QUIZ")
print("------------------------------")

score = 0

questions = [
    ["1. Cyber security means:",
     "A. Repairing computers",
     "B. Protecting computers and data from online threats",
     "C. Buying new software",
     "D. Using the internet",
     "B"],

    ["2. Which of the following is an example of personal information?",
     "A. Your favourite colour",
     "B. Your mobile number",
     "C. Name of a game",
     "D. Weather report",
     "B"],

    ["3. Hacking means:",
     "A. Using a computer legally",
     "B. Gaining unauthorized access to a computer system",
     "C. Writing programs",
     "D. Installing software",
     "B"],

    ["4. A firewall is used to:",
     "A. Increase computer speed",
     "B. Protect computers from unauthorized network access",
     "C. Store files",
     "D. Print documents",
     "B"],

    ["5. Which of the following is a cyber crime?",
     "A. Data backup",
     "B. Software update",
     "C. Online identity theft",
     "D. File sharing",
     "C"],

    ["6. A strong password should:",
     "A. Be your name",
     "B. Be very short",
     "C. Include letters, numbers, and symbols",
     "D. Be shared with friends",
     "C"],

    ["7. Encryption means:",
     "A. Deleting data",
     "B. Locking data so only authorized people can read it",
     "C. Copying data",
     "D. Printing data",
     "B"],

    ["8. Which of the following helps keep your online account safe?",
     "A. Sharing passwords with friends",
     "B. Clicking unknown links",
     "C. Logging out after use",
     "D. Using the same password everywhere",
     "C"],

    ["9. Which password is the hardest to guess?",
     "A. harshit123",
     "B. password",
     "C. 123456",
     "D. H@r9$T_21",
     "D"],

    ["10. Two-factor authentication (2FA) means:",
     "A. Using two computers",
     "B. Using two passwords",
     "C. Using a password and an extra verification code",
     "D. Turning off the internet",
     "C"]
]

for q in questions:
    print("\n" + q[0])
    print(q[1])
    print(q[2])
    print(q[3])
    print(q[4])

    ans = input("Enter your answer (A/B/C/D): ").upper()

    if ans == q[5]:
        print("Correct Answer")
        score = score + 1
    else:
        print("Wrong Answer")

print("\nQuiz Completed")
print("Your Score:", score, "/10")
