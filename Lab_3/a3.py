a=int(input());
b=int(input());
c=0;

if(b>a):
    c=b-a;
else:
    c=10000;
    c=c+b;
    c=c-a;
x=c;
if(c<=300):
    pr=21;
    c=0;
else:
    pr=21;
    c-=300;
if(c<300):
    pr=pr+c*0.06;
    c=0;
else:
    pr=pr+300*0.06;
    c-=300;
if(c<=200):
    pr=pr+c*0.04;
    c=0;
else:
    c-=200;
    pr=pr+200*0.04;
pr=pr+c*0.025;

sr=pr/x;

headers = ["Предыдущее", "Текущее", "Использовано", "К оплате", "Ср. цена m^3"]
values = [
    str(a),
    str(b),
    str(x),
    f"{pr:.2f}",
    f"{sr:.2f}"
    ]
print("  ".join(f"{h:<14}" for h in headers))
print("  ".join(f"{v:<14}" for v in values))