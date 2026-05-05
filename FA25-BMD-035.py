# 01: Remove all occurrences of 2
a = [1, 2, 4, 2, 5, 2, 6]
b = []
for i in a:
    if i != 2:
        b.append(i)
print(b)



# 02: Second largest distinct value
nums = [9, 2, 11, 7, 11, 3]
largest = nums[0]
second = nums[0]
for i in nums:
    if i > largest:
        second = largest
        largest = i
    elif i > second and i != largest:
        second = i
print("Second largest distinct value =", second)



# 03: Rotate left by 1
a = [10, 20, 30, 40, 50]
b = a[0]
b = [b]
a = a[1:]
final = a + b
print("Final Answer:", final)



# 04: Insert 99 at index k
a = [1, 2, 3, 4, 5]
k = int(input("Enter index: "))
a = a[:k] + [99] + a[k:]
print("Updated list:", a)



# 05: Delete element at index k
a = [5, 6, 7, 8, 9, 10]
k = int(input("Enter index to delete: "))
a = a[:k] + a[k+1:]
print(a)



# 06: Longest word
text = input("Enter a line of text: ")
words = text.split()
longest = words[0]
for w in words:
    if len(w) > len(longest):
        longest = w
print("Longest word:", longest)
print("Length:", len(longest))



# 07: Join words with separator
text = input("Enter a sentence: ")
words = text.split()
result = words[0]
for w in words[1:]:
    result += " | " + w
print(result)



# 08: Unique elements (preserve order)
a = [3, 3, 2, 3, 1, 2, 4, 4]
unique = []
for x in a:
    if x not in unique:
        unique.append(x)
print(unique)



# 09: Frequency count (no dictionary)
a = [1, 2, 3, 3, 4, 4]
freq = a  # Note: Image shows freq = (a), usually done with a.count()
printed = []
for x in a:
    if x not in printed:
        print(x, "occurs", a.count(x), "times")
        printed.append(x)



# 10: Bubble Sort
a = [8, 3, 5, 2, 9, 1]
n = len(a)
for r in range(n - 1):
    for i in range(n - 1 - r):
        if a[i] > a[i + 1]:
            temp = a[i]
            a[i] = a[i + 1]
            a[i + 1] = temp
print(a)