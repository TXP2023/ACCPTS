import random
import string


n = random.randint(1, 10)
m = random.randint(1, 10)
print(f"{n} {m}")


for _ in range(m):
    num = random.randint(0, 20)  
    word_len = random.randint(1, 10)
    word = ''.join(random.choices(string.ascii_lowercase, k=word_len))
    print(f"{num} {word}")


littlez_line = random.randint(0, n-1) 
for i in range(n):

    if i == littlez_line:
        first_str = "littlez"
    else:
        first_len = random.randint(1, 10)
        first_str = ''.join(random.choices(string.ascii_lowercase, k=first_len))
    
  
    second_len = random.randint(1, 30)
    second_str = ''.join(random.choices(string.ascii_lowercase, k=second_len))
    
    print(f"{first_str} {second_str}")


a = random.randint(1, 10)
b = random.randint(1, 10)
print(f"{a} {b}")