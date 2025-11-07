email = input("email: ")
#عبارت @ را بیدا کنید
p = email.find('@')
#قبل و بعد @ را بیدا کنید
username = email[:p]
domaim = email[p+1:]

print(username,domaim)