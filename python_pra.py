# print('hellow ',85,False,end='|')
# print('heyy')

# print('hellow ',85,False)
# print('heyy')
#o/p
"""hellow  85 False|heyy
hellow  85 False
heyy"""
# import decimal


# print('hello'*9) #hellohellohellohellohellohellohellohellohello
# print('hellow'.lower())
# print('hellow'.capitalize())#Hellow
# print('hellow'+'upper')#hellowupper
# print(ord('A'))
# print(ord('q'))
# try:
# 	print(decimal.Decimal(int('0xFF', 0)))
# except Exception as e:
# 	print('decimal conversion failed:', e)


x=[1,2,3,4,5,6,7,8,9]
# print(x*3)
# x.extend(['wtor',True,False])
# print(x)
# x.append(99)
# print(x)
# x.remove(True)
# x.pop()
# x.clear()
# print(x)
# print(x[::-1])
# print((1,2,3,5,6,7,8,9)[::-1])
# s={1,2,3,5,True}
# #print(s[::-1])#'set' object is not subscriptable
# s.add(999)
# s.remove(True)
# print(s)
# s.update([33,4,332]) #set has no indexes  
# print(s)
# s2={1,23,3,2}
# print(s.union(s2))
# common=s.intersection(s2)
# print(common)
# print(s2.difference(s))

# d={'name':'abc','age':25,'city':'hyd'}
# # for i in d.items():
# #     print(i)
    
# # for i in d.keys():
# #     print(i)
    
# # for i in d.values():
# #     print(i)

# for k,v in d.items():
#     print(k,v)

# def fun1(x):
#     def fun2():
#         print(x)
#     return fun2

# print(fun1(10))
# print(fun1(10)())

def func(x,y):
    print(x,y)
  
#     pass
# x=[1,2,4,5,5]
# print(x)
# print(*x)
# for pair in [(1,2),(3,4),(5,6)]:
#     func(*pair)
# #its op 1 2
# # 3 4
# # 5 6

def fun(*args,**kwargs):
    print(args)
    print(kwargs)
    
fun(1,2,3,4,one=0,two=1)