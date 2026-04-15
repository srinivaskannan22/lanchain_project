a={"a":10,"b":10}
b={"a":10,"b":10}
if id(a)==id(b):
    print('same memory shared')
else:
    print(f'not same memory sharee a={id(a)} and b={id(b)}')    

print(type(a))
