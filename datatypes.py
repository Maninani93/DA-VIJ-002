Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #data types
>>> a=7
>>> type(a)
<class 'int'>
>>> b=9.7
>>> type(b)
<class 'float'>
>>> c='python'
>>> type(c)
<class 'str'>
>>> d="course"
>>> type(d)
<class 'str'>
>>> z='''codegnan'''
>>> type(z)
<class 'str'>
>>> a=4+9j
>>> type(a)
<class 'complex'>
>>> type(3+2j)
<class 'complex'>
>>> n=8+3j
>>> type(n)
<class 'complex'>
>>> r=7j
>>> type(r)
<class 'complex'>
>>> d=True
>>> type(d)
<class 'bool'>
>>> s=true
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    s=true
NameError: name 'true' is not defined. Did you mean: 'True'?
>>> type(s)
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    type(s)
NameError: name 's' is not defined
>>> t=False
>>> type(t)
<class 'bool'>
