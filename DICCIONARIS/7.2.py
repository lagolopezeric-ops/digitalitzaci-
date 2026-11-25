stock1 = {"pa": 10, "llet": 5}
stock2 = {"formatge": 3, "pa": 4}

stock3 = {}

for producte in stock1:
    stock3[producte] = stock1[producte]

for producte in stock2:
    stock3[producte] = stock3.get(producte, 0) + stock2[producte]

print(stock3)