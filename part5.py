#1️Lists 🔥
#Strings
#Dictionary & Set

numbers = [10, 20, 30, 40]
names = ["Ram", "Shyam", "Devashish"]

data = [10, "Python", 3.5, True]

#indexing
nums = [10, 20, 30, 40]

print(nums[0])   # 10
print(nums[2])   # 30
print(nums[-1])  # 40 (last element)

#modify elements
nums = [10, 20, 30]
nums[1] = 50
print(nums)

#list length
nums = [1, 2, 3, 4]
print(len(nums))

#add elements to list 
#append
nums = [1, 2]
nums.append(3)
print(nums)

#insert 
nums = [1, 3]
nums.insert(1, 2)
print(nums)

#remove
nums = [1, 2, 3]
nums.remove(2)
print(nums)

#pop
nums = [1, 2, 3]
nums.pop()
print(nums)

#loop through list 
nums = [10, 20, 30]

for i in nums:
    print(i)
 
 #checked element
nums = [1, 2, 3]

if 2 in nums:
    print("Found")

#list slcing 
nums = [10, 20, 30, 40, 50]

print(nums[1:4])   # [20, 30, 40]
print(nums[:3])    # [10, 20, 30]
print(nums[2:])    # [30, 40, 50]

#imp list fucntions 
nums = [5, 2, 8, 1]

nums.sort()
print(nums)

nums.reverse()
print(nums)

print(max(nums))
print(min(nums))
print(sum(nums))

#p1 program of list 
nums = [10, 20, 30]
total = 0

for i in nums:
    total += i

print(total)

#program 2 find max
nums = [5, 10, 2, 8]

maxi = nums[0]
for i in nums:
    if i > maxi:
        maxi = i

print(maxi)

#prog3:count even numbers
nums = [1, 2, 3, 4, 6]
count = 0

for i in nums:
    if i % 2 == 0:
        count += 1

print(count)


#strings
name = "Python"
city = 'Pune'

#string indexing 
text = "Python"

print(text[0])   # P
print(text[3])   # h
print(text[-1])  # n

#string slicing
text = "Python"

print(text[0:4])  # Pyth
print(text[2:])   # thon
print(text[:3])   # Pyt

#sting length
text = "Python"
print(len(text))

# immuatable astat 

#loop through string 
text = "Code"

for ch in text:
    print(ch)

#imp str func
text = "hello world"

print(text.upper())
print(text.lower())
print(text.capitalize())
print(text.title())

#check  methods 
print(text.startswith("hello"))
print(text.endswith("world"))
print(text.isalpha())
print(text.isdigit())

#splot join 
text = "Python is easy"

words = text.split()
print(words)

result = "-".join(words)
print(result)

#replace and find 
text = "I like Python"

print(text.replace("Python", "Java"))
print(text.find("like"))

#string concat
a = "Hello"
b = "World"

print(a + " " + b)

#p1: program counters
text = input("Enter string: ")
count = 0

for ch in text:
    count += 1

print("Length:", count)

#p2 :reverse string
text = input("Enter string: ")
rev = ""

for ch in text:
    rev = ch + rev

print(rev)

#p3 Palindrome check 
text = input("Enter string: ")

if text == text[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")

