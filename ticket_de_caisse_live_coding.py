article= input("veillez saisir un article:")
quantite= int(input("veillez saisir la quantite:"))
prix= float(input("veillez saisir le prix en dh:"))
remise= float(input("doonerla remise:"))
total= quantite*prix
total_apres_remise= total - (total * remise / 100)
montant_remise= total * remise / 100
net_a_payer= total - montant_remise
print(f"article: {article}")
print(f"quantite: {quantite}")
print(f"prix: {prix} dh")
print(f"remise: {remise}")
print(f"total: {total} dh")