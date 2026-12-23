def verdict(score):
    if score < 3:
        return "near dupe"
    elif score < 8:
        return "similar"
    else:
        return "different"

