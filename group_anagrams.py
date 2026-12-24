def group_anagrams(strs):
    groups = {} #used to store the group of same type of values
    for word in strs:
        key = ''.join(sorted(word)) # used to group all the words in order like "actcatpots"
        if key not in groups:
            groups[key] = []
        groups[key].append(word)
    return list(groups.values())

strs = ["act","pots","tops","cat","stop","hat"]
print(group_anagrams(strs))