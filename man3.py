# import time
# from itertools import cycle
# lights = [
#     ('Green',3),
#     ('Yellow',0.6),
#     ('Red',3)
#     # ('abhi',2),
#     # ('lalaaaaa',0.5)

# ]
# colour = cycle(lights)
# while True:
#     c,s = next(colour)
#     print(c)3

#     time.sleep(s)

# n = 5 
# for i in range(1,n+1):
#     print(" " * (n-i)+"*"*(2*i-1))



n = int(input('enter no. of row :'))
for i in range(1,n+1):
    print( " " *( n-1)+" * " * (2*i-1))