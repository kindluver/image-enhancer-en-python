"""
Script de compilation optimisé et léger
"""
import subprocess
import sys
import os

print("=" * 70)
print("  COMPILATION OPTIMISÉE - Image Enhancer")
print("=" * 70)

# Commande PyInstaller optimisée
cmd = [
    "pyinstaller",
    "--onefile",
    "--windowed",
    "--add-data", "src;src",
    "--hidden-import=cv2",
    "--hidden-import=numpy", 
    "--hidden-import=scipy",
    "--hidden-import=PIL",
    "--collect-all=matplotlib",
    "--name=ImageEnhancer",
    "--distpath=dist",
    "--workpath=build",
    "-y",
    "--optimize=2",
    "gui_launcher.py"
]

print(f"\nDémarrage de la compilation...\n")
print(f"Cela peut prendre 5-10 minutes selon votre PC...")
print(f"Espace requis: ~300-500 MB\n")

# Lancer la compilation
try:
    result = subprocess.run(cmd, cwd=os.getcwd())
    
    if result.returncode == 0:
        print("\n" + "=" * 70)
        print("  ✓ COMPILATION RÉUSSIE!")
        print("=" * 70)
        print(f"\nL'executable se trouve à:")
        print(f"  → dist/ImageEnhancer.exe")
        print(f"\nPour lancer l'application:")
        print(f"  1. Double-cliquez sur dist/ImageEnhancer.exe")
        print(f"  2. Ou exécutez: dist\\ImageEnhancer.exe")
        print(f"\nLe premier lancement peut être plus lent (décompression)")
        print("=" * 70)
    else:
        print(f"\n✗ Erreur lors de la compilation (code: {result.returncode})")
        
except Exception as e:
    print(f"✗ Erreur: {e}")
    sys.exit(1)
