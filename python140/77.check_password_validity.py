import re

n=str(input("Enter str :  "))
if 6<=len(n)<=12:
    if re.match(r"^(?=.*[a-z])(?=.*[0-9])(?=.*[A-Z])(?=.*[@#$])",n):
        print(True)
else:
    print(False)
    
    
        
    
    
