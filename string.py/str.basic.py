#Srings in arrays
a = "Hello, World!"
print(a[1])
 
 #Looping Through a String
for x in "banana":
  print(x)
  
  #String Length
  print(len(a))
  
  #Check String
txt = "The best things in life are free!"
print("free" in txt)

#Check if NOT
txt = "The best things in life are free!"
print("expensive" not in txt)

#slicing
b = "Hello, World!"
print(b[2:5])

#slicing from the start
print(b[:5])

#slicing to the end
print(b[2:])

#slicing negative indexes
print(b[-5:-2])

#Replace String
print(a.replace("H", "J"))

#Split String
print(a.split(",")) # returns ['Hello', ' World!']

#F-Strings
price = 59
txt = f"The price is {price} dollars"
print(txt)

#A modifier is included by adding a colon : followed by a legal formatting type, like .2f which means fixed point number with 2 decimals:
txt = f"The price is {price:.2f} dollars"
print(txt)

