def factors(num):
	result = list()
	for i in range(1,num+1):
		if (num%i == 0):
			result.append(i)	
	return result
	
	
def main():
	print("Factors of numbers")
	no = int(input("Enter a number: "))
	ans = factors(no)
	print("Result is: ", ans)
	
if __name__ == "__main__":
    main()