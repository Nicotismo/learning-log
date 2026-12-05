# map(funcion, lista) aplica la función a cada elemento.
# filter(funcion, lista) se queda solo con los elementos donde la función da True.
# lambda x: x * 2 es una función de una línea, sin def y sin return.

def square (num):
    return num**2
my_nums = [1,2,3,4,5]

for item in map(square,my_nums):
    print(item)
#this will apply the function into every item in the list
#this will return:
#1
#4
#9
#16
#25

#Another example

def splicer (mystring):
    if len(mystring)%2 == 0:
        return 'EVEN'
    else:
        return mystring[0]
names = ['Andy', 'Eve', 'Sally']
list(map(splicer,names))
#This will return
# ['EVEN', 'E', 'S']

# FILTER FUNCTION

def check_even(num):
    return num%2 == 0

mynums = [1,2,3,4,5,6]
list(filter(check_even,my_nums))

#LAMBDA EXPRESION

list(map(lambda num : num ** 2, mynums))
#it will returns
#[1, 4, 9, 16, 25, 36]

list(filter(lambda num:num%2 == 0,mynums))
#it will returns
#[2, 4, 6]

#Lets says that we want to take the first character of the list

names = ['Andy', 'Eve', 'Sally']
list(map(lambda x:x[0],names))
#this will returns
#['A', 'E', 'S']

####EJERCICIOS

costos = [3_200_000, 7_800_000, 4_950_000, 12_400_000]

def con_iva(costo):
    return costo * 1.19

costos_con_iva = list(map(con_iva, costos))
print(costos_con_iva)

#Lo mismo con lambda

list(map(lambda costo: costo * 1.19, costos))

#ahora aplicar filter
#escribe def es_grande(costo):, que devuelva costo > 5_000_000. 
#Esperado: [7800000, 12400000]. Luego hacer con lambda.

def es_grande(costo):
    return costo > 5000000

grandes = list(filter(es_grande, costos))
print(grandes)