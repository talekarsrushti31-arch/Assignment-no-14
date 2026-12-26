#lambda function which accepts two numbers and returns multiplication

multiplication=lambda A,B:A*B

def main():
    No1=int(input("enter first number: "))
    No2=int(input("enter second number: "))

    print("multiplication of No1 and No2: ",multiplication(No1,No2))


if __name__=="__main__":
    main()