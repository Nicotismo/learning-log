#LEVEL 2 PROBLEMS
#FIND 33:
#Given a list of ints, return True if the array contains a 3 next to a 3 somewhere.

#has_33([1, 3, 3]) → True
#has_33([1, 3, 1, 3]) → False
#has_33([3, 1, 3]) → False

def has_33(nums):
    for i in range(len(nums) - 1):        # i = posición (0, 1, 2...)
        if nums[i] == 3 and nums[i+1] == 3:   # el actual y el siguiente
            return True
    return False                          # alineado con el for

#PAPER DOLL: Given a string, return a string where for every character in the original there are three characters
#paper_doll('Hello') --> 'HHHeeellllllooo'
#paper_doll('Mississippi') --> 'MMMiiissssssiiippppppiii'

def paper_doll(text):
    resultado = ''
    for letra in text:
        resultado = resultado + letra * 3
    return resultado

print(paper_doll('Hello'))         # esperado: HHHeeellllllooo
print(paper_doll('Mississippi'))   # esperado: MMMiiissssssiiippppppiii

#BLACKJACK: Given three integers between 1 and 11, if their sum is less than or equal to 21, return their sum. If their sum exceeds 21 and there's an eleven, reduce the total sum by 10. Finally, if the sum (even after adjustment) exceeds 21, return 'BUST'
#blackjack(5,6,7) --> 18
#blackjack(9,9,9) --> 'BUST'
#blackjack(9,9,11) --> 19

def blackjack(a, b, c):
    suma = a + b + c
    if suma <= 21:
        return suma
    elif 11 in [a, b, c] and suma - 10 <= 21:
        return suma - 10
    else:
        return 'BUST'

print(blackjack(5, 6, 7))    # esperado: 18
print(blackjack(9, 9, 9))    # esperado: BUST
print(blackjack(9, 9, 11))   # esperado: 19

#SUMMER OF '69: Return the sum of the numbers in the array, except ignore sections of numbers starting with a 6 and extending to the next 9 (every 6 will be followed by at least one 9). Return 0 for no numbers.
#summer_69([1, 3, 5]) --> 9
#summer_69([4, 5, 6, 7, 8, 9]) --> 9
#summer_69([2, 1, 6, 9, 11]) --> 14

def summer_69(arr):
    total = 0
    sumar = True
    for num in arr:
        if sumar:
            if num == 6:
                sumar = False
            else:
                total = total + num
        else:
            if num == 9:
                sumar = True
    return total

print(summer_69([1, 3, 5]))            # esperado: 9
print(summer_69([4, 5, 6, 7, 8, 9]))   # esperado: 9
print(summer_69([2, 1, 6, 9, 11]))     # esperado: 14