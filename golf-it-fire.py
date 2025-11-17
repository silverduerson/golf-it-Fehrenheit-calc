c=input
print("wlecome to Fehrenheit 404: The Temp Translator\n1.C->F\n2.F->C")
x=c("Enter choice: ")
if x=="1":
    a=float(c("C: "))
    print(a,"C=",a*9/5+32,"F")
elif x=="2":
    a=float(c("F: "))
    print(a,"F=",(a-32)*5/9,"C")
else:print("invalid")

