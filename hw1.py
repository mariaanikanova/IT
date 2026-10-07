#!/usr/bin/python3
from string import printable
dna = input().upper()
f = True
for i in printable.replace('A','*').replace('C','*').replace('G','*').replace('T','*'):
    if i in dna:
        print('у вас ошибка :(')
        f = False
        break
def f(s, d):
    l = []
    for i in range(0,len(d)-len(s)):
        if d[i:i+len(s)] == s:
            l.append(i)
    return l
if f:
    print(dna)
    print('A',dna.count('A'))
    print('C',dna.count('C'))
    print('T',dna.count('T'))
    print('G',dna.count('G'))
    dna_new = dna
    dna_new = dna_new.replace('A','1')
    dna_new = dna_new.replace('C','2')
    dna_new = dna_new.replace('G','C')
    dna_new =dna_new.replace('T','A')
    dna_new =dna_new.replace('1','T')
    dna_new =dna_new.replace('2','G')
    print(dna_new)
    print('введи')
    a = input().upper()
    print(f(a,dna))
