matn = input("Matn kiriting: ")

natija = {}

for belgi in matn:
    natija[belgi] = natija.get(belgi, 0) + 1

print(natija)