import re

with open('berita.txt','r') as f:
    data = f.readline()
    ptrn = r'Prof\.([A-Za-z .]+)(?=,)'
    mtchs = re.findall(ptrn, data)
    names = []
    for i in set(mtchs):
        name = re.findall(r'\.* ([A-Za-z ]+)',i)
        names.append(name[-1])
    print(sorted(names))