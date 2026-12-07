# Qui fait quoi

## Kepler (Stripe + Cloudflare) — hors Etsy
1. Créer un lien de paiement Stripe « Pack Ramadan FR » et un « Ramadan Pack EN » (5,90 € suggéré) — chaque lien livre le PDF correspondant.
2. Ajouter une page de vente sur Cloudflare avec les liens, ou mettre à jour la page `novarys-mima`.
3. Y héberger les deux PDF (`ramadan-pack-fr.pdf`, `ramadan-pack-en.pdf`) pour la livraison après achat.
Vente directe = pas de commission Etsy (≈ 22 % sur 5,90 €), mais aucun trafic Etsy : c'est le canal « audience propre ».

## Lhassan (la seule chose)
Publier **dans sa boutique Etsy existante** : créer 2 annonces numériques (FR + EN) en collant les textes de `etsy-listing-FR.md` / `etsy-listing-EN.md`, joindre le PDF correspondant et les 5 images. (Signature, paiement, identité = Lhassan.)

## Avant publication — point d'attention
- Le contenu est **original** (recettes rédigées pour ce pack, motifs générés par code), pas la reprise des 52 pages de « Recettes de Mima » : ces PDF n'ont pas été retrouvés dans les dépôts accessibles. Pour intégrer les recettes de Mima, fournir le fichier ; `build_pack.py` se complète facilement.
- Étsy exige de déclarer son contenu : indiquer dans l'annonce que la création est de la boutique, sans IA générative d'images (les motifs sont tracés par code).
- Aucune date de Ramadan figée dans le PDF (réutilisable chaque année).
