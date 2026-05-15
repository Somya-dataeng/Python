# Q1 Sum of list elements 
# Hint: Use a loop to add each number in the list.

# lst=[1,2,3,4,5]    #case 1
# lst=[10,20,30]       #case 2
# total = 0
# for ind in range(0,len(lst)):
#     total += lst[ind]
# print(total)

#Q2 Find the largest element in a list 
# Hint: Keep track of the largest value seen so far using a variable.

# # lst =[3,7,2,9,1]
# lst=[100,50,75]
# largest = lst[0]
# for ind in range(1,len(lst)):
#     if lst[ind] > largest:
#         largest = lst[ind]
# print(largest)

# Q3 Count even numbers in a list 
# Hint: Use a condition inside the loop to check if a number is divisible by 2.

# lst = [1,2,3,4,5,6]
# # lst = [7,11,13]  
# count = 0
# for ind in range(0,len(lst)):
#     if lst[ind]%2==0:
#         count+=1
# print(count)

# Q4 Reverse a list using a loop 
# Hint: Iterate from the last index to the first and build a new list.
'''1st method using new list'''
# lst = [1,2,3,4]
# rev_lst=[]
# for ind in range(len(lst)-1,-1,-1):
#     rev_lst.append(lst[ind])
# print(rev_lst)


'''2nd method using 2 pointer'''
# lst = [1,2,3,4]
# left = 0
# right = len(lst)-1
# for ind in range(1,len(lst)):
#     if left < right:
#        lst[left],lst[right]=lst[right],lst[left]
#        left+=1
#        right-=1
# print(lst)

# Q5 Find the second largest element 
# Hint: Track the two largest values while iterating.

# lst = [3,7,2,9,5]
# largest = 0
# seclargest = largest
# for num in lst:
#     if num > largest:
#         seclargest= largest
#         largest = num
#     elif num > seclargest and num != largest:
#         seclargest = num
# print("second largest:",seclargest)


# Q6 Remove duplicates from a list
# (preserve order)
# Hint: Only add an element if it has not appeared before.

# # lst = [1,2,3,1,4]
# lst = [5,5,5]
# i = len(lst)-1
# while i >= 0:
#     if lst[i] in lst[0:i]:
#         lst.pop(i)
#     i-=1
# print(lst)


# Find all elements greater than the
# average
# Hint: First compute the average, then filter elements in a second loop.

# lst=[5,5,5]
# lst =  [1, 2 , 3, 4, 10]
# new_list=[]
# sum = 0
# average = 0
# for ind in range(0,len(lst)):
#     sum+=lst[ind]
#     average = sum / len(lst)
# print("avg=",average)
# for num in lst:
#     if num >average:
#         new_list.append(num)
# print(new_list)


# Q8 Rotate a list to the left by k positions
# Hint: Slice the list at position k and rearrange the parts.
# lst=[10,20,30]
# k=1

# lst = [1,2,3,4,5]
# k=2
# lst= lst[k:] + lst[:k]
# print(lst)

# Q9 Find the longest consecutive sequence in a list
# Hint: Sort the list first, then track the current and best streak lengths.
# lst = [5,6,1,2,3,4]
# lst = [1,2,3,10,11,12,13]
# lst.sort()
# print(lst)
# length = 1
# curr = 1
# for i in range(1,len(lst)):
#     if lst[i] == lst[i-1]+1:
#         curr+=1
#     else:
#         curr = 1
#     if curr > length :
#         length = curr
# print(length)

# Q10 Group consecutive duplicates into sublists
# Hint: Compare each element to the previous one to decide if a new group starts.
# lst = [1,1,2,3,3,3,4]
# result = []
# curr= [lst[0]] 
# for i in range(1,len(lst)):
#     if curr[-1] == lst[i]:
#         curr.append(lst[i])
#     else:
#         result.append(curr)
#         curr = [lst[i]]
# result.append(curr)
# print(result)


#Q11 Flatten a 2D list into a 1D list Easy Intermediate
# Hint: Use nested loops: outer for rows, inner for each element.
# lst = [[1,2],[3,4],[5,6]]
# result = []
# for row in range(0,len(lst)):
#     for ele in lst[row]:
#         result.append(ele)
# print(result)

# Q12 Find the frequency of each element
# Hint: Count occurrences of each unique element using a nested loop.
# lst = [1,2,2,3,3,3]

# visited = []

# for i in range(len(lst)):
#     if lst[i] in visited:
#        continue

#     count = 0
#     for j in range(len(lst)):
#         if lst[i] == lst[j]:
#             count += 1

#     print(lst[i], count)
#     visited.append(lst[i])


# Q13 Merge two sorted lists into one sorted list
# Hint: Use two index pointers and compare elements one at a time.

# lst1 = [1,3,5]
# lst2 = [2,4,6]
# res = []
# i = 0
# j = 0
# while i < len(lst1) and j < len(lst2):
#     if lst1[i] < lst2[j]:
#         res.append(lst1[i])
#         i+=1
#     else:
#         res.append(lst2[j])
#         j+=1
# res.extend(lst1[i:])
# res.extend(lst2[j:])
# print(res)

# Q14 Check if a list is a palindrome 
# Hint: Compare the list with its reverse using a loop or slicing.

lst = [1,2,3,2,1]
i = 0
j = len(lst) - 1
while i < j:
    if lst[i] != lst[j]:
        print("not palindrome")
        break
    i+=1
    j-=1
else:
    print("palindrome")


# Q15 Find all pairs that sum to a target value
# Hint: Use nested loops to check every pair of elements.
lst = [1,2,3,4,5]
target = 5
res=[]
for i in range(0,len(lst)):
    for j in range(i+1,len(lst)):
        if lst[i] + lst[j] == target:
            res.append((lst[i],lst[j]))
print(res)
