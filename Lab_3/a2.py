import string;
allowed="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789*-#";
x=input(string);
b=False;
m=False;
ss=False;
n=False;
i=False;
any=True;
special_chars="*-#"
for a in x:
    if a.isupper():
        b=True;
    if a.islower():
        m=True;
    if a.isdigit():
        n=True;
    if a in special_chars:
        ss=True;
    if a not in allowed:
        i=True;


if len(x)!=8:
    print("Длина пароля не равна 8")
    any=False
if b==False:
    print("В пароле отсутствуют заглавные буквы")
    any=False
if m==False:
    print("В пароле отсутствуют строчные буквы")
    any=False
if n==False:
    print("В пароле отсутствуют цифры")
    any=False
if ss==False:
    print("В пароле отсутствуют специальные символы")
    any=False
if i==True:
    print("В пароле используются непредусмотренные символы")
    any=False

if any==True:
    print("Надежный пароль")