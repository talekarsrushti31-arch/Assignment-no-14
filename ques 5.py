#lambda func which accepts one num and returns true if num is even otherwise false

checkEven=lambda No:No % 2== 0

def main():
    No=int(input("enter a number: "))
    print("even: ",checkEven(No))

if __name__=="__main__":
    main()