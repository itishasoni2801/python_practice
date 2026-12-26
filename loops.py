# 07/12/26
# loops

# if a > b:
#    print("hello")
# else:
#    print("how are you")

# two types of loops
# 1. for loop
# 2. while loop

# for loop

# a = range(1,  1001) #iteration vo hota h jis pr loop chalta h jaise ki var

# for var in a: idhr pr sb value var ko milegi loop chalane k liye
#     print(var)


# 20,70
# -20,20
# 80,-51


# for i in  range(20,71,): 
# #by default step  1 hi h tho likhne ki jarooeat nahi h
#     print(i)


# for i in  range(-20,  21):
#     print(i)


# for i in  range(80, -51, -1 ):  #positive direction to negative tho -1 use karenge step pe( , ,this is step)
#     # positive side ja rahe h tho 1 likhenge
#     print(i) #



# print the table of 7

# a =  int(input("tell your number:-"))
# for i in range(a, a*10+1,a):
#     print(i)

# 145
# 1!     4!     5!

#1   +   24   + 120
# 145




# 08/12/26


# n =  int(input("Enter your number :- "))
# for i in range(n):
#     print("Hello world")

# n  = int(input("enter your number:- "))
# for i in range(n):
#     print("hello world")

# n =  int(input("Enter your number :- "))
# for i in range(1, n+1):
#       print(i)


# n =  int(input("Enter your number :- "))
# for i in range(n, 0,-1):
#      print(i)



# # formated string



# n =  int(input("Enter your number :- "))

# for i in range(1, 11):
#     print(f"{n} x {i} = {n*i}")


# a = 0
# a = a + 1
# a = a + 2
# a = a + 3
# a = a + 4
# a = a + 5


# factors ka  sum

# n = int(input("tell your number:-"))# write a question for 10 times
# sum = 0
# for i in range(1, n + 1):
#     sum = sum + i
# print(f"your sum till {n} is {sum}")




# find factorial of n number and print not your number

n = int(input("tell your number:-"))
factorial = 1

for i in range(1, n+1):
    factorial = factorial * i
print(f"your factorial {n} is {factorial}")




# 09/12/26
# print sum of alll odd and even number
# n = int(input("tell your number:- "))
# even_sum = 0
# odd_sum = 0
# for i in range(1, n+1):

#     if i % 2 == 0:
#         even_sum = even_sum +  i
#     else:
#         odd_sum = odd_sum +  i

# print(f"""your even sum is {even_sum} and your odd' sum is {odd_sum}""")
# 


# sum of vo num jo 3 or 5 dono se divide hota h

# n = int(input("tell your number:- "))
# div_by_3 = 0
# div_by_5 = 0

# for i in range(1, n+1):
#     if i % 3 == 0 or i % 5 == 0:
#             print(i)


# jo 5 or 9 se divide hote h

# n = int(input("tell your number"))
# for i in range(1, n+1):
#       if i % 5 == 0  or  i % 9 == 0:
#             print (i)



# print all the factors of a number

# n = int(input("tell your number:- "))
# for i in range(1, n+1):
#     if n % i == 0:
#         print(i)




# # factor = 0 # ye likhne kij jaroorat nahi h kyoki loop hr
#  br chalega or eo nahi hr br calana h result k liye result
#  kuch ek nahi h multiple h isliye


# n = int(input("tell your number:- "))
# count = 0
# for i in range(1, n+1):
#     if n % i == 0:
#         count = count + 1
#         print(i)






# 10/12/26

#que.25 Print the sum of all factors of a number, 50 - 1 + 2 + 5 + 10 + 25 = 
# n = int(input("tell your number:-"))
# sum = 0
# for i in  range(1,n//2+1): 
# # yaha pr time complexity kamkrne k liye floor division use liya h (1, n//2+1)
# # ye formula isliye use krpa rahe h kyoki
#     if n%i == 0:
#         sum = sum + i
# print(sum)




# find perfect number


# n = int(input("tell your number:- ")) 
# sum = 0
# for i in range(1, n//2+1):
#     if n%i == 0:
#         sum = sum + i 
# if sum == n:
#     print("perfect number")
# else:
#     print("not a perfect number")







# # break, continue, else


# for i in range(1, 6):
#     if i == 4:
#         break
#     print("how are you?")

#     print("what is your age")

#     print("what is your name")


# for i in range(1,6):
       
#     print("how are you?")

#     print("what is your age?")
#     if i ==3:
#             continue
#     print("what is your name?")



# for i in range(1,6):
#     print("how are you?")
    
#     print("what is your age?")
#     if i ==3:
#             break
#     print("what is your name?")



# for i in range(1,6):
#       print("how are you?")
#       if  i == 7:
#         print("how are you?")
          
#         print("what is your age?")
              
#         print("what is your name?")
# else:
#     print("break was not encountered")#########################################



# know about it 
#nuralink
# stroke question
# store data in DNA
# robotic olympic
# AGI




