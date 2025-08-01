import random
import string
import time
lent = int(input("Enter the length of the password: "))
upper_char = input("Enter 'Y' if you want Upper case char else 'n': ") 
lower_char = input("Enter 'Y' if you want lower case char else 'n': ") 
num = input("Enter 'Y' if you want include number else 'n':")
sym = input("Enter 'Y' if you want include Symbole else 'n':")

print()
print("The length of the password is.. ", lent )

print()
lit = []
def ram_pass():
    length = lent
    while length>0:
        if upper_char.lower() == "y":     
            lit.append(random.choice(string.ascii_uppercase))
            length-=1
            if length<=0:
                break
        if lower_char.lower() == "y":
            lit.append(random.choice(string.ascii_lowercase))
            length-=1
            if length<=0:
                break
        if num.lower() == "y":
            lit.append(random.choice(string.digits))
            length-=1
            if length<=0:
                break
        if sym.lower() == "y":
            lit.append(random.choice(string.punctuation))
            length-=1
            if length<=0:
                break

ram_pass()
random.shuffle(lit)
print("Your password is generating...")
time.sleep(3)
print()
print("Your password is : ","".join(lit))
