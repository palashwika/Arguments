#define function to calculate cube
def cube(number):
    return number*number*number

#define a function which will execute cub function if the user eneter number is divisible by 3
def by_three(number):
    if number%3==0:
        return cube(number)
    else:
        return False
    #display result
print(by_three(9)) #checks by three function first
print(by_three(4))

#def by_three(number):
   # if number%3==0:
       # return cube(number)
   # else:
        #return False  --> Driver code is the main part of program without which program will not show any output 