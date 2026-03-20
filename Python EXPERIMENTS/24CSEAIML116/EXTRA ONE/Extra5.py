def rec_min(L):
    if len(L)==1:
        return L[0]
    else:
        m=rec_min[0]
        return L[0]if L[0]<m else m
    print()