def group_anagram(words):
    group={}
    for n in words:
        key= "".join(sorted(n))
        group.setdefault(key,[]).append(n) 
    return list(group.values())   



words=["eat","tea","tan","ate","nat","bat"]
print(group_anagram(words))