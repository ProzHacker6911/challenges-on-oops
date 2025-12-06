class flashcard:
    def __init__(self,word,meaning):
        self.word =word
        self.meaning =meaning
    def __str__(self):
        return self.word + "(" + self.meaning + ")"
flash = []
print("Welcome to flash card application")
while True:
    word = str(input("Enter the word you want to add to the flashcard |HERE-->| "))
    meaning = str(input("Enter the meaning you want to add to the flashcard |HERE-->| "))
    flash.append(flashcard(word,meaning))
    option = int(input("enter 0 if u  want to add again to the flashcard otherwise enter 1 |HERE-->|"))
    if option:
        break
print("your flashcard")
for i in flash:
    print("><",i)