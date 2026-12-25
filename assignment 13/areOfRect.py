def areaOfRect(l, b):
	return l*b
	
def main():
	length = int(input("Enter lenght: "))
	breath = int(input("Enter breath: "))
	print("Area of Rectangle: ", areaOfRect(length,breath))
	
if __name__ == "__main__":
    main()