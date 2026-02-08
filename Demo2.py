import numpy as np;

n = np.array([
  [[5,10,15], [20,25,30]],   # block 0
  [[30,35,40], [50,55,60]]  # block 1
]);

print(n)
print(n.ndim)

reshape = n.reshape(-1)
print(reshape)