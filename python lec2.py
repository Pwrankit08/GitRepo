"""                                                                    string and conditional statement
str1 = "'Hello world '"
print(str1)

str2 = "this my new pc . hello ji kaise hoo app"
print(str2)
 
  for next line 
str2 = "this my new pc . \nhello ji kaise hoo app"
print(str2)

                                                                    concatination of string

str3 = "hello"
len3 = len(str3)
print(len3)




str4 = "world"
final_str = str3 + " " + str4

print(final_str)
print(len(final_str))

                                                                    INDEXING

str5 = "ankit ghagre"
print(str5[4])

                                                                     SLICING 
 
str6 = "ankit ghagre"
ch = str6[0 : 5]
print(ch)
                                                                     STRING FUNCTION
str = "now i am studying python from apna collage"
print(str.endswith("age"))

str = "now i am studying python from apna collage"
str = str.capitalize()   #print(str.capitalize())
print(str)     


str = "now i am studying python from apna collage"
str = str.replace("o","a")
print(str)""

str = "now i am studying python from apna collage"
str = str.replace("python","java")
print(str)

str = "now i am studying python from apna collage"
str = str.find("python")
print(str)

str = "now i am studying python from apna collage"
str = str.count(" ")
print(str)

name = input("Type your name :")
print("length of your name is: ", len(name))

str =  input("enter numbers :")
print("the occurence of $ : " , str.count("$"))


light = "red"
if (light == "Green"):
    print("GO")

elif(light == "red"):
    print("stop")
elif(light == "Yellow"):
    print("Wait")

marks = input("Enter marks :")
if(marks >= "90"):
    Grade = "A+"
elif( "90" > marks >= "80"):
    Grade = "A"
elif( "80" > marks >= "70"):
    Grade = "B"
elif( "70" > marks >= "35"):
    Grade = "C"    
else:
    Grade = "FAIL"  ""

print("Grade of the student =", Grade)


number = int(input("Enter a number = "))
if(number % 2 == 0):
    print("Even")
else:
    print("odd")
"""

num1 = int(input("Enter a number 1 : "))
num2 = int(input("Enter a number 2 : "))
num3 = int(input("Enter a number 3 : "))

if(num1 >= num2 and num1 >= num3):
    print("Greatest Number is :" , num1)
elif(num2 >= num1 and num2 >= num3):
    print("Greatest Number is :" , num2)
else:
    print("Greatest Number is :" , num3)        

number = int(input("write a number :"))

if(number % 7 == 0):
    print("given number is multiple of 7")

else:
    print("Given number is not multiple of 7")