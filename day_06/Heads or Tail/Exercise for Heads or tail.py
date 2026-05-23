import random

headortail = random.randint(0,100)

print(f"Your draw gave a {headortail}  ")

if headortail >= 50:
    print("Head")
else :
    print("Tail")

