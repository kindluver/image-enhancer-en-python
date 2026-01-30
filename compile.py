"""
Script de compilation PyInstaller pour Image Enhancer
"""
import os
import PyInstaller.__main__

# Configuration
APP_NAME = "ImageEnhancer"
MAIN_FILE = "gui_launcher.py"
ICON_PATH = None  # À ajouter si vous avez une icône

# Construire les paramètres
params = [
    MAIN_FILE,
    f'--name={APP_NAME}',
    '--onefile',  # Créer un executable monolithique
    '--windowed',  # Sans console
    '--add-data=src:src',  # Inclure le dossier src
    '--hidden-import=cv2',
    '--hidden-import=numpy',
    '--hidden-import=scipy',
    '--hidden-import=PIL',
    '--hidden-import=matplotlib',
    '--distpath=dist',
    '--workpath=build',
    '-y',  # Overwrite sans demander
]

# Ajouter l'icône si elle existe
if ICON_PATH and os.path.exists(ICON_PATH):
    params.append(f'--icon={ICON_PATH}')

print("=" * 60)
print("  Compilation Image Enhancer en Executable Windows")
print("=" * 60)
print(f"\nApplication: {APP_NAME}")
print(f"Fichier principal: {MAIN_FILE}")
print("\nDémarrage de la compilation...\n")

# Lancer PyInstaller
PyInstaller.__main__.run(params)

print("\n" + "=" * 60)
print("  ✓ Compilation terminée avec succès!")
print("=" * 60)
print(f"\nL'executable se trouve dans: dist/{APP_NAME}.exe")
print("\nUtilisation:")
print(f"  Double-cliquez sur dist/{APP_NAME}.exe pour lancer l'application")
print("\nNote: Le premier lancement peut être plus lent (décompression des fichiers)")
