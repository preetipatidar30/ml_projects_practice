dict1={"a":3,"b":2,"c":1}
sort_dict=dict(sorted(dict1.items()))
print(sort_dict)
for key,value in sort_dict.items():
    print(f"{key}:{value}")