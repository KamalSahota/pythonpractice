favs=[7,29,30,50,96]
print(favs)
print(favs[2])
favs.append(25)
favs.remove(7)
print(favs)

for nums in favs:
    if(nums%2==0):
        print(nums)

print(len(favs))
print(sum(favs))
print(min(favs))
print(max(favs))
favs.sort()
print(favs)
favs.reverse()
print(favs)