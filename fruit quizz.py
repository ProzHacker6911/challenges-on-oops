import random
class fruitquiz:
    def __init__(self):
        self.fruits = {"apple":"red","banana":"yellow","orange":"orange"}
    def quiz(self):
        while True:
            fruit,color = random.choice(list(self.fruits.items()))
            print("What is the color of: ",fruit)
            user_answer = str(input())
            if user_answer.lower()==color:
                print("correct answer")
            else:
                print("wrong answer")
print("welcome to fruit quiz")
ob = fruitquiz()
ob.quiz()