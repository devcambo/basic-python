print("It's alright")
print("He is called 'Johnny'")
print('He is called "Johnny"')

a = '''Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua.'''
print(a)

print('------------------------')
sampleTxt = "Welcome to Cambodia"

# Get first character in str
print(sampleTxt[0])

# Looping through a str
for i in sampleTxt:
    print(i)
    
# Get a length of a str
print(len(sampleTxt))

# Check whether the word is in the str or not
print('Cambodia' in sampleTxt)
print('Thailand' not in sampleTxt)

# Slice a word Cambodia from a str
print(sampleTxt[11:len(sampleTxt)])

# Slice from the start of the text
print(sampleTxt[:2])

# Slice to the end of the text
print(sampleTxt[11:])

# Make all str uppercase or lower case
print(sampleTxt.upper())
print(sampleTxt.lower())

# Remove white space
textWithSpace = '    Khmer   '
print(textWithSpace)
print(textWithSpace.strip())

# Replace a string with other string
khmerWord = 'I love my phone'
print(khmerWord.replace('I', 'We'))

# Spliting Str
var1 = 'Cambodia, Thailand are not the same'
cam, thai = var1.split(",")
print(var1.split(','))
print(cam)
print(thai)

# Formating a string by using f string or format function() in js we call this string literal
stuName = "piseth"
age = 25
isPassed = True
print(f'His name is {stuName}. He is {age}. He also {isPassed}')
