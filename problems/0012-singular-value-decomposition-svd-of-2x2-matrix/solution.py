import numpy as np

def svd_2x2_singular_values(A: np.ndarray) -> tuple:
    """
    Compute SVD of a 2x2 matrix using one Jacobi rotation.
    
    Args:
        A: A 2x2 numpy array
    
    Returns:
        Tuple (U, S, Vt) where A ≈ U @ diag(S) @ Vt
        - U: 2x2 orthogonal matrix
        - S: length-2 array of singular values
        - Vt: 2x2 orthogonal matrix (transpose of V)
    """
    eigenvals, eigenvects = np.linalg.eigh(A.T @ A)
    idx = np.argsort(-eigenvals)
    eigenvals = eigenvals[idx]
    V = eigenvects[:, idx]
    S = np.sqrt(np.clip(eigenvals, 0, None))
    U = (A @ V) / S
    
    return U, S, V.T  
