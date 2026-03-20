student={
    "Name":"Lagnesh Acharya",
    "Age":19,
    "Course":"B.Tech",
    "City":"Gunupur"
}

#display entire dictionary
print("Dictionary data:")
print(student)

#display key and value separately 
print("\nkeys in dictionary")
print(student.keys())

print("\nvalues in dictionary")
print(student.values())

#Display key-value pairs using loop
print("\nkey-valu pairs")
for key,value in student.items():
    print(key,':',value)