'''a=[[1,2],[3,4]]
b=[[5,6],[7,8]]
c=[]
for i in range(2):
    row=[]
    for j in range(2):
        row.append(a[i][j]+b[i][j])
    c.append(row)
print(c)'''







'''marks=[[75,80],[82,90],[91,88]]
for i in marks:
    for j in i:
        print(j,end="  ")
    print()
print(marks)
print(marks[0])
print(marks[1][1])'''
          


numbers=[25,30,45,20,10]
even_numbers=[]
for num in numbers:
  if num % 2 == 0:
    even_numbers.append(num)
total=sum(numbers)
average=total/len(numbers)
print("sum=", total)
print("Average=",average)
print("even_numbers=", even_numbers)








