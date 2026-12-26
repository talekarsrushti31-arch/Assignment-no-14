#lambda function which accepts one number and returns true if divisible by 5

divisible=lambda A:A%5==0

def main():
    No=int(input("enter the number: "))
    print("divisible by 5: ",divisible(No))

if __name__=="__main__":
    main()