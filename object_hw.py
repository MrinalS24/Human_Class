class Human():
    def __init__(self):
        self.name = "Mrinal"
        self.age = 14
        self.nationality = "India"
        self.occupation = "Student"
        self.gender = "Female"
        self.religion = "Hindu"
        self.birthday = "24/07/2011"
        self.residence = "Netherlands"
        self.hobby = "reading"
        self.hometown = "Raebareli"
        self.father = "Deep Singh"
        self.mother = "Shikha Gupta"
        self.sibling = "Shashank"
    
    def display(self):
        print(f"My name is {self.name} and my age is {self.age}. I am from {self.nationality}. I am a {self.occupation}. My family includes {self.father}, {self.mother} and {self.sibling}. I was born on {self.birthday} in {self.hometown}. I currently live in {self.residence}. I am a {self.religion}")



mili_human = Human()
mili_human.display()

print("\n")


pihu_human = Human()
pihu_human.name = "Pihu"
pihu_human.age = 16

pihu_human.display()