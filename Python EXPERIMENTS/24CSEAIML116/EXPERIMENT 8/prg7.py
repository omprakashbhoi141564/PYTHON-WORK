def  count_vowel(str):
    vol = "aeiouAEIOU"
    count=0
    for i in str:
        if i in vol:
         count+=1
    return count
print(count_vowel("Omkar"))