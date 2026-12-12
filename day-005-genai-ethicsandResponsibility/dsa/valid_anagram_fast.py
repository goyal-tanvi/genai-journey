def valid_anagram(s,t):
    counts_s={}
    counts_t={}
    if len(s) == len(t):
        for c in s:
            counts_s[c]=counts_s.get(c,0)+1
        for c in t:
            counts_t [c]=counts_t.get(c,0)+1
        return counts_s==counts_t
    return False


        


s="core"
t="rore"
print(valid_anagram(s,t))

s1="arble"
t1="rable"
print(valid_anagram(s1,t1))