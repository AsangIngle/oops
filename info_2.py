def maximize_after_removal(num, digit):
    l=[]
    for i in range(len(num)):
        if num[i]==str(digit):
            val=num[:i]+num[i+1:]
            l.append(val)
            
            
    print(max(l))
    return max(l)

maximize_after_removal('1231',1)