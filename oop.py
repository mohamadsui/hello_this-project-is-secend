

class bankacount():
    
    def __init__(self , balance , owner ):
        self.balance = balance
        self.owner = owner

    def deposit(self , amount):
        if amount <= 0 :
            print("مبلغ باید بیشتر از 0 باشد.")
            return
        self.balance += amount
        print(f"{amount} تومان واریز شد.")



    def withdraw(self , amount):
        if self.balance < amount :
            print("موجودی کافی نیست.")
            return

        if amount <= 0 :
            print("مبلع باید بیشتر از 0  باشد.")

        self.balance -= amount
        print(f"{amount} از مبلغ کم شد.")

    def show_balance(self):
        print(f"موجودی{self.owner}:{self.balance}")





acount = bankacount(10000 , "ali")

acount.deposit(1000)
acount.withdraw(2000)
acount.show_balance()

print("----------------------")

class nomre():
    def __init__(self , name , age):
        self.name = name
        self.grades = []
        self.age = age

    def grades(self):
        return self.grades.copy()
    def add_grade(self , grade):
        if  0 <= grade <=20 :
            self.grades.append(grade) 
        else:
            print("nomre most be 0 to 20.")

    def average(self):
        if not self.grades :
            return 0

        return sum(self.grades)/len(self.grades)

    def is_passed(self):
        return self.average() >= 10

    def show_info(self):
        print(f"name: {self.name} ")
        print(f"age : {self.age}")
        print(f"grades : {self.grades}")
        print(f"average : {self.average():.2f}")

        if self.is_passed():
            print("accept.")

        else:
            print("you fallllllll.")


student = nomre("mohsen" , 20)

student.add_grade(20)
student.add_grade(2)
student.add_grade(1)
student.add_grade(1)

student.show_info()