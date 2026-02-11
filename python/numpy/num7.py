import numpy as np

x = np.array([1,2,3])
y = np.array([4,5,6])

z = x + y
q = x * y
v = x - 10
# print(z)
# print(q)
# print(v)

# print(z[z > 7])
# print(z < 5)



# dot

a = np.array([[1,2,3],[4,5,6],[7,8,9]])
b = np.array([[11,22,33],[12,23,43],[21,43,55]])
print(np.dot(a,b))

print(np.matmul(a,b))