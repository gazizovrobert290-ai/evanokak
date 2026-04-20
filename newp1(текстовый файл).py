# сичтаем сколько пар hh 
f=open("input1.txt")
stroka=f.readline()
print(stroka)
count=0
for i in range (len(stroka)-1):
    if stroka[i]=="h" and stroka[i+1]=="h":
        count=count+1
print(count)
    