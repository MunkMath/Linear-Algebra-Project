import numpy as np
from VectorClass import Vector

# ~ Prompts for user
print("Please enter a vector as [x,y,z,...].")
prompt1 = input("Enter first vector: ")
prompt2 = input("Enter second vector: ")


# ~ Next lines converts prompt input to a genuine list
vector1 = list(prompt1)
vector1.remove('[')
vector1.remove(',')
vector1.remove(',')
vector1.remove(']')

for index in range(len(vector1)):
	numbered = float(vector1[index])
	vector1[index] = numbered

vector2 = list(prompt2)
vector2.remove('[')
vector2.remove(',')
vector2.remove(',')
vector2.remove(']')

for index in range(len(vector2)):
	numbered = float(vector2[index])
	vector2[index] = numbered

# ~ Conversion of lists into vectors using Vector class
v = Vector(*vector1)
w = Vector(*vector2)




print("\n\nYour vectors with norms entered are: ")
norm1 = v.norm
norm2 = w.norm
print(str(vector1) + " with norm " + str(norm1))
print(str(vector2) + " with norm " +  str(norm2))

print("\nNormalized forms: ")
v.display_normalized()
w.display_normalized()

print("\nSum and difference of vectors:")
(v+w).display()
(v-w).display()


print("\nInner product:")
print(v*w)
rad = v.angle(w)
deg = np.rad2deg(rad)

print("\nAngles in radians and degres:")
print("In radians: " + str(rad))
print("In degrees: " + str(deg))



