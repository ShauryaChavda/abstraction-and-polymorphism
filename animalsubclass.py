from abc import ABC , abstractmethod
class animal(ABC):
    def move(self):
        pass
class human(animal):
    def move(self):
        print(" I can walk and run.")
class snake(animal):
    def move(self):
        print(" I can slither")
class bird(animal):
    def move(self):
        print(" I can fly")
class lion(animal):
    def move(self):
        print(" I can crawl")
h=human()
h.move()
s=snake()
h.move()
b=bird()
h.move()
l=lion()
h.move()