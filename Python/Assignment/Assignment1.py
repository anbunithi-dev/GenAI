### Find Vowels count in the given input

l1 = ["learning", "working", "sleeping"]

def findVowelsCount(string):
    vowelsCount = 0
    for ch in string:
        c = ch.lower()
        if c == 'a' or c == 'e' or c == 'i' or c == 'o' or c == 'u':
            vowelsCount += 1

    print(f"Vowels count of '{string}' is {vowelsCount}")

for word in l1:
    findVowelsCount(word)

str = input("Enter the string to find the Vowels Count : ")
findVowelsCount(str)


### Find largest number in the given list

n1 = [23, 5, 87, 12, 45,100,-20]
large = n1[0]
for n in n1:
   if n>large:
       large=n

print(f"Largest number in the given list {n1} is : {large}")


### Find Smallest number in the given list

n1 = [23, 5, 87, 12, 45,100,-20]
small = n1[0]
for n in n1:
   if n<small:
       small=n
print(f"Smallest number in the given list {n1} is : {small}")

