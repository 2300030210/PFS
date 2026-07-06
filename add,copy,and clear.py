Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #add,copy,and clear
>>> a={3,4,5,6,7,8}
>>> a.add(10)
>>> a
{3, 4, 5, 6, 7, 8, 10}
>>> b=a.copy()
>>> b
{3, 4, 5, 6, 7, 8, 10}
>>> a.clear()
>>> a
set()
>>> c=set()
>>> c.add(30)
>>> c
{30}
>>> #pop
>>> a={5,6,7,8,9}
>>> a.pop()
5
>>> a.pop(0)
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    a.pop(0)
TypeError: set.pop() takes no arguments (1 given)
>>> a.remove(7)
>>> a
{6, 8, 9}
>>> #discard
>>> a={2,3,4,5,6}
>>> a.discard(4)
>>> a
{2, 3, 5, 6}
>>> b={4,5,6,7,8}
>>> c={8,9,10,11}
>>> b.isdisjoint(b)
False
>>> #length()
>>> a={4,5,6,7,8}
>>> len(a)
5
>>> a.count(7)
Traceback (most recent call last):
  File "<pyshell#27>", line 1, in <module>
    a.count(7)
AttributeError: 'set' object has no attribute 'count'
>>> a.index(2)
Traceback (most recent call last):
  File "<pyshell#28>", line 1, in <module>
    a.index(2)
AttributeError: 'set' object has no attribute 'index'
