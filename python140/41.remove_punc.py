punctuations = '''!()-[]{};:'"\,<>./?@#$%^&*_~'''
st =str(input("enter str"))
ss=""
for ch in st:
    if ch not in punctuations:
        ss=ss+ch
print(ss)