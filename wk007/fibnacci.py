n = 2
fib = [0, 1]

for i in range(0, n-2):
    c = fib[i] + fib[i+1]
    fib.append(c)

evsum = 0
even = []
seq = ""
for k in fib:
    if k % 2 == 0:
        even.append(k)
        evsum += k
    seq += f"{k}, " 
    #seq += ", ".join(str(k))
seq = seq.rstrip(", ")

rev_seq = ", ".join(str(j) for j in sorted(fib, reverse=True))

print(fib)
print(f"{evsum} (which is {even[0]} + {even[1]} + {even[2]})")
print(f"Reversed: {rev_seq}")