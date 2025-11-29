imie = input("Imie: ")
print(f"Witaj: {imie}")
wiek = int(input("Wiek: "))
print(f"Twój wiek to: {wiek}")
nazwisko = input("Nazwisko: ")

inicjaly = imie[0].upper() + nazwisko[0].upper()
print(f"Inicjały: {inicjaly}")

lancuch = str(input("Podaj łańcuch: "))
for i in range(5):
    print(lancuch)

ciag = imie + nazwisko
print(ciag)

dlugosc = int(round(len(ciag)/2, 0))
print(ciag[0:dlugosc])