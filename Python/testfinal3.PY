panier=[('pain',1.20),('lait',0.95),('beurre',2.50),('café',4.80),('pommes',30.10)]
montant=sum(prix for nom, prix in panier)
print(f"le prix total du panier:{montant}")
plus_cher=max(panier)
print(f"l element le plus cher est:{plus_cher}")
articles=[nom for nom ,prix in panier if prix>2]
print(f"les articles qui coutent plus de 2€{articles}")
prix_moy=montant/len(panier)
print(f"le prix moyen est:{prix_moy}")
inf=sum(1 for nom,prix in panier if prix< prix_moy)
print(f"le nbr des articles dont leurs prixinférieurs au prix moyen est:{inf}")