# prime number questions


# Approach 1

n = int(input("tell your number:- "))
count = 0
# count krna h tho + 1 krenge + i karenge tho sum hoga
for i in range(1, n+1):
      if n%i == 0:
            count  = count + 1

if count == 2:
      print("prime number")
else:
      print("composite number")   








# 11/12/26


# Apprach: 2
# 
# n = int(input("please tell your number:- "))
# for  i in range(2, n//2+1):# half hi chalega loop
# # floor division k karan
# 1 sb se divide hota h  tho loop 2 se start kiya  
#     if n%i == 0:# ek bhi divide hua tho factor
# #  milgaya or loop break ho gya a ek br hi chlne
# # pe tho vo composite number hoga
#         print("your number is composite:- ") 
#         break
# else:
#     print("your number is prime:- ") 



# n = int(input("tell your number  "))
# for i in range(2,  n//2+1):
#     if  n%i ==   0:
#         print("your number is composite:- ")
#         break
# else:
#     print('your number is prime')

# n = int(input("tell your number"))
# for i in range(2, n//2+1):
#     if n%i == 0:
#         print('your number is composite')
#         break
# else:
#     print('your number is prime')






# HCF of two number


# a = int(input("tell your first number:- "))
# b =  int(input("tell your second number:-"))

# if a > b:
#     for i in range(b,0,-1):
#         if a%i == 0 and  b%i == 0:
#             print(f"HCF is {i}")
#             break
# else:
#     for i in range(a,0,-1):
#             if a%i == 0 and  b%i == 0:
#                 print(f"HCF is {i}")
#                 break




# LCM of 2 numbers


# a = int(input("tell your first number:- "))
# b = int(input("tell your second number:- "))

# for i in range(1, a+1):
#     if a*i % b == 0:
#         print(f"LCM is:- {a*i}")
#         break
# 

# coprime number


# a = int(input("tell your first number:- "))
# b = int(input("tell your second number:- "))

# for i in range(1, a+1):
#     if a*i % b == 0:
#         print(f"LCM is {a*i}")
#         break

# else:
#     for i in range(1, b+1):
#      if b*i % a == 0:
#         print(f"LCM is {b*i}")
#         break



# 14/12/26
# while loops


# infinite loop

# a = 1
# while True:
#     print(a)
# a =  a + 1


# a = 0
# while a>=100:
#     print(a)
# a =  a + 1


# n = 431

# print(n%10)
# n = n // 10
# print(n%10)
# n = n // 10
# print(n%10)
# n = n // 10
# print(n)



# positive ko neg m con krne k liye #n = abs(n)
# n = int(input("tell your number:- "))
# while n > 0:
#     print(n%10)
#     n = n  // 10





# sum of all digits

# n = int(input("tell your number:- "))
# sum = 0
# while n > 0:
#     sum = sum + n%10  #jo baache remainer h uska hi sum m add kr diya
#     n =  n//10
# print(sum)




# reverse of all digit
# n = 629
# n = int(input("tell your number:- "))
# rev = 0
# while n > 0:

#     rev = rev  * 10 + n%10
#     n = n // 10
# print =(rev)




# print the num in reverse order
# n = int(input("tell your number:- "))
# copy = n
# rev = 0
# while n > 0:

#     rev = rev  * 10 + n%10
#     n = n // 10
# print(rev)





# is the digit palindrome or not


# n = int(input("tell your number:- "))
# copy = n
# rev = 0


# while n > 0:
#     rev = rev * 10 + n%10
#     n = n // 10


# if copy  == rev:
#     print("palindrome number")
# else:
#     print("not a palintrome")


# 15/12/26


# strong number
# final no. or original no same ho usko bolte h strong number
# ex- 145

# n = int(input(" tell your number:-   "))
# copy = n
# sum = 0
# while n> 0:
#     z =  n%10
#     fact = 1
#     for i in range(1, z+1):
#         fact = fact *i
#     sum = sum + fact
#     n = n // 10

# if copy == sum:
#     print("your number is strong")
# else:
#     print("not a strong number")



# find all the digits that are prime in a number

# n =  int(input("tell your number :- "))
# while n>0:
#     z =  n%10
#     if z == 3 or z == 2 or z == 5  or z == 7:
#         print(z)
#     n =  n//10




# find  all the prime numbers in arange from 1 - n.

# a = int(input("tell your number:- "))
# for j in range(2,a+1):
#     n = j
#     for i in range(2, n//2+1):
#         if n%i == 0:
#             #print("not a prime number")
#             break
# else:
#     print(n)

# 0(n*2)

# 17/12/24
# homework
# print all the strong number in a range (1 - n)



a = int(input('tell your number:-'))
for j in range(1, a+1):
     n = j
     copy = n
     sum = 0
     while n > 0:
        z = n%10
        fact = 1
        for i in range(1, z+1):
          fact = fact * i
        sum = sum + fact
        n = n//10
     if sum == copy:
      print(copy)
