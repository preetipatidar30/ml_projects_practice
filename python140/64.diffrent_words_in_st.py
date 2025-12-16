def uncc(str1,str2):
    w1=set(str1.split())
    w2=set(str2.split())
    cc=w1.symmetric_difference(w2)
    uucc=list[cc]
    return uucc