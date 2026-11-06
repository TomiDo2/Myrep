n = [5, 1, 4, 2, 8]
count = 0

for j in range(len(n)):
    for k in range(j+1, len(n)):
        if n[j] > n[k]:
            count += 1
            n[j], n[k] = n[k], n[j]       
print(n, count)