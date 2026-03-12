def mathcoint(words):
    lst = []
    ctr = 0

    for word in words:
        if len(word) > 1 and word[0] == word[-1]:
            ctr += 1
            lst.append(word)
    

    print("The first letter and  the last letter which are same are: ",lst)
    return ctr

count = mathcoint(["abc","kfc","cfc","bwb"])
print("Number of Words having first and last letter are same: ",count)
