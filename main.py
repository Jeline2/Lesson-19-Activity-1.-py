def fun1(n):
        return n*(n+1)/2
print(fun1(4))
#For function 1 Algorithm goes like this (4*5)/2=1
def fun2(n):
    sum=0
    for i in range(1,n+1):
        sum+=i
#For function 1 Algorithm goes like this 1+2+3+4=4
def fun3(n):
     sum=0
     for i in range(1,n+1):
        for j in range(i,i+1):
             sum+=1
        return sum
#For function 1 Algorithm goes like this 1+(1+1)+(1+1+1)+(1+1+1+1)=10
