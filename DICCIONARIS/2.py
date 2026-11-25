cotxe = {"marca": "Seat", "model": "Ibiza", "any": 2019}

cotxe["color"] = "vermell"
cotxe["any"] = 2020

model = cotxe.pop("model")

print(model)
print(cotxe)