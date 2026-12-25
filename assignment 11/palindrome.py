def palindrome(num):
    if num == num[::-1]:
        return True
    else:
        return False

def main():
    print("Check Palindrome")
    no = input("Enter the Number: ")
    ans = palindrome(no)
    if ans == True:
        print("The number is a Palindrome")
    else:
        print("The number is not a Palindrome")

if __name__ == "__main__":
    main()