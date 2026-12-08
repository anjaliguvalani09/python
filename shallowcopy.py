import copy

org = [[10,20],[30,40]]

shallow=copy.copy(org)
deep = copy.deepcopy(org)

#print(shallow)

org[0][0]=100

print(org)
print(shallow)
print(deep)