# Rental Property Management - Module Odoo

## 📚 Contexte Académique

**Cours :** PRODUITS LOGICIELS DE GESTION INTÉGRÉS  
**Laboratoire :** Module Sales Odoo  
**Exercice :** Partie 5 : Création d'un Addon - Extension du Modèle  
**Formation :** Bachelier informatique 2ème année  

---

## 📋 Description

Ce module Odoo étend le modèle `product.template` pour ajouter des fonctionnalités de gestion de propriétés locatives. Il permet d'enrichir les fiches produits avec des informations spécifiques aux biens immobiliers destinés à la location (maisons, appartements, etc.).

---

## 🎯 Objectifs Pédagogiques

- Comprendre la structure d'un module Odoo
- Maîtriser l'héritage de modèles existants (`_inherit`)
- Créer des vues XML pour étendre l'interface utilisateur
- Gérer les dépendances entre modules

---

## 🏗️ Structure du Module

```
rental_property/
├── __init__.py                      # Import du dossier models
├── __manifest__.py                  # Configuration et métadonnées du module
├── models/
│   ├── __init__.py                  # Import des modèles Python
│   └── rental_property.py           # Extension du modèle product.template
└── views/
    └── rental_property_views.xml    # Interface utilisateur (formulaire)
```

---

## ⚙️ Fonctionnalités Implémentées

### 1. Détails de la Propriété
- Capacité d'accueil
- Nombre de lits
- Nombre de chambres
- Nombre de salles de bain

### 2. Adresse
- Rue
- Numéro de rue
- Ville
- Code postal

### 3. Équipements
- Climatisation
- Terrasse
- Jardin
- Piscine
- Jacuzzi
- Borne de recharge électrique
- Cheminée intérieure
- Cheminée extérieure
- Espace de travail
- Salle de fitness

### 4. Accessibilité
- Barres d'appui WC
- Barres d'appui douche
- Douche sans marche
- Chaise de douche
- Chambre sans marche
- Larges portes
- Accessible en fauteuil roulant

---

## 🔧 Installation

### Prérequis
- Odoo
- Module `product` installé (dépendance)

### Étapes d'installation

1. **Copier le module** dans le dossier `addons` d'Odoo :
   ```
   /chemin/vers/odoo/addons/rental_property/
   ```

2. **Redémarrer le serveur Odoo**

3. **Activer le mode développeur** :
   - Paramètres → Activer le mode développeur

4. **Mettre à jour la liste des applications** :
   - Apps → Mettre à jour la liste des applications

5. **Installer le module** :
   - Rechercher "Rental Property Management"
   - Cliquer sur "Installer"

---

## 📖 Utilisation

Après installation, un nouvel onglet **"Rental Property"** apparaît dans le formulaire des produits :

1. Aller dans **Ventes → Produits → Produits**
2. Créer ou modifier un produit
3. Accéder à l'onglet **"Rental Property"**
4. Remplir les informations spécifiques à la propriété locative

---

## 🔑 Concepts Odoo Appliqués

### Héritage de Modèle (`_inherit`)
```python
class RentalProperty(models.Model):
    _inherit = 'product.template'
```
Permet d'ajouter des champs à un modèle existant sans le modifier directement.

### Types de Champs Utilisés
- `fields.Integer()` : Valeurs numériques entières
- `fields.Char()` : Texte court
- `fields.Boolean()` : Cases à cocher (Oui/Non)

### Extension de Vue XML
```xml
<field name="inherit_id" ref="product.product_template_form_view"/>
```
Ajoute un nouvel onglet dans le formulaire produit existant.

---

## 📝 Fichiers Principaux

### `__manifest__.py`
Définit les métadonnées du module :
- Nom et version
- Dépendances (`base`, `product`)
- Fichiers de données (vues XML)

### `models/rental_property.py`
Contient la logique métier :
- Définition des nouveaux champs
- Extension du modèle `product.template`

### `views/rental_property_views.xml`
Définit l'interface utilisateur :
- Création d'un nouvel onglet dans le formulaire produit
- Organisation des champs en groupes thématiques

