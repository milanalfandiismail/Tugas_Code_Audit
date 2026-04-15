# program nilai
import math

x = []
y = []

def f(a,b,c,d,e):
    t = a+b+c+d+e
    r = t/5
    return r

def g(n):
    if n>=90:
        return "A"
    elif n>=80:
        return "B"
    elif n>=70:
        return "C"
    elif n>=60:
        return "D"
    else:
        return "E"

def h(data):
    # hitung
    tot = 0
    for i in range(len(data)):
        tot = tot + data[i]
    r = tot / len(data)
    return r

def p(nm, sc):
    # print data
    print("nama: " + nm)
    print("nilai: " + str(sc))
    nf = g(sc)
    print("grade: " + nf)
    if nf == "A" or nf == "B":
        print("LULUS")
    else:
        print("TIDAK LULUS")
    print("---")

# main
data_siswa = [["Budi", 85, 90, 78, 92, 88],["Ani", 60, 55, 70, 65, 58],["Cici", 95, 98, 92, 97, 94]]

for i in range(len(data_siswa)):
    d = data_siswa[i]
    nm = d[0]
    sc = f(d[1],d[2],d[3],d[4],d[5])
    x.append(nm)
    y.append(sc)
    p(nm, sc)

print("rata-rata kelas: " + str(h(y)))