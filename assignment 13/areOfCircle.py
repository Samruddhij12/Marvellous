def areaOfCircle(r):
	return 3.14*r*r
	
def main():
	r = int(input("Enter radius: "))
	print("Area of Circle: ", areaOfCircle(r))
	
if __name__ == "__main__":
    main()