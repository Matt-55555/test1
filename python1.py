lst1=[1,2,3]
lst2=lst1.copy()

print(lst1 is lst2)
print(lst1[1] is lst2[1])
lst3=list(lst1)
print(lst3 is lst1)

print("---------")
from copy import deepcopy, copy
lst4=copy(lst1)
lst5=deepcopy(lst1)
print(lst4 is lst1)
print(lst5 is lst1)
print(lst4[0] is lst1[0])
print(lst5[0] is lst1[0])
