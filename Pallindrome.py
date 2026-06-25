def palindrome(n, rev=0):
    if n == 0:
        return rev
    return palindrome(n // 10, rev * 10 + n % 10)
num = int(input("Enter a number: "))
if num == palindrome(num):
    print("Palindrome")
else:
    print("Not Palindrome")