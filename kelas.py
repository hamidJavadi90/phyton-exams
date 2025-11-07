#دریافت ۳ عدد از کاربر

a = int(input("a: "))
b = int(input("b: "))
c = int(input("c: "))

#بیدا کردن بزرگترین عدد
if a >= b and a >= c:
    print("the biggest",a)
elif b >= a and b >= c:
    print("the biggest",b)
else:
    print("the biggest",c)