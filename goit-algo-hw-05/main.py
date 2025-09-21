import timeit
from boyer_moore import boyer_moore            
from kmp import kmp
from rabin_karp import rabin_karp
          
def read_file(filename):
    with open(filename, "r", encoding="utf-8") as f:
        return f.read()          

text1 = read_file("article1.txt")
text2 = read_file("article2.txt")

pattern_real = "алгоритм"       # існуючий підрядок
pattern_fake = "qwerty12345"    # вигаданий підрядок

algorithms = {           
    "Boyer-Moore": boyer_moore,
    "KMP": kmp,
    "Rabin-Karp": rabin_karp
}

for name, func in algorithms.items():
    for text, label in [(text1, "Стаття 1"), (text2, "Стаття 2")]:           
        for pattern in [pattern_real, pattern_fake]:
            t = timeit.timeit(lambda: func(text, pattern), number=10)
            print(f"{label} | {name} | Підрядок: {pattern} | Час: {t:.6f} сек")
           