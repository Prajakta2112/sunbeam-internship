age=int(input("Enter age"))
def voting(age):
    if age>18:
        print('eligible for voting')
    else:
        print('not elegible')
voting(age)