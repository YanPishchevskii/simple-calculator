#!/usr/bin/env python
# coding: utf-8

# In[ ]:


a=float(input())
b=float(input())
o=input()
if o=='mod':
    if b!=0:
        print(a%b)
    else: 
        print('Деление на 0!')
if o=='+':
    print(a+b)
if o=='-':
    print(a-b)
if o=='/':
    if b!=0:
        print(a/b)
    else:
        print('Деление на 0!')
if o=='*':
    print(a*b)
if o=='pow':
    print(a**b)
if o=='div':
    if b!=0:
        print(a//b)
    else:
        print('Деление на 0!')


# In[ ]:




