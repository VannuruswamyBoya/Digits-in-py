import math
c=50
h=30
def calculate_0(D):
    return int(math.sqrt((2*c*D) /h))
input_sequence=input('Enter comma-separatesd values of D: ')
D_values = input_sequence.split(',')
result=[calculate_Q(int(D))for D in D_values]
print(','.join(map(str,result)))
