Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#variables
print(3+8)
11
a=10
print(a)
10
b=20
print(b)
20
x=40
print(X)
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    print(X)
NameError: name 'X' is not defined. Did you mean: 'x'?
print(x)
40
z=50
print(z)
50
3=80
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?
a3=80
print(a3)
80
6a=90
SyntaxError: invalid decimal literal
a6=90
print(a6)
90
b123456=300
print(b123456)
300
#special char does not allow any sp char it only allow_
@=60
SyntaxError: invalid syntax
print(@)
SyntaxError: invalid syntax
_=50
print(_)
50
 =90
 
SyntaxError: unexpected indent
_=100
print(_)
100
#keywords dont start with any varibles
if=30
SyntaxError: invalid syntax
a=4,b=6
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
#we should use ;
a=4;b=8
print(a+b)
12
a,b=5,6
print(a,b)
5 6
a= 2, 3,4
print(a)
(2, 3, 4)
a,b,c=10
Traceback (most recent call last):
  File "<pyshell#37>", line 1, in <module>
    a,b,c=10
TypeError: cannot unpack non-iterable int object
a=b=c=10
print(a,b,c)
10 10 10
a,b,c=2,3,4,5,6,7,8,9
Traceback (most recent call last):
  File "<pyshell#40>", line 1, in <module>
    a,b,c=2,3,4,5,6,7,8,9
ValueError: too many values to unpack (expected 3, got 8)
a,b,c=123
Traceback (most recent call last):
  File "<pyshell#41>", line 1, in <module>
    a,b,c=123
TypeError: cannot unpack non-iterable int object
a,b,c=1,2,3
print(a,b,c)
1 2 3
#dont use spaces b/w two words
#dont use spaces b/w two words
#instade of space we should use _
>>> first name ="Akhil"
SyntaxError: invalid syntax
>>> frst_name="Akhil"
>>> print(first_name)
Traceback (most recent call last):
  File "<pyshell#49>", line 1, in <module>
    print(first_name)
NameError: name 'first_name' is not defined. Did you mean: 'frst_name'?
>>> print(frst_name)
Akhil
>>> fname="Akhil"
>>> lname="G"
>>> print(fname + lname)
AkhilG
>>> print(fname" "lname)
SyntaxError: invalid syntax. Perhaps you forgot a comma?
>>> print(fname+" "+lname)
Akhil G
>>> name="Akhil")
SyntaxError: unmatched ')'
>>> 
>>> name="Akhil"
>>> print(name)
Akhil
>>> print("name")
name
>>> city="vij"
>>> print(city)
vij
>>> #delect keyword
>>> a=5
>>> print(a)
5
>>> del a
>>> print(a)
Traceback (most recent call last):
  File "<pyshell#67>", line 1, in <module>
    print(a)
NameError: name 'a' is not defined. Did you mean: 'a3'?
>>> #case sensitive
>>> name="Akhil"
>>> print(name)
Akhil
>>> NAME="Akhil"
>>> print(NAME)
Akhil
>>> Name="Akhil"
>>> print(Name)
Akhil
