n, m = map(int, input().split())
tasks = list(map(int, input().split()))

current = 1        
total = 0          

for house in tasks:
    if house >= current:
        total += house - current       
    else:
        total += n - current + house   
    current = house                     

print(total)