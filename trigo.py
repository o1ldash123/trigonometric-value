# 1 import math
# 2 request for an angle in degrees and convert to radians
# 3  calculate the sine, cosine, and tangent of the angle
# 4  display the results
# easy
# #
import math
angle_degrees = int(input("Enter an angle in degrees: "))

def evaluate(angle) :
    ''' This function calculates the sine, cosine, and tangent of an angle in degrees to 
    radians and returns the results as a formatted string.'''
    theRadiant =  math.radians(angle)
    sine = math.sin(theRadiant) 
    cosine = math.cos(theRadiant)
    tangent = math.tan(theRadiant)
    return  '\nSine : ' +str(sine) + '\nCos : ' + str(cosine) + '\nTan : ' + str(tangent)


print(evaluate.__doc__)
print(evaluate(angle_degrees))