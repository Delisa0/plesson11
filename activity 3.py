from abc import ABC, abstractmethod
class animal(ABC):
    def move(self):
        pass

class human(animal):
    def move(self):
        print("I can walk/run")

class snake(animal):
    def move(self):
        print("I can slither")

class dog(animal):
    def move(self):
        print("I can bark")

class lion(animal):
    def move(self):
        print("I can roar")

R = human()
R.move()

K = snake()
K.move()

R= dog()
R.move()

K = lion()
K.move()