import numpy as np

a = np.arange(9, dtype=np.float_)
print('first array:')
print(a)
print('\n')

b = np.array([10, 10,10])
print('second array:')
print(b)
print('\n')

print('add two arrays:')
print(np.add(a, b))
print('\n')

print('subtract two arrays:')
print(np.subtract(a, b))
print('\n')

print('multiply two arrays:')
print(np.multiply(a, b))
print('\n')

print('divide two arrays:')
print(np.divide(a, b))
print('\n')