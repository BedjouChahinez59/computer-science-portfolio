contacts = {
 'maria' : '0545659852',
  'amel' : '0654739147',
  'maissa' : '0769254562'
}
nom=input("cherchez un nom")
if nom in contacts: 
 print(f"le resultat : {nom}:{contacts[nom]}")
else:
 print("contact introuvable")
print("\n ajoutez un nouveau contact")
nouveaunom=input("entrez le nom du nouveau contact")
numero=input("entrez le numero de tel")
contacts[nouveaunom]=numero
print(f"contacts {nouveaunom} ajouté avec succes")
 