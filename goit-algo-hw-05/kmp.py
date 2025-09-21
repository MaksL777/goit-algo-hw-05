def kmp(text: str, pattern: str) -> int:
    n, m = len(text), len(pattern) 
    if m == 0:
        return 0

    lps = [0] * m
    j = 0      
    i = 1
    while i < m:
        if pattern[i] == pattern[j]:
            j += 1
            lps[i] = j         
            i += 1 
        elif j > 0:
            j = lps[j - 1]
        else:
            lps[i] = 0
            i += 1 
 
    i = j = 0             
    while i < n:
        if text[i] == pattern[j]:
            i += 1
            j += 1
            if j == m:      
                return i - j
        elif j > 0:
            j = lps[j - 1]
        else:
            i += 1
    return -1
