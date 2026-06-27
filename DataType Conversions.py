Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#datatypes and conversions
int(9)
9
int("Akhil")
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    int("Akhil")
ValueError: invalid literal for int() with base 10: 'Akhil'
int(6+9j)
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    int(6+9j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
int(8.9)
8
int(True)
1
int(False)
0
#float
float(99)
99.0
flaot(5.6)
Traceback (most recent call last):
  File "<pyshell#10>", line 1, in <module>
    flaot(5.6)
NameError: name 'flaot' is not defined. Did you mean: 'float'?
float(5.9)
5.9
float("Python")
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    float("Python")
ValueError: could not convert string to float: 'Python'
flaot(5+9j)
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    flaot(5+9j)
NameError: name 'flaot' is not defined. Did you mean: 'float'?
float(5+9j)
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    float(5+9j)
TypeError: float() argument must be a string or a real number, not 'complex'
flaot(True)
Traceback (most recent call last):
  File "<pyshell#15>", line 1, in <module>
    flaot(True)
NameError: name 'flaot' is not defined. Did you mean: 'float'?
float(True)
1.0
float(False)
0.0
#string()
str(6)
'6'
str(8.6)
'8.6'
str("Akhil")
'Akhil'
str(9+5j)
'(9+5j)'
str(True)
'True'
str(False)
'False'
#copmlex
#complex
complex(1)
(1+0j)
complex(3.7)
(3.7+0j)
complex("Char)
        
SyntaxError: unterminated string literal (detected at line 1)
complex("Char")
...         
Traceback (most recent call last):
  File "<pyshell#30>", line 1, in <module>
    complex("Char")
ValueError: complex() arg is a malformed string
>>> complex(code)
...         
Traceback (most recent call last):
  File "<pyshell#31>", line 1, in <module>
    complex(code)
NameError: name 'code' is not defined. Did you forget to import 'code'?
>>> complex(5+7j)
...         
(5+7j)
>>> complex(True)
...         
(1+0j)
>>> complex(False)
...         
0j
>>> Boolean
...         
Traceback (most recent call last):
  File "<pyshell#35>", line 1, in <module>
    Boolean
NameError: name 'Boolean' is not defined
>>> #boolean
...         
>>> bool(6)
...         
True
>>> bool(0)
...         
False
>>> bool(5.9)
...         
True
>>> bool("Akhil")
...         
True
>>> bool(5+8j)
...         
True
>>> bool(True)
...         
True
>>> bool(False)
...         
False
