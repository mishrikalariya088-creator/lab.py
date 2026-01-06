Python 3.10.2 (tags/v3.10.2:a58ebcc, Jan 17 2022, 14:12:15) [MSC v.1929 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
x="hello world"
print(x);  #str
hello world
x="20  #int
SyntaxError: unterminated string literal (detected at line 1)
x=20
print(x);   #int
20
x=20.5
print(20.5); #float
20.5
x=1i
SyntaxError: invalid decimal literal
x=1j
print(x);  #complex
1j
x=["apple","banana","cherry"]
print(x);  #list
['apple', 'banana', 'cherry']
x=["apple","banana","cherry"]
print(x)   #taple
['apple', 'banana', 'cherry']
x=range(6)
print(x)   #range
range(0, 6)
x={"name";"john",age":"36"}
   
SyntaxError: unterminated string literal (detected at line 1)
x={"name";"john","age":"36"}
   
SyntaxError: invalid syntax
x={"name":"john","age":"36"}
   
print(x)   #dict
   
{'name': 'john', 'age': '36'}
x={"apple","banana","cherry"}
   
print(x) #set
   
{'cherry', 'apple', 'banana'}
x=forzenset({"apple","banana","cherry"}
            print(x)   #frozenset
            