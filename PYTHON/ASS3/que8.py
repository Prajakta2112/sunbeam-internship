sub1=int(input('enter marks : '))
sub2=int(input('enter marks : '))
sub3=int(input('enter marks : '))

avg=(sub1+sub2+sub3)/3

def stu_grd(avg):
    if avg>=90:
        return 'A'   
    elif avg>80 and avg<89:
        return 'B'  
    elif avg>70 and avg<79:
        return 'c'  
    elif avg>60 and avg<69:
        return 'D'  
    else:
       return 'F'  
res=stu_grd(avg)
print(f"Grade = {res}")