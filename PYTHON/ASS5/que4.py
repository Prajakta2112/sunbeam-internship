monday={'a' , 'b' , 'c'}
tuesday={'c' , 'a' , 'd'}

print(f"Students attended both the days = {monday.intersection(tuesday)}")
print(f"Students attended only on monday = {monday.difference(tuesday)}")
print(f"Students attended only on tuesday = {tuesday.difference(monday)}")