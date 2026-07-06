Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#slicing
a"Time is very precious"
SyntaxError: invalid syntax
a="Time is very precious"
a=[:12]
SyntaxError: invalid syntax
a[12:21]
' precious'
a[0:4]
'Time'
>>> a[7:12]
' very'
>>> b= "Work until you succeed"
>>> b[:14]
'Work until you'
>>> b[14:]
' succeed'
>>> b[4:10]
' until'
>>> b[[10:14]
...   
SyntaxError: invalid syntax
>>> b[10:14]
...   
' you'
>>> #negative
...   
>>> c="vizag is city of Destiny"
...   
>>> c[-12:-16]
...   
''
>>> c[-16:-12]
...   
' cit'
>>> c[-16:-11]
...   
' city'
>>> c[-7:-1]
...   
'Destin'
>>> c[-8:-1]
...   
' Destin'
>>> c[-8:-0]
...   
''
>>> c[-8:-1]
...   
' Destin'
>>> c[-25:-18]
...   
'vizag '
>>> c[-25:-17]
...   
'vizag i'
>>> c[-25:-16]
...   
'vizag is'
