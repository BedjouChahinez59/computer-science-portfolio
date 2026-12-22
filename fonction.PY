# def une fct
def bonjour():
    print('bonjour!')
#appeler une fct
bonjour()
# fct avec parametres
def saluer(prénom,titre ='M.'):
    print(f'bonjour {titre} {prénom}')
saluer('chahinez', 'Mme')
saluer('fiona')
# valeur de retour return 
def addition (a,b):
    return a+b
resultat=addition (5,30)
print(resultat)
def min_max(liste):
    return min(liste),max(liste)
minimum,maximum=min_max([3,1,4,5])
print(f'min:{minimum}, max: {maximum}')
#variables globales
x=10
def ma_fonction():
    y=20
    print(x)
    print(y)
ma_fonction()
# fonction lambda
#syntaxe lambda parametres :expression
double = lambda x:x*2
print(double(5))
#*args - nombre variable darguments (pour les listes)
def somme(*nombres):
    return sum(nombres)
print(somme(1,2,3))
print(somme(1,2,3,4,5))