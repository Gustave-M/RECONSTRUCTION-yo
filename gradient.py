import numpy as np
from src.operators.sparsifier import Sparsifier

class Gradient(Sparsifier):

    def transform(self, x:np.ndarray)->np.ndarray:
        factor = -1.0
        x1 = x + factor * np.roll(x, shift=1, axis=1)
        x2 = x + factor * np.roll(x, shift=-1, axis=1)
        x3 = x + factor * np.roll(x, shift=1, axis=0)
        x4 = x + factor * np.roll(x, shift=-1, axis=0)
        z = np.stack([x1, x2, x3, x4], axis=0)
        return z

    def transposed_transform(self, z:np.ndarray)->np.ndarray:
        factor = -1.0
        z1 = z[0,:,:] + factor * np.roll(z[0,:,:], shift=-1, axis=1)
        z2 = z[1,:,:] + factor * np.roll(z[1,:,:], shift=1, axis=1)
        z3 = z[2,:,:] + factor * np.roll(z[2,:,:], shift=-1, axis=0)
        z4 = z[3,:,:] + factor * np.roll(z[3,:,:], shift=1, axis=0)
        x = z1 + z2 + z3 + z4
        x = np.squeeze(x)
        return x

    def transform_abs(self, x:np.ndarray)->np.ndarray:
        factor = 1.0
        x1 = x + factor * np.roll(x, shift=1, axis=1)
        x2 = x + factor * np.roll(x, shift=-1, axis=1)
        x3 = x + factor * np.roll(x, shift=1, axis=0)
        x4 = x + factor * np.roll(x, shift=-1, axis=0)
        z = np.stack([x1, x2, x3, x4], axis=0)
        return z

    def transposed_transform_abs(self, z:np.ndarray)->np.ndarray:
        factor = 1.0
        z1 = z[0,:,:] + factor * np.roll(z[0,:,:], shift=-1, axis=1)
        z2 = z[1,:,:] + factor * np.roll(z[1,:,:], shift=1, axis=1)
        z3 = z[2,:,:] + factor * np.roll(z[2,:,:], shift=-1, axis=0)
        z4 = z[3,:,:] + factor * np.roll(z[3,:,:], shift=1, axis=0)
        x = z1 + z2 + z3 + z4
        x = np.squeeze(x)
        return x