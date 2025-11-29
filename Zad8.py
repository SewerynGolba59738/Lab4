stopnie = (
 "Szeregowy",
 "Kapral",
 "Sierżant",
 "Porucznik",
 "Kapitan",
 "Major",
 "Pułkownik",
)
dlugosc = len(stopnie)
print("Ilość stopni:",dlugosc )

Major_index = stopnie.index('Major')
print("Indeks Majora: ",Major_index)

Pułkownik_występowanie = "Pułkownik" in stopnie
print(Pułkownik_występowanie)