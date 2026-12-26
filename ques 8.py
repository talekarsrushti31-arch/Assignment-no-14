#lambda function which accepts two number and returns addition

Add=lambda A,B:A+B

def main():
    No1= int(input("Enter first number: ")) 
    No2= int(input("Enter second number: "))

    print("Addition: ",Add(No1,No2))


if __name__=="__main__":
    main()

