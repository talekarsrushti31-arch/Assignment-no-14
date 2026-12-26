#lambda function which accepts two numbers and return minimum number

minimum=lambda a,b:a if a<b else b

def main():
    no1=int(input("enter first number: "))
    no2=int(input("enter second number: "))

    print("minimum: ",minimum(no1,no2))

if __name__=="__main__":
    main()