try:
    age=int(input("enter your age"))
    if (age<18):
        raise ValueError
    else:
        print("the age is vallid")
except ValueError :
    print("the age is not vallid")       