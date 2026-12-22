'''age=int(input("entrez votre age"))
if age<13:
 print("enfant")
elif age>13:
  print("adolescent")
else
   print("senior")

#operateurs logiques
if age>=18 and age<65
print("adulte")
if age=13 or age<13
print("enfant")
#operateurs trinaires 
# valeur si vrai if condition else valeur si faux
note=14
resultat="admis" if note>=10 else "refusé"
print(resultat)
 resultat="refusé"
print(resultat)'''
taille=int(input("entrez votre taille"))
poids=float(input("entrez votre poids"))
IMC=poids/(taille**2)
IMC=round(IMC,2)
print(IMC)
if IMC<18.5:
 print("insuffisant")
elif IMC>=18.5 and IMC<25:
 print("normal")
elif IMC>25 and IMC<=30:
 print("surpoids")
else:
 print("obése")

 
 