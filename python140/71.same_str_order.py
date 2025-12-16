from collections import OrderedDict
def checksame(str1,refe):
    str_dic=OrderedDict.fromkeys(str1)
    refe_dic=OrderedDict.fromkeys(refe)
    return str_dic==refe_dic

input_str="hello world"
ref="helho wrld"
res=checksame(input_str,ref)
print(res)