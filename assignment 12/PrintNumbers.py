def printNumbers(num):
	result = list()
	for i in range (1,num+1):
		result.append(i)
	return result
	
def main():
	no = int(input("Enter a number: "))
	print("The result is: ", printNumbers( no))
	
if __name__ == "__main__":
    main()