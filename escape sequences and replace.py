Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #escape sequences
>>> #\n->new line
>>> #\t->tab space
>>> a="name\nmobileno\tmailid\ncollege\tbranch"
>>> print(a)
name
mobileno	mailid
college	branch
>>> b="name:Akhil Ghantasala\nmobileno:9492239652\tmailid:ghantasalaakhileswar@gmail.com\ncollege:KLU\tcse
SyntaxError: unterminated string literal (detected at line 1)
>>> b="name:Akhil Ghantasala\nmobileno:9492239652\tmailid:ghantasalaakhileswar@gmail.com\ncollege:KLU\tcse"
>>> print(b)
name:Akhil Ghantasala
mobileno:9492239652	mailid:ghantasalaakhileswar@gmail.com
college:KLU	cse
>>> #replace()
>>> c="wait until you succeed"
>>> c.replace("wait","work")
'work until you succeed'
>>> d="i love python"
>>> d.replace("python","java")
'i love java'
>>> e="my birthday is july 12"
>>> e.replace("july 12
...           
SyntaxError: unterminated string literal (detected at line 1)
>>> e.replace("july 12","july13")
...           
'my birthday is july13'
>>> e.replace("july 12","july 13")
...           
'my birthday is july 13'
>>> b
...           
'name:Akhil Ghantasala\nmobileno:9492239652\tmailid:ghantasalaakhileswar@gmail.com\ncollege:KLU\tcse'
>>> e
...           
'my birthday is july 12'
