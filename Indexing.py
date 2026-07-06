Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #Indexing
>>> a='Vijayawada'
>>> a[0]
'V'
>>> a[1]
'i'
>>> a[2]+a[3]+a[4]+a[5]
'jaya'
>>> a[0]+a[1]+a[2]+a[3]+a[4]a[5]
SyntaxError: invalid syntax
>>> a[0]+a[1]+a[2]+a[3]+a[4]+a[5]
'Vijaya'
>>> a='Iam in class'
>>> a[7]+a[8]+a[9]+a[10]+a[11]+a[12]
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    a[7]+a[8]+a[9]+a[10]+a[11]+a[12]
IndexError: string index out of range
>>> b="Iam in class"
>>> b[1]
'a'
>>> b[7]+b[9]+b[10]+b[11]+b[12]
Traceback (most recent call last):
  File "<pyshell#11>", line 1, in <module>
    b[7]+b[9]+b[10]+b[11]+b[12]
IndexError: string index out of range
>>> b[7]+b[9]+b[10]+b[11]
'cass'
>>> b[7]+b[8]+b[9]+b[10]+b[11]
'class'
