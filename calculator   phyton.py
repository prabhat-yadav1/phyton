#-------------------------------------------------------------------------------
# Name:        module1
# Purpose:
#
# Author:      prabh
#
# Created:     13-03-2025
# Copyright:   (c) prabh 2025
# Licence:     <your licence>
#--------------------------------------------------------------------------fisrt = input("enter fisrt no:")
fisrt = input("enter fisrt no:")
operator = input ("(+,-,*,%,/,):")
second = input(" enter second no:")
fisrt= int(fisrt)
second = int (second)
if operator =='+':
   print(fisrt + second)
elif operator =='-':
   print(fisrt - second)
elif operator =='*':
   print(fisrt * second)
elif operator =='%':
   print(fisrt & second)
elif operator =='/':
   print(fisrt / second)
else:
   print(" invalid operation ")
