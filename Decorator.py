# def outer_fun(num):
#     print("outer started",num)
#     def inner_fun():
#         print("hey inner function",num)
#         print("calling num",num().upper())
#     return inner_fun

# def test():
#     return "my name is somya"


# a=outer_fun(test)
# print("returned from functions",a)
# a()

# a=outer_fun(15)
# print("returned from functions",a)
# a()



# def outer_fun(num): #num=> test

#     def inner_fun():
#         print("inner function")
#         y = num()  # num => test
#         y=y.upper()
#         return y 
    
#     return inner_fun
 
# # outer_fun
# def test():
#     return "name somya"
# print(test())

# test=outer_fun(test) #test => inner
# print(test())



'''SELF TRY'''
def decor(addition):
    def innerfunc():
        result=addition()  #existing Functionality
        #add new functionality here
        num3 = int(input("Enter num3:"))
        result = result+num3
        return result
    return innerfunc

@decor
def addition():
    num1=int(input("Enter num1:"))
    num2=int(input("Enter num2:"))
    result = num1+num2
    return result

#addition=decor(addition)  #iski jgh def addition fun k upr ap @decor ese likh skte h 
print("Addition is:",addition())



