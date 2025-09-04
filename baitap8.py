# 1.Write a Python function to find the maximum of three numbers.
import string


def so_lon_nhat(a,b,c):
    if a>=b and a>=c:
        return a
    elif b>=a and b>=c:
        return b
    else:
        return c
# 2.Write a Python function to sum all the numbers in a list.
def tong(*args):
    total = 0
    for item in args:
        total+=item
    return total

# 3.Write a Python program to reverse a string.
def reverse_string(a):
    print(a[::-1])
# 4.Write a Python function to calculate the factorial of a number (a non-negative integer).
# The function accepts the number as an argument.
def factoria(n):
    if n<0:
        print("không có giai thừa")
    result=1
    for i in range(1, n+1):
        result *= i
    return result

# 5.Write a Python function that takes a number as a parameter and checks whether the number is
# prime or not.
def prime_or_not(a):
    if a<=1:
        return False
    for i in range(2,int(a**0.5)+1):
        if a%i==0:
            return False
    return True


# 6.Write a Python function to print
# 1.all prime numbers that less than a number (enter prompt keyboard).
def prime_less_than(b):
    prime=[]
    for b in range(2,b):
        if prime_or_not(b):
            prime.append(b)
    return prime


# 2.the first N prime numbers
def first_N_primes(c):
    primes=[]
    num=2
    while len(primes)<c:
        if prime_or_not(num):
            primes.append(num)
        num +=1
    return primes


# 7.Write a Python function to check whether a number is "Perfect" or not.
# Then print all perfect number that less than 1000.
def is_perfect(d):
    tong=0
    for i in range(1,d):
        if d%i==0:
            tong = tong+i
    if tong==d:
        return True
    else:
        return False



# 8.Write a Python function to check whether a string is a pangram or not.
# def is_pangram(k):
#     alphabet=set(string.ascii_lowercase)
#     return alphabet <= set(k.lower())



if __name__ == '__main__':
    print(so_lon_nhat(12,23,45))
    print(tong(1,2,3,4,5))
    reverse_string("dieu")
    print(factoria(9))
    print(prime_or_not(3))
    print(prime_less_than(10))
    print(first_N_primes(10))
    for i in range(1, 1000):
        if is_perfect(i):
            print("các số hoàn hảo nhỏ hơn 1000 là:",i)

