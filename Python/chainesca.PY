#declaration d une variable contenant une chaine de caractere 
s='python'
#len(s): renvoie la lo,gueur de la chaine
print(len(s))
#resultat:6
#s[0]:accede au premier caractère 
print(s[0])
#s[-1]:accède au dernier caractère 
print(s[-1])
#s[1:4]extrait une tranche entre les deux indices 
print(s[1:4])
#s*3:repeter la chaine trois fois 
print(s*6)
#s+'3.11' : assemble deux chaines de caractere 
print(s+'miam')
#'p' in s :verifie si la lettre est dans la chaine
print('n' in s)
#s.startswithe('py'):verifie si la chaine commence avec ces lettres
print(s.startswith('py'))
#s.endswith('on'):verifie si la chaine termine avec ces lettres
print(s.endswith('on')) 
#declaration de la variable 'texte'avec des espaces
texte='   bonjour chahinez  '
#texte strip():supprime les espace inutiles
print(texte.strip())
#texte.lower():convertit lensemble de chaine en miniscule
print(texte.lower())
#texte.lower():convertit lensemble de chaine en majuscule
print(texte.upper())
#texte.split:decoupe la chaine de caracteres en mots
print(texte.split())
#texte.count:compte le nbr des occurences des caracteres 
print(texte.count('o'))
#texte.find('monde'):renvois l index de la premiere occurence
print(texte.find('bonjour'))
#methode 1
nom,age,note='Alice',21,15.75
print(f'nom:{nom},age: {age},note:{note:.2f}')
#methode 2: accolades vides
print('nom: {}, age: {}'.format(nom,age))
#methode 3:c
print('nom: %s,age: %d'%(nom,age))
#alligner sous forme de colonnes 
print(f'{nom:<10} | {age:>5} | {note:8.2}')

