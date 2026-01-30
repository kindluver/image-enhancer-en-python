"""
Exemples d'utilisation du module d'amélioration d'images
"""
from src.enhancer import ImageEnhancer, BatchEnhancer


def example_1_basic_enhancement():
    """Exemple 1: Amélioration basique"""
    print("Exemple 1: Amélioration basique")
    
    enhancer = ImageEnhancer("images/photo.jpg")
    
    # Réduction du bruit
    enhancer.image = enhancer.reduce_noise(method='bilateral', strength=10)
    enhancer.save("output/example1_denoise.jpg")


def example_2_contrast_enhancement():
    """Exemple 2: Amélioration du contraste"""
    print("Exemple 2: Amélioration du contraste")
    
    enhancer = ImageEnhancer("images/photo.jpg")
    
    # Amélioration du contraste
    enhancer.image = enhancer.enhance_contrast(strength=2.0)
    enhancer.save("output/example2_contrast.jpg")


def example_3_sharpening():
    """Exemple 3: Aiguisage"""
    print("Exemple 3: Aiguisage")
    
    enhancer = ImageEnhancer("images/photo.jpg")
    
    # Aiguisage
    enhancer.image = enhancer.sharpen(strength=1.5)
    enhancer.save("output/example3_sharp.jpg")


def example_4_upscaling():
    """Exemple 4: Agrandissement"""
    print("Exemple 4: Agrandissement")
    
    enhancer = ImageEnhancer("images/photo.jpg")
    
    # Agrandissement 2x
    enhancer.image = enhancer.upscale(scale=2, method='lanczos')
    enhancer.save("output/example4_upscale.jpg")


def example_5_saturation():
    """Exemple 5: Ajustement de saturation"""
    print("Exemple 5: Ajustement de saturation")
    
    enhancer = ImageEnhancer("images/photo.jpg")
    
    # Augmentation de saturation
    enhancer.image = enhancer.adjust_saturation(factor=1.3)
    enhancer.save("output/example5_saturated.jpg")


def example_6_auto_enhancement():
    """Exemple 6: Amélioration automatique"""
    print("Exemple 6: Amélioration automatique")
    
    enhancer = ImageEnhancer("images/photo.jpg")
    
    # Amélioration combinée
    enhancer.image = enhancer.auto_enhance()
    enhancer.save("output/example6_auto.jpg")


def example_7_chain_operations():
    """Exemple 7: Chaînage d'opérations"""
    print("Exemple 7: Chaînage d'opérations")
    
    enhancer = ImageEnhancer("images/photo.jpg")
    
    # Chaîner plusieurs opérations
    enhancer.image = enhancer.reduce_noise(method='bilateral', strength=8)
    enhancer.image = enhancer.enhance_contrast(strength=1.8)
    enhancer.image = enhancer.sharpen(strength=1.0)
    enhancer.image = enhancer.adjust_saturation(factor=1.15)
    
    enhancer.save("output/example7_chain.jpg")


def example_8_batch_processing():
    """Exemple 8: Traitement par batch"""
    print("Exemple 8: Traitement par batch")
    
    batch = BatchEnhancer("images", "output/batch_results")
    batch.process_all(enhancement_type='auto')


def example_9_compare_before_after():
    """Exemple 9: Comparaison avant/après"""
    print("Exemple 9: Comparaison avant/après")
    
    enhancer = ImageEnhancer("images/photo.jpg")
    
    # Sauvegarde l'original
    enhancer.save("output/example9_before.jpg")
    
    # Améliore
    enhancer.image = enhancer.auto_enhance()
    enhancer.save("output/example9_after.jpg")


if __name__ == "__main__":
    print("Exécutez les exemples individuellement:")
    print("- example_1_basic_enhancement()")
    print("- example_2_contrast_enhancement()")
    print("- example_3_sharpening()")
    print("- example_4_upscaling()")
    print("- example_5_saturation()")
    print("- example_6_auto_enhancement()")
    print("- example_7_chain_operations()")
    print("- example_8_batch_processing()")
    print("- example_9_compare_before_after()")
