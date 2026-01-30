"""
Module principal pour l'amélioration d'images
"""
import cv2
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter
from scipy import ndimage
import os


class ImageEnhancer:
    def __init__(self, image_path):
        """
        Initialise l'enhancer avec une image
        
        Args:
            image_path: Chemin vers l'image
        """
        self.image_path = image_path
        self.image = cv2.imread(image_path)
        
        if self.image is None:
            raise ValueError(f"Impossible de charger l'image: {image_path}")
        
        self.original = self.image.copy()
        
    def reduce_noise(self, method='bilateral', strength=10):
        """
        Réduit le bruit de l'image
        
        Args:
            method: 'bilateral', 'gaussian', ou 'morphological'
            strength: Force du filtre (1-50)
        
        Returns:
            Image avec bruit réduit
        """
        if method == 'bilateral':
            # Filtre bilatéral - préserve les bords
            return cv2.bilateralFilter(self.image, 9, strength, strength)
        
        elif method == 'gaussian':
            # Filtre gaussien
            kernel_size = min(strength * 2 + 1, 31)
            return cv2.GaussianBlur(self.image, (kernel_size, kernel_size), 0)
        
        elif method == 'morphological':
            # Opérations morphologiques
            kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
            opened = cv2.morphologyEx(self.image, cv2.MORPH_OPEN, kernel)
            return cv2.morphologyEx(opened, cv2.MORPH_CLOSE, kernel)
        
        return self.image
    
    def enhance_contrast(self, strength=1.5):
        """
        Améliore le contraste de l'image
        
        Args:
            strength: Facteur de contraste (0.5-3.0)
        
        Returns:
            Image avec contraste amélioré
        """
        # Conversion en LAB pour traiter la luminosité indépendamment
        lab = cv2.cvtColor(self.image, cv2.COLOR_BGR2LAB)
        l, a, b = cv2.split(lab)
        
        # CLAHE (Contrast Limited Adaptive Histogram Equalization)
        clahe = cv2.createCLAHE(clipLimit=strength * 2, tileGridSize=(8, 8))
        l_enhanced = clahe.apply(l)
        
        enhanced = cv2.merge([l_enhanced, a, b])
        return cv2.cvtColor(enhanced, cv2.COLOR_LAB2BGR)
    
    def sharpen(self, strength=1.0):
        """
        Augmente la netteté de l'image
        
        Args:
            strength: Force de l'aiguisage (0.5-2.0)
        
        Returns:
            Image aiguisée
        """
        kernel = np.array([[-1, -1, -1],
                          [-1,  5, -1],
                          [-1, -1, -1]]) * strength
        
        return cv2.filter2D(self.image, -1, kernel)
    
    def upscale(self, scale=2, method='bicubic'):
        """
        Augmente la résolution de l'image
        
        Args:
            scale: Facteur d'agrandissement (2, 4, etc.)
            method: 'bicubic', 'lanczos', ou 'super_resolution'
        
        Returns:
            Image agrandie
        """
        height, width = self.image.shape[:2]
        new_size = (width * scale, height * scale)
        
        if method == 'bicubic':
            return cv2.resize(self.image, new_size, interpolation=cv2.INTER_CUBIC)
        
        elif method == 'lanczos':
            return cv2.resize(self.image, new_size, interpolation=cv2.INTER_LANCZOS4)
        
        elif method == 'super_resolution':
            # Super-résolution simple par interpolation
            sr = cv2.dnn_superres.DnnSuperResImpl_create()
            sr.readModel('ESPCN_x4.pb')  # Nécessite le modèle
            sr.setModel('espcn', scale)
            return sr.upsample(self.image)
        
        return self.image
    
    def adjust_saturation(self, factor=1.2):
        """
        Ajuste la saturation des couleurs
        
        Args:
            factor: Facteur de saturation (0.5-2.0)
        
        Returns:
            Image avec saturation ajustée
        """
        hsv = cv2.cvtColor(self.image, cv2.COLOR_BGR2HSV).astype(np.float32)
        hsv[:, :, 1] = hsv[:, :, 1] * factor
        hsv[:, :, 1] = np.clip(hsv[:, :, 1], 0, 255)
        
        return cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)
    
    def auto_enhance(self):
        """
        Amélioration automatique combinée
        
        Returns:
            Image améliorée
        """
        # Réduction du bruit
        denoised = self.reduce_noise(method='bilateral', strength=10)
        self.image = denoised
        
        # Amélioration du contraste
        contrasted = self.enhance_contrast(strength=2.0)
        self.image = contrasted
        
        # Augmentation de la netteté
        sharpened = self.sharpen(strength=1.2)
        self.image = sharpened
        
        # Ajustement de la saturation
        saturated = self.adjust_saturation(factor=1.1)
        self.image = saturated
        
        return saturated
    
    def save(self, output_path):
        """
        Sauvegarde l'image améliorée
        
        Args:
            output_path: Chemin de sortie
        """
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        cv2.imwrite(output_path, self.image)
        print(f"Image sauvegardée: {output_path}")
    
    def reset(self):
        """Réinitialise l'image à l'original"""
        self.image = self.original.copy()


class BatchEnhancer:
    """Classe pour améliorer plusieurs images en batch"""
    
    def __init__(self, input_folder, output_folder):
        self.input_folder = input_folder
        self.output_folder = output_folder
        os.makedirs(output_folder, exist_ok=True)
    
    def process_all(self, enhancement_type='auto'):
        """
        Traite toutes les images du dossier
        
        Args:
            enhancement_type: Type d'amélioration ('auto', 'denoise', 'enhance_contrast', etc.)
        """
        image_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.tiff'}
        
        for filename in os.listdir(self.input_folder):
            if os.path.splitext(filename)[1].lower() in image_extensions:
                image_path = os.path.join(self.input_folder, filename)
                
                try:
                    enhancer = ImageEnhancer(image_path)
                    
                    if enhancement_type == 'auto':
                        enhancer.image = enhancer.auto_enhance()
                    elif enhancement_type == 'denoise':
                        enhancer.image = enhancer.reduce_noise()
                    elif enhancement_type == 'contrast':
                        enhancer.image = enhancer.enhance_contrast()
                    elif enhancement_type == 'sharpen':
                        enhancer.image = enhancer.sharpen()
                    
                    output_path = os.path.join(self.output_folder, f"enhanced_{filename}")
                    enhancer.save(output_path)
                    
                except Exception as e:
                    print(f"Erreur lors du traitement de {filename}: {e}")
