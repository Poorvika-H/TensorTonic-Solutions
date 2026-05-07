import numpy as np

def expected_value_discrete(x, p):
    """
    Returns: float expected value
    """
    # Write code here
    x = np.array(x)
    p = np.array(p)

    if x.shape != p.shape:
            raise ValueError()
    if not np.allclose(np.sum(p),1.0) :
        raise ValueError()

    res = np.sum(x*p)
    return float(res)

    
