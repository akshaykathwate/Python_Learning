# for token in "python":
#     print(token)

# for token in [1,2,3,4,5]:
#     print(token)

# for token in (1,2,3,4,5):
#     print(token)

# for token in range(1,11):
#     print(token)

arr =  ["apple","banana","cherry"]

for name in arr:    
    print(name) 

for i in range(1,11):
    print(i)

# Enumerate
for index , name in enumerate(arr, start=1):
    print(index,name)


# Zip
names = ["Hitesh", "Meera", "Sam", "Ali"]
bills = [50, 70, 100, 55]
for name, amount in zip(names, bills):
print(f"{name} paid {amount} rupees")