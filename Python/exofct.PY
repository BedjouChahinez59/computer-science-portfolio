def addition(a,b):
    return a+b 

def soustraction(a,b):
    return a-b

def multiplication(a,b):
    return a*b

def division(a,b):
    if b==0 :
      print('erreur')
    else :
      return a/b
    
def menu():
   print("1 addition")
   print("2 soustraction")
   print("3 multplication")
   print("4 division")
   operation = input ('choisissez une operation')
   if operation in ['1','2','3','4']:
      p=float(input('entrez la premiere valeur'))
      c=float(input("entrez la deuxieme val"))
      if operation == '1':
         resultat= addition(p,c)
         print(f"le resultat est :{resultat}")
      elif operation == '2':
         resultat = soustraction(p,c)
         print(f"le resultat est :{resultat}")
      elif operation == '3':
         resultat = multiplication(p,c)
         print(f"le resultat est :{resultat}")
      elif operation == '4' :
         resultat= division(p,c)
         print(f"le resultat est :{resultat}")
      else:
         print("invalable")
menu()

          
    
