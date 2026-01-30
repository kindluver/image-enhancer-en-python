"""
Script principal pour l'amélioration d'images
"""
import os
from src.enhancer import ImageEnhancer, BatchEnhancer


def enhance_single_image():
    """Améliore une seule image"""
    print("=== Amélioration d'une image ===\n")
    
    image_path = input("Chemin de l'image: ")
    
    if not os.path.exists(image_path):
        print("Erreur: Image non trouvée!")
        return
    
    enhancer = ImageEnhancer(image_path)
    
    print("\nOptions d'amélioration:")
    print("1. Réduction de bruit")
    print("2. Amélioration du contraste")
    print("3. Augmentation de la netteté")
    print("4. Agrandissement d'image")
    print("5. Ajustement de saturation")
    print("6. Amélioration automatique (combinée)")
    
    choice = input("\nChoisissez une option (1-6): ")
    
    if choice == "1":
        method = input("Méthode (bilateral/gaussian/morphological): ") or "bilateral"
        strength = int(input("Force (1-50): ") or "10")
        enhancer.image = enhancer.reduce_noise(method, strength)
    
    elif choice == "2":
        strength = float(input("Force du contraste (0.5-3.0): ") or "1.5")
        enhancer.image = enhancer.enhance_contrast(strength)
    
    elif choice == "3":
        strength = float(input("Force de l'aiguisage (0.5-2.0): ") or "1.0")
        enhancer.image = enhancer.sharpen(strength)
    
    elif choice == "4":
        scale = int(input("Facteur d'agrandissement (2, 4, etc.): ") or "2")
        method = input("Méthode (bicubic/lanczos): ") or "bicubic"
        enhancer.image = enhancer.upscale(scale, method)
    
    elif choice == "5":
        factor = float(input("Facteur de saturation (0.5-2.0): ") or "1.2")
        enhancer.image = enhancer.adjust_saturation(factor)
    
    elif choice == "6":
        enhancer.image = enhancer.auto_enhance()
    
    else:
        print("Option invalide!")
        return
    
    output_path = input("Chemin de sortie (défaut: output/enhanced.jpg): ") or "output/enhanced.jpg"
    enhancer.save(output_path)
    print("✓ Image améliorée avec succès!")


def enhance_batch():
    """Améliore plusieurs images en batch"""
    print("\n=== Amélioration en batch ===\n")
    
    input_folder = input("Dossier source: ") or "images"
    output_folder = input("Dossier de sortie (défaut: output): ") or "output"
    
    if not os.path.exists(input_folder):
        print("Erreur: Dossier source non trouvé!")
        return
    
    print("\nType d'amélioration:")
    print("1. Automatique (combinée)")
    print("2. Réduction de bruit")
    print("3. Amélioration du contraste")
    print("4. Augmentation de la netteté")
    
    choice = input("\nChoisissez une option (1-4): ")
    
    enhancement_types = {
        "1": "auto",
        "2": "denoise",
        "3": "contrast",
        "4": "sharpen"
    }
    
    enhancement_type = enhancement_types.get(choice, "auto")
    
    batch = BatchEnhancer(input_folder, output_folder)
    batch.process_all(enhancement_type)
    print("✓ Traitement par batch terminé!")


def main():
    """Menu principal"""
    print("\n" + "="*40)
    print("  IMAGE ENHANCER - Amélioration d'images")
    print("="*40 + "\n")
    
    while True:
        print("\nOptions principales:")
        print("1. Améliorer une image")
        print("2. Améliorer plusieurs images (batch)")
        print("3. Quitter")
        
        choice = input("\nChoisissez une option (1-3): ")
        
        if choice == "1":
            enhance_single_image()
        elif choice == "2":
            enhance_batch()
        elif choice == "3":
            print("Au revoir!")
            break
        else:
            print("Option invalide!")


if __name__ == "__main__":
    main()
