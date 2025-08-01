#Write a program to show students' grades by entering five subject marks and calculating average marks and grades. For example, if the average is between 91 to 100, A2 is between 81 to 90, and so on, do it till grade E2?
a=float(input("Plesse enter your work in  scince"))
b=float(input("Plesse enter your work in  cme"))
c=float(input("Plesse enter your work in  french"))
d=float(input("Plesse enter your work in  math"))
e=float(input("Plesse enter your work in  chinese"))
total=a+b+c+d+e
average=total/5
if average>=91 and average<=100:
    print(f"{average}a1 is your grade")
elif average>=81 and average<=90:
    print(f"{average}a2 is your grade")
elif average>=71 and average<=80:
    print(f"{average}b1 is your grade")
elif average>=61 and average<=70:
    print(f"{average}b2 is your grade")
elif average>=51 and average<=60:
    print(f"{average}c1 is your grade")
elif average>=41 and average<=50:
    print(f"{average}c2 is your grade")
elif average>=31 and average<=40:
    print(f"{average}d1 is your grade")
elif average>=21 and average<=30:
    print(f"{average}d2 is your grade")
elif average>=11 and average<=20:
    print(f"{average}e1 is your grade")
else:
    print(f"{average}e2 is your grade")