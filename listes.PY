#cree une liste
notes=[15,18,12,9,20]
vide=[]
mixte=[1,'deux',3,0,True]
#accées pas index(commence à 0)
print(notes[0]) #15( afficher le premier element)
print(notes[-1]) #20 (dernier element)
print(notes[1:3]) #[18,20](afficher le 2 et 4 eme element)
print(notes[:3]) #[15,18,12](afficher les elements avant le 4eme)
print(notes[2:]) #[12,9,20](afficher a partir du deuxieme element)
print(len(notes)) #5 length
'''fonctions
append(x) #ajouter à la fin
insert(i,x) #inserer x à la position i
remove(x) # sup la premiere occurence
pop(i) #sup et retourner i
sort() #trier la liste
reverse() #inverser la liste 
count(x) #compter les occurrences
index(x)  #trouver lindex 
clear() #vider la liste
'''
notes=[12,18,15,8,20]
#ajout:sauvgarde avec .copy()
notes_depart=notes.copy()
print(notes_depart)
#notes-depart contient maintenant :[12,18,15,8,20]
#1 ajoutes 14 à la fin
notes.append(14)
print(notes)
#2 inserer 20 au debut 
notes.insert(0,20)
print(notes) 
#3 compter le nbr de 15
nb15=notes.count(15)
print(f"nbr de 15:{nb15}")
#4 trouver l index de la note 8
position_8=notes.index(8)
print(f"la note 8 est à l index:{position_8}")
#5 sup la premiere occurence de 8
notes.remove(8)
print(notes)
#6retirer et recuperer la dernier note (14)
derniere_note=notes.pop() 
print(f" note retiree:{derniere_note}")
#7 trier la liste (ordre croissant)
notes.sort()
print(f"notes triées :{notes}")
#8 inverser la liste (ordre decroissant)
notes.reverse()
print(f"notes par ordre decroissant :{ notes}")
#affichage de la sauvgarde 
print(f"notes dorigine (inchangées) :{notes_depart}")
#syntaxe :[expression for element in iterable if condition]
#carrés de 1 à 10
T=[x**2 for x in range (1,11)]
print(T)
#[1,4,9,16,25,16,25,36,49,64,81,100]
#nbr paires de 0 à20
P=[x for x in range (21)if x%2==0]
print(P)
#[0,2,4,6,8,10,12,18,20]