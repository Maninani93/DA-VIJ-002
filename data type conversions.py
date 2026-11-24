Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #data type conversions
>>> #int
>>> int(8)
8
>>> int(7.8)
7
>>> int('hi')
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    int('hi')
ValueError: invalid literal for int() with base 10: 'hi'
>>> int(3+4j)
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    int(3+4j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
>>> int(True)
1
>>> int(False)
0
>>> #float
>>> #float
>>> float(7)
7.0
>>> float(3.4)
3.4
>>> float('4+5j)
...       
SyntaxError: unterminated string literal (detected at line 1)
>>> float(5+3j)
...       
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    float(5+3j)
TypeError: float() argument must be a string or a real number, not 'complex'
>>> flat(True)
...       
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    flat(True)
NameError: name 'flat' is not defined. Did you mean: 'float'?
>>> flat(False)
...       
Traceback (most recent call last):
  File "<pyshell#15>", line 1, in <module>
    flat(False)
NameError: name 'flat' is not defined. Did you mean: 'float'?
flat("course")
      
Traceback (most recent call last):
  File "<pyshell#16>", line 1, in <module>
    flat("course")
NameError: name 'flat' is not defined. Did you mean: 'float'?
#string
      
str(7)
      
'7'

str(7)
      
'7'
str(3.5)
      
'3.5'
str('course')
      
'course'
str(4+8j)
      
'(4+8j)'
str(True)
      
'True'
str(False)
      
'False'
#complex
      
complex(7)
      
(7+0j)
complex(5.8)
      
(5.8+0j)
complex("codegnan")
      
Traceback (most recent call last):
  File "<pyshell#28>", line 1, in <module>
    complex("codegnan")
ValueError: complex() arg is a malformed string
complex(9j)
      
9j
complex(False)
      
0j
#boolean
      
bool(4)
      
True
bool(2.0)
      
True
bool(5+8j)
      
True
bool(True)
      
True
