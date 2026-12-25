def ChkVowel(s):
    vowel = ['a','e','i','o','u']
    if s in vowel:
        return True
    else:
        return False

def main():
    print("Check Vowel or Consonants")
    b = input('Enter a value: ')
    ans = ChkVowel(b) 
    if ans == True:
        print("It is an vowel")
    else:
        print("It is a consonant")

if __name__ == "__main__":
    main()