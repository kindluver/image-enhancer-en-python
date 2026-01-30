# Image Enhancer - Amélioration d'images Python

Un outil complet pour améliorer la qualité des images avec différents filtres et techniques de traitement.

## Fonctionnalités

### 1. **Réduction de bruit**
   - Filtre bilatéral (préserve les bords)
   - Filtre gaussien
   - Opérations morphologiques

### 2. **Amélioration du contraste**
   - CLAHE (Contrast Limited Adaptive Histogram Equalization)
   - Traitement dans l'espace LAB

### 3. **Augmentation de la netteté**
   - Filtre d'aiguisage personnalisable
   - Préservation des détails

### 4. **Agrandissement d'images**
   - Interpolation bicubique
   - Interpolation Lanczos
   - Super-résolution (optionnel)

### 5. **Ajustement de saturation**
   - Modification de la saturation des couleurs
   - Travail dans l'espace HSV

### 6. **Amélioration automatique**
   - Combinaison de toutes les techniques
   - Résultats optimisés automatiquement

## Installation

### Prérequis
- Python 3.8+
- pip

### Étapes

1. **Cloner ou télécharger le projet**
```bash
cd "image enhancer en python"
```

2. **Créer un environnement virtuel** (recommandé)
```bash
python -m venv venv
venv\Scripts\activate  # Windows
# ou
source venv/bin/activate  # Linux/Mac
```

3. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

## Usage

### Interface interactive

Exécutez simplement:
```bash
python main.py
```

Le menu vous permettra de:
1. Améliorer une image unique
2. Traiter plusieurs images en batch
3. Choisir le type d'amélioration

### Utilisation programmatique

```python
from src.enhancer import ImageEnhancer

# Charger une image
enhancer = ImageEnhancer("images/photo.jpg")

# Réduire le bruit
enhancer.image = enhancer.reduce_noise(method='bilateral', strength=10)

# Améliorer le contraste
enhancer.image = enhancer.enhance_contrast(strength=1.5)

# Augmenter la netteté
enhancer.image = enhancer.sharpen(strength=1.0)

# Sauvegarder
enhancer.save("output/enhanced.jpg")
```

### Traitement par batch

```python
from src.enhancer import BatchEnhancer

batch = BatchEnhancer("images", "output")
batch.process_all(enhancement_type='auto')
```

## Paramètres

### reduce_noise()
- **method**: `'bilateral'`, `'gaussian'`, ou `'morphological'`
- **strength**: 1-50 (plus élevé = plus fort)

### enhance_contrast()
- **strength**: 0.5-3.0 (1.5 recommandé)

### sharpen()
- **strength**: 0.5-2.0 (1.0 recommandé)

### upscale()
- **scale**: 2, 4, 8, etc.
- **method**: `'bicubic'`, `'lanczos'`

### adjust_saturation()
- **factor**: 0.5-2.0 (1.0 = aucun changement)

## Structure du projet

```
image enhancer en python/
├── src/
│   └── enhancer.py          # Module principal
├── images/                   # Dossier pour les images source
├── output/                   # Dossier pour les images traitées
├── main.py                   # Script interactif
├── example.py                # Exemples d'utilisation
├── requirements.txt          # Dépendances
└── README.md                 # Cette documentation
```

## Exemples

Consultez [example.py](example.py) pour 9 exemples complets:

1. Amélioration basique
2. Amélioration du contraste
3. Aiguisage
4. Agrandissement
5. Ajustement de saturation
6. Amélioration automatique
7. Chaînage d'opérations
8. Traitement par batch
9. Comparaison avant/après

## Dépendances

- **Pillow**: Manipulation d'images
- **OpenCV**: Traitement d'images avancé
- **NumPy**: Opérations numériques
- **SciPy**: Filtres scientifiques
- **scikit-image**: Traitement d'images
- **Matplotlib**: Visualisation

## Performance

Les images sont traitées en temps réel. Pour des images très grandes:
- Réduisez la résolution d'entrée
- Utilisez des kernels plus petits
- Limitez le nombre d'opérations en chaîne

## Conseils

✓ Commencez par l'amélioration automatique
✓ Ajustez les paramètres selon le résultat
✓ Sauvegardez les étapes intermédiaires
✓ Testez sur une image avant le batch

## Limitations

- Super-résolution nécessite des modèles pré-entraînés
- Les formats supportés: JPG, PNG, BMP, TIFF
- La qualité dépend de la qualité initiale

## Améliorations futures

- [ ] Interface graphique (GUI)
- [ ] Support GPU (CUDA)
- [ ] Modèles de deep learning
- [ ] Restauration de photos anciennes
- [ ] Suppression de fond
- [ ] Amélioration de faible lumière

## Licence

MIT - Libre d'utilisation

## Support

Pour des questions ou des problèmes, consultez la documentation ou les exemples.
