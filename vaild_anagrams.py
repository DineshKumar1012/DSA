from collections import Counter
def Vaild_anagrams(s1,s2):
    if len(s1)!= len(s2):
        return False
    return Counter(s1) == Counter(s2)

s = "racecar"
t = "carrace"
print(Vaild_anagrams(s,t))
print(Vaild_anagrams("jar", "jam"))