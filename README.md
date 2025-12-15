
```
  ___ ____   ___  ____  
 |_ _|  _ \ / _ \|  _ \ 
  | || | | | | | | |_) |
  | || |_| | |_| |  _ < 
 |___|____/ \___/|_| \_\
```

# Laboratoire de démonstration IDOR

![](readme_docs/af05326b.png)

## Lancement

docker compoise up -d

## Démonstration de l’IDOR  

http://localhost:5000

Connexion en tant que Sophie Durand (/login avec durand/qwerty456) :

Accès au dashboard : /dashboard/durand
Lien vers son billet : /ticket/2 (Pass VIP).


Exploitation de la faille :
Modifier l’URL pour accéder au billet de Luc Martin : /ticket/1
Résultat : Sophie voit le billet de Luc, alors qu’elle ne devrait pas y avoir accès.


Autres tests :
Essayer /ticket/3 ou /ticket/4 pour accéder aux billets de Thomas ou Camille.


## Points clés à enseigner

IDOR : Une faille due à l’absence de contrôle d’accès côté serveur.
Impact : Accès non autorisé aux données personnelles (noms, types de pass, etc.).
Solution : Toujours vérifier que l’utilisateur connecté est bien le propriétaire du billet.

