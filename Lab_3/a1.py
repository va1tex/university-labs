x1=int(input());
y1=int(input());
x2=int(input());
y2=int(input());
f=int(0);
if (x1>0 and y1>0):
    if(x2>0 and y2>0):
        print("Yes, I")
        f=1
if(x1<0 and y1>0):
    if(x2<0 and y2>0):
        print("Yes, II")
        f=1
if(x1<0 and y1<0):
    if(x2<0 and y2<0):
        print("Yes, III")
        f=1
if(x1>0 and y1<0):
    if(x2>0 and y2<0):
        print("Yes, IV")
        f=1
if(f==0):
    print("No")

