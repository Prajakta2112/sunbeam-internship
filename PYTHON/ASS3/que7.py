year=int(input('enter year : '))
def leap_yr(year):
    if year%100==0:
        if year%400==0:
            print(f"{year} is leap year")
        else:
            print(f"{year} is not leap year")
    else:
        if year%4:
            print(f"{year} is leap year")
        else:
            print(f'{year} is not leap')
leap_yr(year)