# Guide d'Installation et d'Utilisation - Image Enhancer

## 📥 Installation de l'Application

### Première utilisation (de l'exécutable)

1. **Téléchargez** le fichier `ImageEnhancer.exe` du dossier `dist/`
2. **Double-cliquez** sur `ImageEnhancer.exe`
3. **C'est tout!** L'application se lance directement

### Configuration système requise

- **OS**: Windows 7, 8, 10, 11 (64-bit)
- **Disque dur**: ~500 MB d'espace libre
- **RAM**: 4 GB minimum (8 GB recommandé)
- **GPU**: Optionnel (améliore les performances)

## 🎯 Comment utiliser Image Enhancer

### Interface principale

L'application s'ouvre avec 5 panneaux:

1. **Image originale** (Gauche): Votre image source
2. **Image améliorée** (Droite): Prévisualisation en temps réel
3. **Barre d'outils** (Haut): Ouvrir, Sauvegarder, Réinitialiser, Comparer
4. **Contrôles** (Bas): 40+ outils professionnels
5. **Info fichier** (Haut-droit): Résolution et taille

### Workflow typique

#### Étape 1: Ouvrir une image
```
1. Cliquez sur "📂 Ouvrir Image"
2. Sélectionnez votre fichier (JPG, PNG, BMP, TIFF)
3. L'image s'affiche dans les deux panneaux
```

#### Étape 2: Choisir l'amélioration
```
Vous avez plusieurs options:
A) Amélioration rapide: Cliquez "⚡ Automatique"
B) Amélioration personnalisée: Utilisez les contrôles
C) Chaînage d'opérations: Appliquez plusieurs filtres
```

#### Étape 3: Ajuster les paramètres
```
Chaque outil a des curseurs (sliders) et des options:
- Glissez pour ajuster la force
- Cliquez "Appliquer" pour voir le résultat
- Utilisez "↻ Réinitialiser" pour recommencer
```

#### Étape 4: Sauvegarder
```
1. Quand le résultat vous plaît, cliquez "💾 Sauvegarder"
2. Choisissez un nom et un dossier
3. Sélectionnez le format (JPG, PNG)
4. C'est sauvegardé!
```

## 🎨 Guide des outils (42 fonctionnalités)

### 🔧 Contrôles Basiques
**Réduction de bruit**
- Méthodes: bilateral (meilleur), gaussian, morphological
- Force: 1-50 (10 recommandé)
- Utilité: Nettoyer les photos sombres ou en faible lumière

**Amélioration du contraste**
- Force: 0.5-3.0 (1.5 par défaut)
- Utilité: Augmenter la profondeur et la dimension

**Augmentation de la netteté**
- Force: 0.5-2.0 (1.0 recommandé)
- Utilité: Rendre les détails plus clairs

**Saturation des couleurs**
- Facteur: 0.5-2.0 (1.2 par défaut)
- Utilité: Rendre les couleurs plus vivantes ou pastel

**Agrandissement (Upscaling)**
- Facteur: 2x, 3x, 4x
- Méthode: Lanczos (meilleure) ou Bicubic
- Utilité: Augmenter la résolution de petites images

### 🎬 Arrière-Plan & Flou
**Flouter l'arrière-plan**
- Force: 1-50
- Utilité: Effet "portrait" avec sujet net et fond flou

**Flou sélectif (Portrait)**
- Adapté pour les photos de visages
- Crée un effet Bokeh naturel

