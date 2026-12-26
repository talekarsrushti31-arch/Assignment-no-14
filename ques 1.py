#lambda function which accepts one number and returns square of that number

square=lambda A:A*A

def main():
    No=int(input("enter a number"))
    print("square of number: ",square(No))

if __name__=="__main__":
    main()