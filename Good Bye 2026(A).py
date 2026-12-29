t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    count = 0
    for x in a:
        for y in a:
            if x - y in a:    
                count += 1
                break          
    print(count)