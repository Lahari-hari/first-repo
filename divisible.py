n = 2345678
ecount = 0
ocount = 0
for dig in str(n):    
    num = int(dig)
    if num % 2 == 0:        
        ecount += 1
    else:
        ocount += 1
print("count of even", ecount)
print("count of odd", ocount) 

max = 0
for dig in str(n):    
    num = int(dig)    
    if max <= num:
        max =num
print("large",max)

min = 0 
for dig in str(n):    
    num = int(dig)    
    if min >= num:
        min =num
      
print("small",min)

mul = 1
for dig in str(n):    
    num = int(dig)
    mul = mul * num

print("multiple",mul) 
    

      
    
