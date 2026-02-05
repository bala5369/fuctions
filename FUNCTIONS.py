#fuctions
'''a=10
b=20
print("the sum is",a+b)
print("the diff is",a-b)
print("the product is",a*b)'''

'''a=100
b=200
print("the sum is",a+b)
print("the diff is",a-b)
print("the product is",a*b)'''

'''a=1000
b=2000
print("the sum is",a+b)
print("the diff is",a-b)
print("the product is",a*b)'''


'''def calculate(a,b):
    print("the sum is",a+b)
    print("the diff is",a-b)
    print("the product is",a*b)

calculate(10,20)
calculate(100,200)
calculate(1000,2000)'''


'''def calculate(a,b):
    print("the sum is",a+b)
    print("the diff is",a-b)
    print("the product is",a*b)
    print("the mod is",a%b)
    print("the pow is",a**b)
    print("the int div:",a//b)
calculate(10,20)
calculate(4,5)
calculate(2,3)'''



'''def add(a,b):
    c=a+b
    print(c)
add(6,7)'''


'''while True:
    def add():
        a=int(input("a value "))
        b=int(input("b value "))
        print(a+b)
    add()'''


#recursive function

'''def add():
    a=int(input("a value "))
    b=int(input("b value "))
    print(a+b)
    add()
add()'''


'''def fullname():
    fname=input("first name")
    lname=input("last name")
    print((fname+" "+lname).title())
fullname()'''


'''def cal(a,b):
    print(a*b)
cal(4,3)'''


'''def cal(a,b):
    return a*b
print(cal(4,5))'''

#print v/s return
'''def cal(a,b):
    c=a+b
    d=a-b
    e=a*b
    print(c)
    print(d)
    print(e)
cal(5,3)'''



'''def cal(a,b):
    c=a+b
    d=a-b
    e=a*b
    return c
    return d
    return e
print(cal(5,3))'''



'''def cal(a,b):
    c=a+b
    d=a-b
    e=a*b
    return (c,d,e)
print(cal(5,3))'''



#keyword and positional arguments
'''def details(id,name,mailid):
    id=10
    name="pooja"
    mailid="pooja@codegnan.com"
    print(id,name,mailid)
details(id="id",name="name",mailid="mailid")'''
        


'''def details(id,name,mailid):
    print(id,name,mailid)
details(id="id",name="name",mailid="mailid")
details(id=20,name="dinesh",mailid="d@gmail.com")
details(id=30,name="daniel",mailid="d@gmail.com")
details(40,"hrudayram","h@gmail.com")
details("asad","a@gmail.com",50)
details(mailid="v@gmail.com",id=60,name="vardhan")'''


#default arguments

'''def grocery(item,price):
    print("item is %s" %item)
    print("price is %.2f" %price)
grocery("sugar",100)'''


'''def grocery(item="rice",price=1500):
    print("item is %s" %item)
    print("price is %.2f" %price)
grocery()'''


'''def grocery(item,price=200):
    print("item is %s" %item)
    print("price is %.2f" %price)
grocery("dhal")'''


'''def grocery(item="ghee",price):
    #non-def folloows def arg
    print("item is %s" %item)
    print("price is %.2f" %price)
grocery(500)'''


#task
'''def grocery(item,price,quant):
    print("item is %s" %item)
    print("price is %.2f" %price)
    print("qty is %d" %quant)
grocery("cake",500,300)'''



'''def grocery(item="cake",price=3000,quant=300):
    print("item is %s" %item)
    print("price is %.2f" %price)
    print("qty is %d" %quant)
grocery()'''


#*arguments->* is used to unpack the elements

'''a=[2,3,4,5,6]
print(a)
print(*a)'''

'''a=(5,6,7,8,9)
print(a)
print(*a)'''


'''b={3,4,5,6,7}
print(b)
print(*b)'''


'''c={"year":2026,"month":2}
print(c)
print(*c)'''

'''a,b,c=2,3,4,5,6,7,8,9,10 
print(a)
print(b)
print(c)'''# error

'''a,b,c=2,3,4
print(a)
print(b)
print(c)'''

'''*a,b,c=2,3,4,5,6,7,8,9,10
print(*a)
print(b)
print(c)'''

   
'''a,*b,c=2,3,4,5,6,7,8,9,10
print(a)
print(*b)
print(c)'''

'''a="codegnan"
print(a)
print(b)
print(c)'''#error


'''a,b,c="cod"
print(a)
print(b)
print(c)'''































