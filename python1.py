decimals = ["1.25", "ABC", "3.75", "XYZ", "0.0"]

lst1=[]
lst2=[]

for x in decimals:
   try:
      lst1.append(float(x.strip()))
   except:
      lst2.append(x)

print(lst1,)