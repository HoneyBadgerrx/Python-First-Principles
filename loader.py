class Animal:
    def __init__(self, name):
        self.name = name
    def sit(self):
        print(f"{self.name.title()} is sitting!")

dog = Animal('Labrador')
dog.sit()
doggo = Animal('retreiver')
doggo.sit()
