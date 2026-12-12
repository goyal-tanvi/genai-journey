def anagram (s,t):
    return sorted(s)==sorted(t)


s="listen"
t="silent"
s1="ab"
t1="a"
print(anagram(s,t))
print(anagram(s1,t1))
