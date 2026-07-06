Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #negative
>>> a="I am learning python
SyntaxError: unterminated string literal (detected at line 1)
>>> a="I am learning python"
>>> a[-6]+a[-5]+a[-4]+a[-3]+a[-2]+a[-1]
'python'
>>> b= "Python FullStack"
>>> b[-5]+b[-4]+b[-3]+b[-2]+b[-1]
'Stack'
>>> b[-9]+b[-8]+b[-7]
'Ful'
>>> b[-9]+b[-8]+b[-7]+b[-6]
'Full'
>>> b[-16]+b[-15]+b[-14]+b[-13]+b[-12]+b[-11]
'Python'
