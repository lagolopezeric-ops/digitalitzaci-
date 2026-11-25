d = {"a": 1, "b": 2, "c": 1}
invertit = {}

for clau in d:
    valor = d[clau]
    if valor not in invertit:
        invertit[valor] = []
    invertit[valor] = invertit[valor] + [clau]

print(invertit)