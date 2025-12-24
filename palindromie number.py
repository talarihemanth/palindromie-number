def name(n):
    out=0
    
    a=n
    while n>0:
            rem=n%10
            out=out*10+rem
            n=n//10
    if a==out:
       return("palindromie number  ")
    else:
       return("not a palindromie number")
n=int(input("enter any number :"))
print (name(n))

    


