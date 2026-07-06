Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #tuple()
>>> a=(4,5.6,"Akhil",8+9j,True,False)
>>> print(a)
(4, 5.6, 'Akhil', (8+9j), True, False)
>>> type(a)
<class 'tuple'>
>>> len(a)
6
>>> a.index(8+9j)
3
>>> a.conut(True)
Traceback (most recent call last):
  File "<pyshell#6>", line 1, in <module>
    a.conut(True)
AttributeError: 'tuple' object has no attribute 'conut'. Did you mean: 'count'?
>>> a.count(True)
1
>>> #sers{}
>>> #sets{}
>>> a={3,6.9,"python",8+9j,True,False}
>>> print(a)
{False, True, 3, (8+9j), 'python', 6.9}
>>> type(a)
<class 'set'>
>>> b={6,9,3,5,6,10,9,20,5}
>>> print(b)
{3, 20, 5, 6, 9, 10}
>>> a={2,3,4,5,6,7,8,9}
>>> b={6,7,8,9}
>>> b.issubset(a)
True
>>> a.issubset(b)
False
>>> a={4,5,6,7,8,9}
>>> b={6,7,8,9}
>>> a.issuperset(b)
True
>>> #union()
>>> a={1,2,3,4,5,6,7}
>>> b={5,6,7,8,9,10}
>>> a.union(b)
{1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
>>> #intersection()
>>> a={3,4,5,6,7,8,9}
>>> b={7,8,9,10,11,12}
>>> a.intersection(b)
{8, 9, 7}
a={10,11,12,13,14,15,16}
b={6,7,8,12,13,14,15,16,17}
a.differnce(b)
Traceback (most recent call last):
  File "<pyshell#32>", line 1, in <module>
    a.differnce(b)
AttributeError: 'set' object has no attribute 'differnce'. Did you mean: 'difference'?
a={10,11,12,13,14,15,16}
#
b={6,7,8,12,13,14,15,16,17}
a.differnce(b)
Traceback (most recent call last):
  File "<pyshell#36>", line 1, in <module>
    a.differnce(b)
AttributeError: 'set' object has no attribute 'differnce'. Did you mean: 'difference'?
#differnce
a=a={10,11,12,13,14,15,16}
b={6,7,8,12,13,14,15,16,17}a=a={10,11,12,13,14,15,16}
SyntaxError: invalid syntax

