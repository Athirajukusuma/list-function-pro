#print the maximum number in the list
l=[2,4,10,19,40]
max1=0
for val in l:
    if(max1<val):
        max1=val
print(max1)
#print the minimum number in the list
l=[2,4,10,19,40,6]
min1=l[0]
for i in range(len(l)):
    if (min1>l[i]):
        min1=l[i]
print(min1)
#print the sum of all the numbers in the list
l=[2,4,10,11,40,9,6,13]
sum1=0
for val in l:
    sum1=sum1+val
print(sum1)
#print the count of numbers in the list
l=[2,3,5,10,5,8,11,16,19]
count=0
for val in l:
    count=count+1
print(count)
#print the product of the numbers in the list
l=[2,4,5,6,7,9,10,15,18]
product=1
for val in l:
    product=product*val
print(product)
