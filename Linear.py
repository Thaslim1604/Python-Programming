list = []
n = int(input("Enter the number of elements: "))
for i in range(n):
    num = int(input("Enter a element:"))
    list.append(num)

target = int(input("Enter the target number: "))

for i in range(n):
    if list[i] == target:
        print("Element found at index",i)
        break
else:
        print("Element not found")


    