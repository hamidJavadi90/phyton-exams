s = 0
n = 0
#یک برنامه از کاربر بگیر و تا وقتی صفر ننوشتم تابینهایت عدد از کاربر بخواهد
while True:
    i = int(input('number: '))
    if i == 0:
     break
    
    s += i
    n += 1
    

print("avg: ",s/n)