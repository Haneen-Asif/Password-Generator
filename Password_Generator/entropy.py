import math


def calculate_entropy(password, pool_size):
    """
    Shannon entropy estimation:
    entropy = log2(pool_size^length)
    """
    length = len(password)
    entropy = length * math.log2(pool_size)
    return round(entropy, 2)


def strength_label(entropy):
    if entropy < 40:
        return "Weak"
    elif entropy < 60:
        return "Moderate"
    elif entropy < 80:
        return "Strong"
    else:
        return "Very Strong"