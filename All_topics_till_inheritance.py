'''STRING (5 Questions)
1.String reverse karo without using slicing
2.Check karo string palindrome hai ya nahi
3.Count vowels in a string
4.Find largest word in a sentence
5.Remove duplicate characters from string'''


# 1
s = 'hello'
rev = ''
for ch in s:
    rev = ch + rev
print(rev)

# 2
s = "madam"
rev = ''
for ch in s:
    rev = ch+rev

if s == rev:
    print("palindrome")
else:
    print("Not palindrome")


# 3 
s = "somya"
vowels = 0
for ch in s:
    if ch in 'AEIOUaieou':
        vowels+=1
print("Total Vowels:",vowels)

# 4
sentence = "my name is somya"

words = sentence.split()
largestword = words[0]
            
for w in words:
    if len(w) > len(words):
        largestword = w

print("Largest word in the sentence:",largestword)

# 5
s = "hello"
rd = ''
for ch in s:
    if ch not in rd:
        rd += ch

print("remove duplicates:",rd)

'''LIST (5 Questions)
1.Find largest and smallest element in list
2.Remove duplicates from list
3.Sort list without using sort()
4.Find second largest element
5.Merge two lists without using +'''

lst = [1,2,3,5,3,7]
largest = lst[0]
smallest = lst[0]
for num in lst:
    if num > largest:
        largest = num
    if num < smallest :
        smallest = num

print("largest:",largest)
print("smallest:",smallest)


lst = [1,2,3,4,4,5,5,6]
rd = []
for num in lst:
    if num not in rd:
        rd.append(num)

print("remove duplicates",rd)

lst = [1,2,5,4,3]
sort = []
for num in lst:
    if num in lst:
        