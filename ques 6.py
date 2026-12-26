#lambda function which accepts one number and returns true if number is odd otherwise false

checkOdd=lambda No:No % 2!= 0

def main():
    No=int(input("enter a number: "))
    print("odd: ",checkOdd(No))

if __name__=="__main__":
    main()