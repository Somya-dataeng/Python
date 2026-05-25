# s = 'isha'
# count = 0
# dict = {}
# for i in range(0,len(s)):
#     dict[i]='i',str(count)
#     count+=1
#     print(i,dict)





# data = 'somya'
# occur = {}
# for i in range(0,len(data)):
#     curr = data[i]
#     if curr in 'AIEOUaieou':
#         if curr not in occur:
#             occur[curr]=1
#         else:
#             occur[curr]=occur[curr]+1
# print(occur)

# prices =[2,3,5,7,8,9,15,18]
# dict={}
# target = 12
# for i in range(0,len(prices)):
#     dict[prices[i]] = i
# print(dict)
# for ind in range(0,len(prices)):
#     x = prices[ind]
#     y = target - x
#     if y in dict:
#         print("index=",ind, x , y)

# s = 'anagram'
# t = 'nagaram'
# dict1={}
# dict2={}
# c=0
# for i in range(0,len(s)):
#     dict1[s[i]]=1
    
# print(dict1)
# for j in range(0,len(t)):
#     c = t[i]
#     if c not in dict2:
#         dict2[c]=1
#     else:
#         dict2[c]=dict2[c]+1
# print(dict2)



# numbers = {10:"X" ,9: "IX", 5:"V", 4: "IV" , 1:"I"}
# input_num = 29
# prev = 0
# roman_symb = ''
# for num in numbers:
#     while(input_num >= num):                                   
#         print(num,input_num)
#         if(input_num >= num): #checking which number to subtract
#             input_num = input_num-num #update 10-11 = 1
#             print("After subtract:=>",input_num,numbers[num])
#             roman_symb += numbers[num] #adding symbol to string
#             print("Symbol:=>",roman_symb)

