s1 = input("string 1: ")
s2 = input("string 2: ")

if s1.upper().find(s2.upper()) >= 0:
    print(f"{s2.upper()} found in the position {s1.upper().find(s2.upper())} of {s1.upper()}")
else:
    print(f"{s2.upper()} not found")

# messing with strings again
