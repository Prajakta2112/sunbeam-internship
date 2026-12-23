numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
def fun1():
    even=lambda e : e%2==0
    even_list=list(filter(even , numbers))
    print(f"even numbers = {even_list}")
fun1()

print("-"*80)

def fun2():
    odd=lambda e : e%2!=0
    odd_list=list(filter(odd , numbers))
    print(f"even numbers = {odd_list}")
fun2()

print("-"*80)

def fun3():
    numbers1=[10 ,20 , 30 , 40 , 50 , 60 , 70 , 80 , 90 ,100]
    grtr=lambda e : e>50
    grtr_list=list(filter(grtr , numbers1))
    print(f"even numbers = {grtr_list}")
fun3()

print("-"*80)

def fun4():
    names = ['satyam' , 'Prajakta' , 'ritesh' , 'arya' , 'riya' , 'sahil']
    l=lambda le : len(le)>4
    length=list(filter(l,names))
    print(f"{length}")
fun4()

print("-"*80)

def fun5():
    numbers1=[10 ,20 , -30 , 40 , -50 , 60 , -70 , 80 , 90 ,100]
    grtr=lambda e : e>0
    grtr_list=list(filter(grtr , numbers1))
    print(f"even numbers = {grtr_list}")
fun5()

print("-"*80)

def fun6():
    names = ['satyam' , 'Prajakta' , 'ritesh' , 'arya' , 'riya' , 'sahil' , "" , '']
    l=lambda le : len(le)>0
    length=list(filter(l,names))
    print(f"{length}")
fun6()

print("-"*80)

def fun7():
    even=lambda e : e%5==0
    even_list=list(filter(even , numbers))
    print(f"even numbers = {even_list}")
fun7()

print("-"*80)

def fun8():
    even=lambda e : e%2==0
    even_list=list(filter(even , numbers))
    sq= lambda s : s ** 2
    sq_list=list(map(sq,even_list))
    print(f"square of even no = {sq_list}")
fun8()

print("-"*80)

def fun9():
    names = ['satyam' , 'Prajakta' , 'ritesh' , 'arya' , 'riya' , 'sahil' , 'nia' , 'kia']
    l=lambda le : len(le)>3
    length=list(filter(l,names))
    up=lambda u : u.upper()
    up_list=list(map(up,length))
    print(f"upper case = {up_list}")
fun9()

print("-"*80)

def fun10():
    numbers1=[10 ,20 , -30 , 40 , -50 , 60 , -70 , 80 , 90 ,100]
    grtr=lambda e : e>10
    grtr_list=list(filter(grtr , numbers1))
    mul=lambda m : m*2
    mul_list=list(map(mul,grtr_list))
    print(f"numtiple of 10 = {mul_list}")
fun10()

print("-"*80)