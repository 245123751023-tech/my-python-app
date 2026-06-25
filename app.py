def checkPrime(n):
    for i in range(2,n):
        if n%i==0:
            return True
    return False

print("digit-5 is prime?->",checkPrime(5))
