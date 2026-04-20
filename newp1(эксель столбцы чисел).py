f=open("input1.csv")
for s in f:
    nums=list(map(int,s.split(";")))
    a=nums[0]
    b=nums[1]
    c=nums[2]
    print(a,b,c)