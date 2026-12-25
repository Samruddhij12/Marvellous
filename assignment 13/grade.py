def grade(num):
	if num >= 75:
		return "Distinction"
	elif num >= 60:
		return "First Class"
	elif num >= 50:
		return "Second Class"
	elif num < 50:
		return "Fail"
		
def main():
	g = int(input("Enter Total score: "))
	print("Your Grade is: ", grade(g))
	
if __name__ == "__main__":
    main()