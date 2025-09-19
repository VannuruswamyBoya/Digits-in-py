#Accept input from the user
sentence = input('enter a sentence: ')
#Initialize counteres for letters and digits
letter_count=0
digit_count=0
#Iterate through each character in the sentence
for char in sentence:
    if char.isalpha():
        letter_count+=1
    elif char.isdigit():
        digit_count+=1
#print the results
print('LETTES',letter_count)
print('DIGITS',digit_count)
