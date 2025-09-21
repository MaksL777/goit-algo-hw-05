def boyer_moore(text: str, pattern: str) -> int:
    m, n = len(pattern), len(text)              
    if m == 0:
        return 0

    skip = {}        
    for k in range(m - 1):
        skip[pattern[k]] = m - k - 1

    i = m - 1
    while i < n:
        j = m - 1
        k = i
        while j >= 0 and text[k] == pattern[j]:           
            j -= 1
            k -= 1
        if j == -1:
            return k + 1
        i += skip.get(text[i], m)
    return -1          
