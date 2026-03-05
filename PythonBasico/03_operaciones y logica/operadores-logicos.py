x = 5
y = 3
z = 5

print(x == y) #False 
print(x != y) #True 
print(x > y) #True
print(x < y) #False
print(x >= y) #True
print(x > z) #False
print(x >= z) #True
print(x <= z) #True

#Operadores lógicos
print("*** Operadores lógicos ***")

#       True    False 
print(x > y and y > z ) #False 

#       True   #False
print(x > y or y > z) #True

v = True
f = False
print(not(v)) 
print(not(f)) 
