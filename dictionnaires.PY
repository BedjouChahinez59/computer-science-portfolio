etudiant = {
 'nom': 'Alice',
  'age':19,
   'notes':[15,16,17],
   'actif': True
}
print(etudiant)
#accéder aux valeurs
print(etudiant['nom'])
print(etudiant.get('age'))
print(etudiant.get('ville','inconnu'))
#modifier ou ajouter 
etudiant['age']=22
etudiant['ville']='Paris'
print(etudiant)
#supprimer
del etudiant['actif']
etudiant.pop('ville')
print(etudiant)
# parcourir les clés 
for cle in etudiant:
    print(cle)
#parcourir les valeurs
for val in etudiant.values():
    print(val)
#parcourir clés et valeurs 
for cle,val in etudiant.items():
    print(f'{cle}:{val}')
#les ensembles
couleurs ={'rouge','vert','bleu','rouge'}
print(couleurs)
#operations ensemblistes
a={1,2,3,4}
b={3,4,5,6}
print(a|b)
print(a&b)
print(a-b)
print(a^b)
#union {1,2,3,4,5,6}
#intersection {3,4}
#difference {1,2}
#sym.diff :{1,2,5,6}
#supprimer les doublons d une liste
liste=[1,2,2,3,3,3,4]
unique = list(set(liste)) #[1,2,3,4]