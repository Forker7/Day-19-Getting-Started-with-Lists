l = [6,7,8,3,4,5,6,6,7,7,2,3,8,]
sum = 0

for i in l:
    sum += i

avg = sum/len(l)

print("sum = ",sum)
print("Avg =",avg)
print("Smallest numbers =",l[0])
print("Largest number = ",l[-1])