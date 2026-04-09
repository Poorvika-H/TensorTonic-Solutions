import numpy as np

def entropy_node(y):
    """
    Compute entropy for a single node using stable logarithms.
    """
    # Write code here
    import numpy as np

def entropy_node(y):
    if len(y) == 0:   # 🔥 FIX
        return 0.0

    counts = [0] * (max(y) + 1)

    for i in y:
        counts[i] += 1

    t = sum(counts)
    entropy = 0

    for c in counts:
        if c == 0:
            continue
        entropy += -(c/t) * np.log2(c/t)

    return float(entropy)