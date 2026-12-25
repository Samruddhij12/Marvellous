def binaryEquv(num):
	print(bin(num)[2:])
	
def main():
	no = int(input("Enter a number: "))
	print("The binary Equivalent is: ", binaryEquv(no))
	
if __name__ == "__main__":
	main()