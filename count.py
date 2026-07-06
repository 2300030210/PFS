Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #count
>>> a="twinkle twinkle little star"
>>> a.count("twinkle")
2
>>> a.count("k")
2
>>> a.count("t)
...         
SyntaxError: unterminated string literal (detected at line 1)
>>> a.count("t")
...         
5
>>> a.count(" ")
...         
3
>>> #find a string
...         
>>> b="python"
...         
>>> a[2]
...         
'i'
>>> a.find("t"
...        )
...         
0
>>> a.find("t")
...         
0
>>> b.find("t")
...         
2
>>> a.find("n")
...         
3
>>> b="hello"
...         
>>> b.find("1")
...         
-1
>>> b[2:4]
...         
'll'
