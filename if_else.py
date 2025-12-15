device_status="active"
temp =  int(input("enter temperature")) 

if device_status=="active":
    if temp>30:
        print(f"temperature is {temp}")
    else:
        print("device is active and temperature is low")
else:
    print("device is not active")   

a =10
print(type(a))

# conditional op 
b = 20 if a>10 else 30
print(b)

n = 42
f = 3.14
s = "Hello, World!"
li = [1, 2, 3]
d = {'key': 'value'}
bool = True

print(type(n))   
print(type(f)) 
print(type(s))   
print(type(li))     
print(type(d))     
print(type(bool))