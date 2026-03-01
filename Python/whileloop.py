#while loop  to calculate sum and average of odd numbers btwn 100 and 0
# sum=0
# avg=0
# count=0
# j=100
# while j>=0:
#     if j%2==1:
#         print(j)
#         sum+=j
#         count+=1
#     j -= 1
# avg=sum/count
# print("Sum=\n",sum)
# print("count=\n",count)
# print("Average=\n",avg)

#even numbers btwn 1 and 100
# x=1
# while x<=100:
#     if x%2==0:
#         print(x)
#     x+=1

#numbers from 0 to 98
# k=0
# while k<99:
#     print(k)
#     k+=1

#calculate sum and average of even numbers btwn 0 and 100
# n=0
# count=0
# sum=0
# while n<101:
#     if n%2==0:
#         print(n)
#         count+=1
#         sum+=n
#     n+=1
# avg=sum/count
# print("count=\t",count)
# print("sum=\t",sum)
# print("avg=\t",avg)

#number and its square
x=0
d=0
while x<=10:
    d=x**2
    print(f"The square of {x} is {d}")
    x+=1

# c=10
# while c<=300:
#     print(c)
#     c+=10

# r=105
# while r>=7:
#     print(r)
#     r-=7

# s=0
# sum=0
# count=0
# while s<101:
#     if s%2==0:
#         print(s)
#         count+=1
#         sum+=s
#     s += 1
# avg=sum/count
# print("count",count)
# print("sum",sum)
# print("average",avg)

# #even numbers but break at 50
# x=1
# while x<100:
#     if x%2==0:
#         print(x)
#     if x==50:
#         break
#     x+=1

h=0
sum=0
avg=0
count=0
while h<101:
    if h%2==0:
        print(h)
        sum+=h
        count+=1
    h+=1
else:
    print(f"The sum is: {sum}")
    print(f"The count is: {count}")
    avg=sum/count
    print(f"The average is: {avg}")
