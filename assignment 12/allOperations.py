def addition(num1, num2):return num1+num2 

def substraction(num1, num2):return num1-num2

def multi(num1, num2):return num1*num2

def division(num1, num2):return num1/num2

def main():
	print("All Operations")
	no1 = int(input("Enter first num: "))
	no2 = int(input("Enter second num: "))
	print("Addition is: ", addition(no1,no2))
	print("Substraction is: ", substraction(no1,no2))
	print("Multiplication is: ", multi(no1,no2))
	print("Division is: ", division(no1,no2))
	
if __name__ == "__main__":
    main()