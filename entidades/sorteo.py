import random

class Sorteo:
    def __init__(self, num1, num2, num3, premio):
        self.num1 = num1
        self.num2 = num2
        self.num3 = num3
        self.premio = premio

    def realizar_sorteo(self):
        numero_random = random.randint(1,100)
        return [self.num1 == numero_random,
                self.num2 == numero_random,
                self.num3 == numero_random,
                self.premio if (self.num1 == numero_random or self.num2 == numero_random or self.num3 == numero_random) else 0]

        

        
          