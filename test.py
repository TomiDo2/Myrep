# def linear_search(num, target):
#     for i in range(len(num)):
#         if num[i] == target:
#             return i

# print(linear_search([3,2,5,1,9,6,4], 4))


seed = id(object()) & 0xffffffff
def irand():
  global seed
  seed ^= (seed<<13)&0xffffffff
  seed ^= (seed>>17)
  seed ^= (seed<<5)&0xffffffff
  return float(seed)/(0xffffffff)
# print(irand())
# print(irand())
# print(irand())


# Write a fn to shuffle a list of items
# eg

items = [((n%7)+1, ['B', 'O', '+', '*','T'][n%5]) for n in range(20)]
# print(items)
def shuffle():
  for i in range(len(items)):
    j = int(irand()*len(items))
    items[i], items[j] = items[j], items[i]
  # return items
  t = int(len(items)/2)
  pcards = items[:t]
  market = items[t:]
  p = int(len(pcards)/2)
  p1 = pcards[:p]
  p2 = pcards[p:]
  return p1, p2
print(shuffle())

# items = 11
# t = int((items)/2)