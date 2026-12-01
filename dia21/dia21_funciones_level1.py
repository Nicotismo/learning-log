#LEVEL 1 PROBLEMS
#OLD MACDONALD: Write a function that capitalizes the first and fourth letters of a name
 
#old_macdonald('macdonald') --> MacDonald
#Note: 'macdonald'.capitalize() returns 'Macdonald'

def old_macdonald(name):
    primera = name[:3].capitalize()     # 'mac'    → 'Mac'
    segunda = name[3:].capitalize()            # 'donald' → 'Donald'
    return primera + segunda

print(old_macdonald('macdonald'))   # esperado: MacDonald

###################################

#MASTER YODA: Given a sentence, return a sentence with the words reversed
#master_yoda('I am home') --> 'home am I'
#master_yoda('We are ready') --> 'ready are We'
#Note: The .join() method may be useful here. The .join() method allows you to join together strings in a list with some connector string. For example, some uses of the .join() method:

#>>> "--".join(['a','b','c'])
#>>> 'a--b--c'
#This means if you had a list of words you wanted to turn back into a sentence, you could just join them with a single space string:

#>>> " ".join(['Hello','world'])
#>>> "Hello world"
    

def master_yoda(text):
    palabras = text.split()             
    invertidas = palabras[::-1]        
    return ' '.join(invertidas)        

print(master_yoda('I am home'))       # esperado: home am I
print(master_yoda('We are ready'))    # esperado: ready are We
   
#################################

#ALMOST THERE: Given an integer n, return True if n is within 10 of either 100 or 200
#almost_there(90) --> True
#almost_there(104) --> True
#almost_there(150) --> False
#almost_there(209) --> True
#NOTE: abs(num) returns the absolute value of a number

def almost_there(n):
    return abs(100 - n) <= 10 or abs(200 - n) <= 10

print(almost_there(90))    # esperado: True
print(almost_there(104))   # esperado: True
print(almost_there(150))   # esperado: False
print(almost_there(209))   # esperado: True
