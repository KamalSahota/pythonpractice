Creates a list of squares from 1 to 10

Filters only the odd numbers from your favs list

square=[x*x for x in range(1,11)]
print(square)

odd=[x for x in square if(x%2==1)]
print(odd)