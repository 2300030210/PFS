Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #list
>>> #list[]
>>> a=[3,5.6,"python",9+3j,True,False]
>>> print(a)
[3, 5.6, 'python', (9+3j), True, False]
>>> type(a)
<class 'list'>
>>> b=9
>>> type(b)
<class 'int'>
>>> c[9]
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    c[9]
NameError: name 'c' is not defined
>>> c=[9]
>>> type(c)
<class 'list'>
>>> #methods in list
>>> #append
>>> a=["python","java","c"]
>>> a.append("c++")
>>> a
['python', 'java', 'c', 'c++']
>>> a.append("ml","ai")
Traceback (most recent call last):
  File "<pyshell#15>", line 1, in <module>
    a.append("ml","ai")
TypeError: list.append() takes exactly one argument (2 given)
>>> a.append["ml","ai"]
Traceback (most recent call last):
  File "<pyshell#16>", line 1, in <module>
    a.append["ml","ai"]
TypeError: 'builtin_function_or_method' object is not subscriptable
>>> a.append(["ml","ai"])
>>> a
['python', 'java', 'c', 'c++', ['ml', 'ai']]
>>> #extend()
>>> a=["java","html","css"]
>>> a.extend(["js","bs"])
>>> a
['java', 'html', 'css', 'js', 'bs']
>>> #insert()
>>> b=["apple","banana","grapes"]
>>> b.insert(1,"mango")
>>> b
['apple', 'mango', 'banana', 'grapes']
>>> #sort()
a=["kiwi","mango","apple","dragon","berry"]
a.sort()
a
['apple', 'berry', 'dragon', 'kiwi', 'mango']
b=[3,2,4,7,8,9,1,0,100]
b.sort()
b
[0, 1, 2, 3, 4, 7, 8, 9, 100]
#reverse()
a=["c","java","html","css"]
a.reverse()
a
['css', 'html', 'java', 'c']
b=["13","14","16","18","20"]
b.reverse()
b
['20', '18', '16', '14', '13']
#pop
a=["black","white","red","pink"]
a.pop()
'pink'
a.pop(2)
'red'
a
['black', 'white']
a.pop()
'white'

a.pop("white")
Traceback (most recent call last):
  File "<pyshell#48>", line 1, in <module>
    a.pop("white")
TypeError: 'str' object cannot be interpreted as an integer
a.remove(black)
Traceback (most recent call last):
  File "<pyshell#49>", line 1, in <module>
    a.remove(black)
NameError: name 'black' is not defined
a
['black']
a.remove("black")
a
[]
b=[1,2,3,4,5,6,7,8,9]
b.pop()
9
b
[1, 2, 3, 4, 5, 6, 7, 8]
b.pop(3)
4
b
[1, 2, 3, 5, 6, 7, 8]
#copy
a["Akhil","Abhi","Guru","Gokul"]
Traceback (most recent call last):
  File "<pyshell#59>", line 1, in <module>
    a["Akhil","Abhi","Guru","Gokul"]
TypeError: list indices must be integers or slices, not tuple
a=["Akhil","Abhi","Guru","Gokul"]
a.copy()
['Akhil', 'Abhi', 'Guru', 'Gokul']
b=a.copy()
b
['Akhil', 'Abhi', 'Guru', 'Gokul']
a.clear()
a
[]
b=[]
b.append("hi")
b
['hi']
#length and #count
a=["hi","hello","how"]
len(a)
3
b=["hello"]
len(b)
1
