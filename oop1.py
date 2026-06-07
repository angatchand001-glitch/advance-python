class Employee:
    age = "56"
    faculty = "cs"

ramesh = Employee()
ramesh.address="somewhere"
print(ramesh.faculty, ramesh.age, ramesh.address)
    # HERE address IS INSTANCE ATTRIBUTE, age&faculty ARE CLASS ATTRIBUTE
    #instance attribute take preference over class attribute- it mean

class Employee:
    address = "unknow"
    age = "56"
    faculty = "cs"

ramesh = Employee()
ramesh.address="somewhere"
print(ramesh.faculty, ramesh.age, ramesh.address)
