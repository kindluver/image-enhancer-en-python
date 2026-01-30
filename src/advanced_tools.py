"""
Fonctions avancées d'édition pour graphistes
"""
import cv2
import numpy as np
from scipy import ndimage


class AdvancedImageTools:
    """Outils avancés pour l'édition d'images"""
    
    def __init__(self, image):
        self.image = image
        self.original = image.copy()
    
    # === SUPPRESSION D'OBJET ===
    def remove_object(self, mask=None):
        """
        Supprime un objet avec inpainting intelligent
        
        Args:
            mask: Masque binaire (blanc = à supprimer)
        
        Returns:
            Image avec objet supprimé
        """
        if mask is None:
            return self.image
        
        # Convertir le masque en binaire
        mask = cv2.cvtColor(mask, cv2.COLOR_BGR2GRAY) if len(mask.shape) == 3 else mask
        _, mask = cv2.threshold(mask, 127, 255, cv2.THRESH_BINARY)
        
        # Inpainting Telea
        result = cv2.inpaint(self.image, mask, 3, cv2.INPAINT_TELEA)
        return result
    
    def remove_object_advanced(self, mask=None):
        """
        Suppression avancée avec Navier-Stokes
        
        Args:
            mask: Masque binaire
        
        Returns:
            Image restaurée
        """
        if mask is None:
            return self.image
        
        mask = cv2.cvtColor(mask, cv2.COLOR_BGR2GRAY) if len(mask.shape) == 3 else mask
        _, mask = cv2.threshold(mask, 127, 255, cv2.THRESH_BINARY)
        
        result = cv2.inpaint(self.image, mask, 3, cv2.INPAINT_NS)
        return result
    
    # === FLOUTAGE D'ARRIÈRE-PLAN ===
    def blur_background(self, strength=15):
        """
        Floute l'arrière-plan intelligemment
        
        Args:
            strength: Force du floutage (1-100)
        
        Returns:
            Image avec arrière-plan flouté
        """
        # Détection des contours
        gray = cv2.cvtColor(self.image, cv2.COLOR_BGR2GRAY)
        blurred = cv2.GaussianBlur(gray, (5, 5), 0)
        edges = cv2.Canny(blurred, 30, 100)
        
        # Morphologie
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
        dilated = cv2.dilate(edges, kernel, iterations=2)
        
        # Masque du sujet
        mask = cv2.dilate(dilated, kernel, iterations=3)
        
        # Flouter l'arrière-plan
        kernel_size = min(strength * 2 + 1, 99)
        if kernel_size % 2 == 0:
            kernel_size += 1
        
        blurred_bg = cv2.GaussianBlur(self.image, (kernel_size, kernel_size), 0)
        
        # Combiner
        mask_3ch = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)
        mask_3ch = mask_3ch.astype(float) / 255
        
        result = (self.image * mask_3ch + blurred_bg * (1 - mask_3ch)).astype(np.uint8)
        return result
    
    def blur_background_selective(self, center_x=0.5, center_y=0.5, radius_factor=0.3, strength=15):
        """
        Floutage sélectif circulaire (style portrait)
        
        Args:
            center_x, center_y: Position du centre (0.0 à 1.0)
            radius_factor: Rayon en pourcentage de l'image
            strength: Force du floutage
        
        Returns:
            Image avec floutage sélectif
        """
        h, w = self.image.shape[:2]
        center = (int(w * center_x), int(h * center_y))
        radius = int(max(h, w) * radius_factor)
        
        # Créer un masque graduel
        mask = np.zeros((h, w), dtype=np.float32)
        cv2.circle(mask, center, radius, 1, -1)
        
        # Flouter le contour
        mask = cv2.GaussianBlur(mask, (51, 51), 20)
        
        # Flouter l'image
        kernel_size = min(strength * 2 + 1, 99)
        if kernel_size % 2 == 0:
            kernel_size += 1
        blurred = cv2.GaussianBlur(self.image, (kernel_size, kernel_size), 0)
        
        # Combiner
        mask_3ch = np.stack([mask] * 3, axis=2)
        result = (self.image * mask_3ch + blurred * (1 - mask_3ch)).astype(np.uint8)
        return result
    
    # === CORRECTION DE COULEUR ===
    def auto_white_balance(self):
        """Équilibre automatique des blancs"""
        result = cv2.cvtColor(self.image, cv2.COLOR_BGR2LAB)
        avg_a = np.mean(result[:, :, 1])
        avg_b = np.mean(result[:, :, 2])
        
        result[:, :, 1] -= ((avg_a - 128) * (result[:, :, 0] / 255.0) * 1.1)
        result[:, :, 2] -= ((avg_b - 128) * (result[:, :, 0] / 255.0) * 1.1)
        
        return cv2.cvtColor(np.clip(result, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR)
    
    def color_temperature(self, warm=True, strength=20):
        """
        Ajuste la température des couleurs
        
        Args:
            warm: True = plus chaud, False = plus froid
            strength: Intensité (1-100)
        """
        result = self.image.copy().astype(np.float32)
        
        if warm:
            # Plus chaud: augmenter rouge, diminuer bleu
            result[:, :, 2] += strength  # Rouge
            result[:, :, 0] -= strength // 2  # Bleu
        else:
            # Plus froid: augmenter bleu, diminuer rouge
            result[:, :, 0] += strength  # Bleu
            result[:, :, 2] -= strength // 2  # Rouge
        
        return np.clip(result, 0, 255).astype(np.uint8)
    
    def vibrance(self, strength=30):
        """
        Augmente la vibrance (saturation sélective)
        
        Args:
            strength: Force (0-100)
        """
        hsv = cv2.cvtColor(self.image, cv2.COLOR_BGR2HSV).astype(np.float32)
        
        # Augmenter saturation pour les couleurs moins saturées
        h, s, v = cv2.split(hsv)
        s = s * (1 + strength / 100.0)
        s = np.clip(s, 0, 255)
        
        hsv = cv2.merge([h, s, v])
        return cv2.cvtColor(np.uint8(hsv), cv2.COLOR_HSV2BGR)
    
    # === CORRECTION DE TONALITÉ ===
    def shadows_highlights(self, shadows=0, highlights=0):
        """
        Ajuste les ombres et les hautes lumières
        
        Args:
            shadows: -100 à 100 (augmente les ombres)
            highlights: -100 à 100 (réduit les hautes lumières)
        """
        lab = cv2.cvtColor(self.image, cv2.COLOR_BGR2LAB).astype(np.float32)
        l = lab[:, :, 0]
        
        # Ajuster les ombres
        if shadows > 0:
            l = np.where(l < 128, l * (1 + shadows / 100), l)
        else:
            l = np.where(l < 128, l * (1 + shadows / 100), l)
        
        # Ajuster les hautes lumières
        if highlights > 0:
            l = np.where(l > 128, l - (highlights / 100) * (255 - l), l)
        else:
            l = np.where(l > 128, l + (-highlights / 100) * l, l)
        
        lab[:, :, 0] = np.clip(l, 0, 255)
        return cv2.cvtColor(np.uint8(lab), cv2.COLOR_LAB2BGR)
    
    def clarity(self, strength=30):
        """
        Augmente la clarté (local contrast)
        
        Args:
            strength: Force (0-100)
        """
        # Créer une copie en couches
        lab = cv2.cvtColor(self.image, cv2.COLOR_BGR2LAB).astype(np.float32)
        l = lab[:, :, 0]
        
        # Filtre passe-haut
        gaussian = cv2.GaussianBlur(l, (31, 31), 0)
        high_pass = l - gaussian + 128
        
        # Appliquer la clarté
        strength_factor = 1 + strength / 100
        result_l = l + (high_pass - 128) * strength_factor
        
        lab[:, :, 0] = np.clip(result_l, 0, 255)
        return cv2.cvtColor(np.uint8(lab), cv2.COLOR_LAB2BGR)
    
    # === EFFETS STYLISTIQUES ===
    def vignette(self, strength=30):
        """
        Ajoute un vignettage (obscurcissement des bords)
        
        Args:
            strength: Intensité (0-100)
        """
        h, w = self.image.shape[:2]
        kernel_x = cv2.getGaussianKernel(w, w // 2)
        kernel_y = cv2.getGaussianKernel(h, h // 2)
        kernel = kernel_y * kernel_x.T
        mask = kernel / kernel.max()
        
        strength_factor = 1 - (strength / 100) * 0.5
        mask = (mask * strength_factor + (1 - strength_factor)).astype(np.float32)
        
        result = (self.image.astype(np.float32) * mask[:, :, np.newaxis]).astype(np.uint8)
        return result
    
    def film_grain(self, strength=20):
        """
        Ajoute du grain cinématographique
        
        Args:
            strength: Intensité (0-100)
        """
        grain = np.random.normal(0, strength / 100, self.image.shape)
        result = self.image.astype(np.float32) + grain
        return np.clip(result, 0, 255).astype(np.uint8)
    
    # === RETOUCHE ===
    def red_eye_removal(self):
        """Supprime les yeux rouges automatiquement"""
        # Détection simple des zones rouges
        b, g, r = cv2.split(self.image)
        red_mask = (r > 150) & (g < 100) & (b < 100)
        
        result = self.image.copy()
        result[red_mask] = [100, 100, 100]  # Gris
        
        return result
    
    def motion_blur_removal(self, strength=5):
        """
        Réduit le flou de mouvement
        
        Args:
            strength: Force de la correction
        """
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (strength, strength))
        return cv2.morphologyEx(self.image, cv2.MORPH_CLOSE, kernel)
    
    # === DÉTAILS ET TEXTURE ===
    def increase_texture(self, strength=20):
        """
        Augmente la texture des détails
        
        Args:
            strength: Force (0-100)
        """
        # High pass filter
        gray = cv2.cvtColor(self.image, cv2.COLOR_BGR2GRAY)
        blur = cv2.GaussianBlur(gray, (31, 31), 0)
        texture = gray - blur + 128
        
        # Appliquer à tous les canaux
        result = self.image.copy().astype(np.float32)
        strength_factor = 1 + strength / 100
        
        for i in range(3):
            result[:, :, i] = result[:, :, i] * 0.7 + cv2.cvtColor(texture, cv2.COLOR_GRAY2BGR)[:, :, i] * strength_factor * 0.3
        
        return np.clip(result, 0, 255).astype(np.uint8)
    
    # === AJUSTEMENTS TONAUX AVANCÉS ===
    def exposure(self, stops=0):
        """
        Ajuste l'exposition (stops EV)
        
        Args:
            stops: Valeurs positives éclaircissent, négatives assombrissent
        """
        result = self.image.astype(np.float32)
        result = result * (2 ** stops)
        return np.clip(result, 0, 255).astype(np.uint8)
    
    def curves_s(self, strength=30):
        """
        Applique une courbe S (augmente le contraste global)
        
        Args:
            strength: Intensité (0-100)
        """
        # Créer une LUT pour la courbe S
        lut = np.arange(0, 256, dtype=np.float32)
        
        # Courbe S: y = (x / 255)^(1 - strength/100) * 255
        factor = 1 - strength / 200
        if factor > 0:
            lut = np.power(lut / 255, factor) * 255
        
        # Appliquer
        result = cv2.LUT(self.image, lut.astype(np.uint8))
        return result
    
    # === NETTOYAGE ===
    def dust_removal(self, strength=10):
        """
        Supprime les petites poussières et imperfections
        
        Args:
            strength: Force (1-50)
        """
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (strength, strength))
        return cv2.morphologyEx(self.image, cv2.MORPH_OPEN, kernel)
    
    def chromatic_aberration_correction(self, strength=2):
        """
        Corrige l'aberration chromatique
        
        Args:
            strength: Force de correction
        """
        b, g, r = cv2.split(self.image)
        
        # Décaler légèrement les canaux
        r = cv2.warpAffine(r, cv2.getRotationMatrix2D((r.shape[1]/2, r.shape[0]/2), 0, 1 + strength/100), (r.shape[1], r.shape[0]))
        b = cv2.warpAffine(b, cv2.getRotationMatrix2D((b.shape[1]/2, b.shape[0]/2), 0, 1 - strength/100), (b.shape[1], b.shape[0]))
        
        return cv2.merge([b, g, r])
    
    # === FLOU PERSONNALISÉ ===
    def blur_selection(self, blur_type='gaussian', strength=5):
        """
        Applique différents types de flou
        
        Args:
            blur_type: 'gaussian', 'motion', 'zoom', 'box'
            strength: Force (1-50)
        """
        if blur_type == 'gaussian':
            kernel_size = min(strength * 2 + 1, 99)
            if kernel_size % 2 == 0:
                kernel_size += 1
            return cv2.GaussianBlur(self.image, (kernel_size, kernel_size), 0)
        
        elif blur_type == 'motion':
            size = min(strength, 31)
            kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (size, 1))
            return cv2.filter2D(self.image, -1, kernel)
        
        elif blur_type == 'zoom':
            h, w = self.image.shape[:2]
            center = (w // 2, h // 2)
            blurred = self.image.copy().astype(np.float32)
            for i in range(1, strength):
                scale = 1 + i / 10
                m = cv2.getRotationMatrix2D(center, 0, 1/scale)
                warped = cv2.warpAffine(self.image, m, (w, h))
                blurred = blurred * 0.8 + warped.astype(np.float32) * 0.2
            return np.uint8(blurred)
        
        elif blur_type == 'box':
            kernel_size = min(strength * 2 + 1, 99)
            if kernel_size % 2 == 0:
                kernel_size += 1
            return cv2.boxFilter(self.image, -1, (kernel_size, kernel_size))
        
        return self.image
