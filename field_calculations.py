import numpy as np

def compute_e_field_2d(grid_limits=(-5,5,-5,5), npoints=60, charges=None, k=1.0, eps=1e-6):
    xmin, xmax, ymin, ymax = grid_limits
    x = np.linspace(xmin, xmax, npoints)
    y = np.linspace(ymin, ymax, npoints)
    X, Y = np.meshgrid(x, y)
    Ex = np.zeros_like(X)
    Ey = np.zeros_like(Y)
    if charges is None:
        charges = []

    for (q, xq, yq) in charges:
        Rx = X - xq
        Ry = Y - yq
        r2 = Rx**2 + Ry**2 + eps
        r = np.sqrt(r2)
        Ex += k * q * Rx / (r2 * r)
        Ey += k * q * Ry / (r2 * r)

    E_mag = np.sqrt(Ex**2 + Ey**2)
    return X, Y, Ex, Ey, E_mag


def compute_e_field_3d(charges=None, grid_range=5, npoints=12, eps=1e-6):
    x = np.linspace(-grid_range, grid_range, npoints)
    y = np.linspace(-grid_range, grid_range, npoints)
    z = np.linspace(-grid_range, grid_range, npoints)
    X, Y, Z = np.meshgrid(x, y, z)
    Ex = np.zeros_like(X)
    Ey = np.zeros_like(Y)
    Ez = np.zeros_like(Z)
    if charges is None:
        charges = []

    for (q, xq, yq, zq) in charges:
        Rx = X - xq
        Ry = Y - yq
        Rz = Z - zq
        r3 = (Rx**2 + Ry**2 + Rz**2)**1.5 + eps
        Ex += q * Rx / r3
        Ey += q * Ry / r3
        Ez += q * Rz / r3

    E_mag = np.sqrt(Ex**2 + Ey**2 + Ez**2)
    return X, Y, Z, Ex, Ey, Ez, E_mag
