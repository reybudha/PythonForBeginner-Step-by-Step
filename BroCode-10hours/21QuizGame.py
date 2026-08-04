# Python Quiz game.

questions = (("What is the largest planet in our solar system?"),
             ("What is the powerhouse of the cell?"),
             ("How many hearts does an octopus have?"),
             ("What is the only metal that is liquid at room temperature"))

options  = (("A. Mars" ,"B. Jupiter" ,"C. Earth", "D. Saturn"),
            ("A. Nucleus " ,"B. Ribosome" , "C. Mitochondria" , "D.Cytoplasm"),
            ("A. 2 ","B. 5 ","C. 3" , "D. 4"),
            ("A. Gallium ","B. Bromine" , "C. Cesium" , "D. Mercury"))

answer = ("A" , "C", "C", "D")
guesses = []
score = 0
question_num = 0


for question in questions:
    print("-----------------------")
    print(question)
    for option in options[question_num]:
        print(option)

    guess = input("Enter (A, B, C, D):  ").upper()
    guesses.append(guess)
    if guess == answer[question_num]:
        score +=1
        print("CORRECT !!")
    else:
        print("INCORRECT")
        print(f"{answer[question_num]} is the correct answer")
    question_num += 1

print("--------------------------")
print("        RESULTS           ")
print("--------------------------")

print("answer:  ", end="  ")
for answers in answer:
    print(answer, end="  ")
print()


print("gusses:  ", end="  ")
for guess in guesses:
    print(answer, end="  ")
print()

score = int(score / len(questions) * 100)
print(f"Your score is; {score} % ")

#WAtch bro code this is soemthing wrong.
