def list_tup(nums:list[int])->tuple[int,int,float]:
    
    t = tuple(b)
    for x in t:
        print(x)
    avg = sum(t)/len(t)
    return min(t),max(t),avg
b=list(map(int,input("enter the number you want").split()))
print(list_tup(b))