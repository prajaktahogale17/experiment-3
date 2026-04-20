s1 = input("Enter the first string: ")
s2 = input("Enter the second string: ")

# Normalize by removing spaces and converting to lowercase
normalized1 = ''.join(s1.split()).lower()
normalized2 = ''.join(s2.split()).lower()

if sorted(normalized1) == sorted(normalized2):
    print("The strings are anagrams.")
else:
    print("The strings are not anagrams.")
