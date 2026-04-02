class Dog:
    species="Canis familiaris"
    def __init__(self,name,age):
        self.name=name
        self.age=age
blu=Dog("Blu",10)
red=Dog("Red",15)
print("Blu is a {}".format(blu.__class__.species))
print("Red is also a {}".format(red.__class__.species))
print("{} is {} years old".format(blu.name,blu.age))
print("{} is {} years old".format(red.name,red.age))        