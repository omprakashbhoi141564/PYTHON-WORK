sentence = input("Enter a sentence")
list1 = sentence.split()
print("Words with index.")
for i,word in enumerate(list1):
    print(i,word)
list2=list(range(1,len(list1)+1))
list3=list(zip(list1,list2))
print("Combined List:")
print(list3)