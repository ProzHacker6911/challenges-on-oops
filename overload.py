class a:
    def __init__(self,b):
        self.b = b
    def __lt__(self,other):
        if self.b < other.b:
            return "ob1 is less than ob2"
        else:
            return "ob2 is less than ob1"
    def __eq__(self,other):
        if self.b == other.b:
            return "both are  equal"
        else:
            return "not equal"
ob1 = a(2)
ob2 = a(1)
print("passed values:",ob1.b,ob2.b)
print(ob1 < ob2)
ob3 = a(98)
ob4 = a(989)
print("passed values:",ob3.b,ob4.b)
print(ob3 == ob4)