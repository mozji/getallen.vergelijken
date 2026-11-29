print ("=" * 65)
print (" Getallen vergelijken - Testprogramma")
print ("=" * 65)

testgevallen = [
    (5,5, True,  "Twee gelijke positieve getallen"),
    (3,7, False, "Twee verschillende positieve getallen"),
    (0,0, True, "Twee gelijke nulwaarden"),
    (-5, -5, True, "Twee gelijke negatieve getallen"),
    (-3, 3, False, "Een negatief en een positief getal"),
    (2.5, 2.5, True, "Twee gelijke decimale getallen"),
    (1.5, 2.5, False, "Twee verschillende decimale getallen"),
    (100, 100, True, "Twee gelijke grote getallen"),
    (0, 5, False, "Een nul en een positief getal"),
    (-10, -20, False, "Twee verschillende negatieve getallen")
]

print(
    f"{'Invoer' :<12}"
    f"{'Verwachting' :<16}"
    f"{'Uitvoer' :<12}"
    f"{'Resultaat' :<12}"
    f"Opmerkingen"
)

print("-" * 85)

geslaagd = 0
mislukt = 0

for getal1, getal2, verwachting, opmerking in testgevallen:
    uitvoer = (getal1 == getal2)

    if uitvoer == verwachting:
        resultaat = "Geslaagd"
        geslaagd += 1
    else:
        resultaat = "Mislukt"
        mislukt += 1

    invoer = f"{getal1}, {getal2}"

    print (
        f"{invoer :<12}"
        f"{str(verwachting) :<16}"
        f"{str(uitvoer) :<12}"
        f"{resultaat :<12}"
        f"{opmerking}"
    )

print("-" * 85)

print("TESTRESULTATEN")
print(f"Aantal tests: {len(testgevallen)}")
print(f"Geslaagd: {geslaagd}")
print(f"Mislukt: {mislukt}")

print ("=" * 65)
