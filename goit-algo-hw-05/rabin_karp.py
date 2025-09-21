def rabin_karp(text: str, pattern: str, d=256, q=101) -> int:
    n, m = len(text), len(pattern)
    if m == 0:
        return 0

    h = pow(d, m-1) % q
    p = t = 0     
   
    for i in range(m):
        p = (d * p + ord(pattern[i])) % q
        t = (d * t + ord(text[i])) % q

    for s in range(n - m + 1):
        if p == t and text[s:s+m] == pattern:      
            return s 
        if s < n - m:
            t = (d * (t - ord(text[s]) * h) + ord(text[s+m])) % q   
    return -1
 