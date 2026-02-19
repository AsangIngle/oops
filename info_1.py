def xor_sum(n,k,arr):
    empty=[]
    num=0
    sum=0
    while num!=n:
        
        for i in arr:
            sum+=(num^i)
        empty.append(sum)
        sum=0
        num+=1
    print(max(empty))
    return max(empty)

xor_sum(n=3,k=7,arr=[1,6,7])
        
        
    
    