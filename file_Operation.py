#Write File Code
print("==================================Wrirte file Code ================================")
file = open('sampledata.txt' , 'r+')

print("Before File Write - " + "\n" + file.read())

file.write("\nI have added new line to File")

file.close()

#Read File code
print("==================================Read file Code ================================")
file = open('sampledata.txt' , 'r')

print(file.read())

