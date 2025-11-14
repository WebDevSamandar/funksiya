n = int(input("N = ")) 
sonlar = []

for i in range(n):
    son = int(input(f"{i+1}-sonni kiriting: "))
    sonlar.append(son)

natija = [x for x in sonlar if sonlar.count(x) > 1]

print("Natija:", natija)
