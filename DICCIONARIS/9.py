notes = {
    "Anna": [8, 9, 7],
    "Pau": [5, 6, 6]
}

mitjanes = {}

for alumne in notes:
    mitjana = round(sum(notes[alumne]) / len(notes[alumne]), 2)
    mitjanes[alumne] = mitjana
    print(alumne, "→", mitjana)

millor = "Anna"

for alumne in mitjanes:
    if mitjanes[alumne] > mitjanes[millor]:
        millor = alumne

print("Millor mitjana:", millor)