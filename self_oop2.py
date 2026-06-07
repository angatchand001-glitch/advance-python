# class Employee:
#     age = "56"
#     faculty = "cs"
    

#     def getInfo(self):
#         print(f"age is {self.age} and faculty is {self.faculty}")

# ramesh = Employee()
# ramesh.getInfo()

#         #INIT METHOD


class Employee:
    age = "56"
    faculty = "cs"
    salary = 7000000

    def __init__(self, age, faculty, salary): # dunder method which is automatically call
        self.name= age 
        self.faculty = faculty
        self.salary = salary

ramesh = Employee("Angat", "Engineer", 7000000)
print(ramesh.age, ramesh.faculty, ramesh.salary)
