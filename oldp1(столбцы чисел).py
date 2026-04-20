f=open("input1.txt")
for s in f:
    stroka = s.split()
    nums=[]
    for i in range (len(stroka)):
        nums.append(int(stroka[i]))
    a=nums[0]
    b=nums[1]
    c=nums[2]
    print(a,b,c)
