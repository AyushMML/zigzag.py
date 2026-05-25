a  =  int(input ("Enter a number: "))

while  a!= 1:
    
    print(f"{a} ", end="")
    if a%2 == 0:
        a = a//2
    else:
        a = 3*a + 1
        
print(a)



