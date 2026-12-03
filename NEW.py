from abc import ABC , abstractmethod
import os
import time 
def clear():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')

def sleep():
    time.sleep(1)

def get_num(mesg):
    while True:
        try:
            return float(input(mesg))
        except ValueError:
            print("please enter a number")
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Triangle(Shape):
    def __init__(self,base,height):
        self.base = base
        self.height = height
    @property
    def area(self):
        return 0.5 * self.base * self.height

    
class Rectangle(Shape):
    def __init__(self,width,length):
        self.width = width
        self.length = length

    @property
    def area(self):
         return self.length * self.width

class Square(Shape):
    def __init__(self,side):
        self.side = side 

    @property
    def area(self):
        return self.side * self.side

while True:
    print("----Welcome to area program!----")
    print("1) triangle ")
    print('2) rectangle ')
    print("3) square ")
    print("4) Exit ")


    types = input("please choice 1 , 2 , 3 or 4: ")

    if types == '1':
        clear()
        sleep()
        height = get_num("please enter the height : ")
        base = get_num("please enter the base : ")
        triangle = Triangle(base,height)
        print(f"the area of triangle is {triangle.area}")
        input("press enter to continue....")
        clear()
    elif types == '2':
        clear()
        sleep()
        width = get_num("please enter the width : ")
        length = get_num("please enter the length : ")
        rectangle = Rectangle(width,length)
        print(f'the area of rectangle is {rectangle.area}')
        input("press enter to continue....")
        clear()
    elif types == '3':
        clear()
        sleep()
        side = get_num("Enter the side : ")
        square = Square(side)
        print(f'the area of square is {square.area}')
        input("press enter to continue....")
        clear()
    elif types == '4':
        print("Ok bey ......")
        break
    else:
        print("pleas enter a 1 , 2 , 3 or 4 !")
        sleep()