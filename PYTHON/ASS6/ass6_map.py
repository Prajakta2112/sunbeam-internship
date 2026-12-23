numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
def fun1():
    square = lambda sq : sq**2
    sq1=list(map(square,numbers))
    print(f"square 0f numbers in the list = {sq1}")
fun1()

print("-"*80)

def fun2():
    str1=lambda s : str(s)
    string=list(map(str1,numbers))
    print(f"string of numbers in the list = {string}")
fun2()

print("-"*80)

def fun3():
    mul=lambda m : m*10
    multi=list(map(mul,numbers))
    print(f"multiplying by 10 numbers in the list = {multi}")
fun3()

print("-"*80)

def fun4():
    far=lambda C: (C * 9/5) + 32
    temp=list(map(far,numbers))
    print(f"temp in farhnite = {temp}")
fun4()

print("-"*80)

def fun5():
    names = ['satyam' , 'Prajakta' , 'ritesh' , 'arya' , 'riya' , 'sahil']
    l=lambda le : len(le)
    length=list(map(l,names))
    print(f"{length}")
fun5()

print("-"*80)

def fun6():
    numbers1=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    sum=lambda n1 ,n2 : n1+n2
    addition=list(map(sum , numbers ,numbers1))
    print(f"{addition}")
fun6()

print("-"*80)

def fun7():
    names = ['satyam' , 'Prajakta' , 'ritesh' , 'arya' , 'riya' , 'sahil']
    up=lambda u : u.upper()
    up_list=list(map(up,names))
    print(f"{up_list}")
fun7()

print("-"*80)

def fun8():
    add=lambda m : m+5
    add_list=list(map(add,numbers))
    print(f"adding 5 in list of numbers  = {add_list}")
fun8()

print("-"*80)

def fun9():
    cube=lambda c : c**3
    cube_list=list(map(cube,numbers))
    print(f"Cube of elements in list = {cube_list}")
fun9()

print("-"*80)

def fun10():
    prices = [1000 , 50000 , 7890 , 5400]
    discount = lambda d : d - (d*0.1)
    discount_list=list(map(discount,prices))
    print(f"Discounted value = {discount_list}")
fun10()

print("-"*80)

