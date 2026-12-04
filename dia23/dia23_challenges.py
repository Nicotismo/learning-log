#CHALLENGING PROBLEMS
#SPY GAME: Write a function that takes in a list of integers and returns True if it contains 007 in order
# spy_game([1,2,4,0,0,7,5]) --> True
# spy_game([1,0,2,4,0,5,7]) --> True
# spy_game([1,7,2,0,4,5,0]) --> False

def spy_game(nums):
    codigo = [0, 0, 7, 'x']
    for n in nums:
        if n == codigo[0]:
            codigo.pop(0)
    return len(codigo) == 1

#COUNT PRIMES: Write a function that returns the number of prime numbers that exist up to and including a given number
#count_primes(100) --> 25
#By convention, 0 and 1 are not prime.

def count_primes(num):
    contador = 0
    for x in range(2, num+1):        # todos los números desde 2 hasta num, INCLUIDO
        es_primo = True            # empezamos suponiendo que x es primo
        for y in range(2, x):      # probamos dividir x entre 2, 3, ..., x-1
            if x % y == 0:         # si alguno lo divide exacto...
                es_primo = False     # ...entonces NO es primo
                break              # deja de probar, ya sabemos que no es primo
        if es_primo:               # ojo: va FUERA del for y, DENTRO del for x
            contador += 1         # suma 1 al contador
    return contador