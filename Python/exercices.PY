def categories(n):
    if n>=16:
     return"excelllent"
    elif n<16 and n>=12:
       return "bien"
    elif n<12 and n>=10:
     return 'passable'
    else:
      return "insuffisant"
etudiant = {}
while True:
  nom=input("entrez le nom de l'etudiant(ou tapez fin pour arreter) ")
  if nom.lower()=='fin':
    break
  note = float(input(f'entrez la note de cet etudiant {nom}'))
  etudiant[nom] = note
if etudiant:
  for nom,note in etudiant.items:
    cat= categories(note)
    print(f'{nom}:{note} donc{cat}')
  notes=list[etudiant.values()]
  moydeclasse=sum(notes)/len(notes )
  meilleur_etu=max(etudiant,key=etudiant.get)
  meilleure_note=etudiant[meilleur_etu]
  print(f"moyenne de la classe :{moydeclasse:.1f}|meilleure note {meilleure_note} {meilleur_etu}")
else: 
 print('ça n existe pas')  