**Flou personnalisé**
- Gaussien: Normal, naturel
- Motion: Effet de mouvement
- Zoom: Zoom radial (vu d'un point)
- Box: Flou uniforme

**Suppression d'objet** ⭐ (Bientôt)
- Marquez l'objet à supprimer
- L'IA le retire automatiquement

### 🎨 Couleur & Balance
**Équilibre blanc automatique**
- Corrige les couleurs si photo prise sous mauvaise lumière
- Idéal après flash ou lumière artificielle

**Température des couleurs**
- Plus chaud: Ton orange/jaune (photos cozy)
- Plus froid: Ton bleu (photos plus froides)
- Force: -50 à +50

**Vibrance**
- Augmente saturation sélective
- N'affecte que les couleurs peu saturées
- Naturel et professionnel

### 📊 Tonalité & Exposition
**Ombres et hautes lumières**
- Ombres (+): Éclaircit les zones sombres
- Lumières (-): Assombrit les zones claires
- Récupère les détails perdus

**Clarté**
- Force: 0-100
- Augmente le contraste local
- Rend l'image plus percutante

**Exposition (Stops EV)**
- -2 à +2 stops
- 1 stop = 2x de luminosité
- Ajuste la luminosité globale

### ✨ Effets Stylistiques
**Vignettage**
- Assombrit les bords
- Attire l'attention vers le centre

**Grain film**
- Ajoute une texture cinématographique
- Retro/vintage

**Courbe S**
- Augmente le contraste cinématographique
- Rend les images plus dramatiques

### 🔧 Nettoyage & Retouche
**Suppression yeux rouges**
- Automatique
- Idéal pour flash direct

**Augmentation de texture**
- Renforce les détails fins
- Fait ressortir les éléments

**Suppression de poussière**
- Nettoie les petites imperfections
- Parfait pour photos anciennes

**Correction aberration chromatique**
- Corrige les décalages RGB
- Résout les halos de couleur

## 💡 Conseils Pro

### Pour différents types de photos

**Portrait**
1. Réduction de bruit: Force 15-20
2. Équilibre blanc automatique
3. Vibrance: 20-40
4. Clarté: 30-50
5. Flou sélectif arrière-plan

**Paysage**
1. Amélioration automatique
2. Saturation: 1.2-1.4
3. Clarté: 40-60
4. Ombres: +10 à +20

**Photo faible lumière**
1. Exposition: +0.5 à +1.0
2. Débruitage: 20-30
3. Ombres: +30
4. Clarté: 20-30

**Photo ancienne/sepia**
1. Débruitage: 30-50
2. Restauration contraste
3. Température: Plus chaud
4. Grain: 10-20
5. Vignette: 20-30

### Bonnes pratiques

✅ **À faire**:
- Commencez par "Automatique"
- Ajustez progressivement
- Testez avec "Comparer" avant/après
- Sauvegardez en PNG pour lossless
- Travaillez en copie

❌ **À éviter**:
- Trop de bruit (débruitage > 40)
- Saturation extrême (> 2.0)
- Aiguisage excessif
- Trop de flou à la fois
- Comprimer en JPG 100 fois

## 🚀 Astuces avancées

### Chaîner les opérations

Pour un meilleur résultat, appliquez plusieurs filtres dans cet ordre:
```
1. Réduction de bruit
2. Équilibre blanc
3. Amélioration contraste
4. Augmentation netteté
5. Saturation/Vibrance
6. Clarté
7. Exposition (si nécessaire)
```

### Avant/Après

Utilisez la fenêtre "Comparer" pour voir:
- La différence en temps réel
- L'impact de chaque changement
- La qualité finale

### Batch processing

Pour traiter plusieurs images:
1. Lancez `main.py` (version CLI)
2. Sélectionnez "Améliorer plusieurs images"
3. Choisissez le dossier source
4. Laissez faire!

## 📞 Dépannage

### L'application ne démarre pas
- Vérifiez l'espace disque (500 MB minimum)
- Relancez Windows (cache)
- Réinstallez l'exécutable

### Les images sont flues
- Réduisez la force de débruitage
- Utilisez "Lanczos" pour upscale

### La compilation était très lente
- C'est normal! PyInstaller crée un executabl e autonome
- Première utilisation peut être plus lente
- Cache files après premiers lancements

### Erreur "module cv2"
- Attendez que le démarrage se termine
- Redémarrez l'application
- L'extraction des fichiers prend du temps

## 📊 Performance

**Temps de traitement** (image 1920x1080):
- Débruitage: 1-2 secondes
- Amélioration automatique: 3-5 secondes
- Upscaling 2x: 2-3 secondes

Pour images plus grandes:
- Utilisez moins de filtres
- Réduisez d'abord la taille
- Upscale après

## 📁 Fichiers

Après compilation, vous avez:
```
dist/
  ├── ImageEnhancer.exe      (L'application!)
  └── _internal/             (Fichiers système)
```

## 🎓 Ressources

Pour apprendre plus:
- Consultez README.md pour infos techniques
- Essayez les 9 exemples dans `example.py`
- Explorez les paramètres!

---

**Bon retouche photographique! 📸✨**

Faites belle chose avec Image Enhancer!
