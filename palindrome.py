# palindrome.py

def is_palindrome(s):
    s = s.replace(" ", "").lower()
    return s == s[::-1]

if __name__ == "__main__":
    user_input = input("Enter a string: ")
    if is_palindrome(user_input):
        print("It is a palindrome.")
    else:
        print("It is not a palindrome.")
