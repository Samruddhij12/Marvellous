def ReversePrint(num):
	result = list()
	for i in range (num,0, -1):
		result.append(i)
	return result
	
def main():
	no = int(input("Enter a number: "))
	print("The result is: ", ReversePrint( no))
	
if __name__ == "__main__":
    main()