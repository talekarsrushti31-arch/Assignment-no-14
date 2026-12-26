#lambda function which accepts three numbers and returns largest number

largest=lambda a,b,c:max(a,b,c)

def main():
     No1=int(input("Enter first number: "))
     No2=int(input("Enter second number: "))
     No3=int(input("Enter third number: "))

     print("largest number: ",largest(No1,No2,No3))
    
if __name__=="__main__":
    main()