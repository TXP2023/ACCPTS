import random

n = random.randint(4, 20)
sequence = []
for num in range(1, n + 1):
    sequence.extend([num, num])
random.shuffle(sequence)

# 先输出n值（单独一行）
print(n)

# 然后逐行输出序列中的每个数字
for num in sequence:
    print(num)