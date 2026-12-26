#lambda function which accepts one number and returns cube of that number

cube=lambda A:A**3

def main():
    No=int(input("enter a number"))
    print("Cube of number: ",cube(No))

if __name__=="__main__":
    main()