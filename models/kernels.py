import numpy as np

def rbf_kernel(x1, x2, lengthscale, sigma_f):
    sq_r = np.sum((x1-x2)**2)
    return sigma_f*np.exp(sq_r/(2*lengthscale**2))