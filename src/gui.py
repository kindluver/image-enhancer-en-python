"""
Interface graphique (GUI) pour l'amélioration d'images
"""
import tkinter as tk
from tkinter import filedialog, messagebox, Scale, HORIZONTAL, ttk
from PIL import Image, ImageTk
import cv2
import numpy as np
import os
from src.enhancer import ImageEnhancer
from src.advanced_tools import AdvancedImageTools


class ImageEnhancerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Enhancer - Amélioration d'images")
        self.root.geometry("1200x750")
        self.root.resizable(True, True)
        
        # Variables
        self.image_path = None
        self.enhancer = None
        self.original_image = None
        self.current_image = None
        
        # Style
        self.root.configure(bg="#f0f0f0")
        
        # Créer les frames
        self.create_frames()
        self.create_widgets()
        
    def create_frames(self):
        """Crée la structure des frames"""
        # Frame principal
        main_frame = tk.Frame(self.root, bg="#f0f0f0")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Frame supérieur (boutons fichier)
        top_frame = tk.Frame(main_frame, bg="white", relief=tk.RAISED, bd=1)
        top_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.top_frame = top_frame
        
        # Frame central (images et contrôles)
        center_frame = tk.Frame(main_frame, bg="#f0f0f0")
        center_frame.pack(fill=tk.BOTH, expand=True)
        
        # Frame gauche (image originale)
        left_frame = tk.Frame(center_frame, bg="white", relief=tk.SUNKEN, bd=2)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
        
        tk.Label(left_frame, text="Image Originale", bg="white", font=("Arial", 10, "bold")).pack()
        self.left_image_label = tk.Label(left_frame, bg="white")
        self.left_image_label.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        self.left_frame = left_frame
        
        # Frame droit (image améliorée)
        right_frame = tk.Frame(center_frame, bg="white", relief=tk.SUNKEN, bd=2)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(5, 0))
        
        tk.Label(right_frame, text="Image Améliorée", bg="white", font=("Arial", 10, "bold")).pack()
        self.right_image_label = tk.Label(right_frame, bg="white")
        self.right_image_label.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        self.right_frame = right_frame
        
        # Frame inférieur (contrôles et sliders)
        bottom_frame = tk.Frame(main_frame, bg="white", relief=tk.RAISED, bd=1)
        bottom_frame.pack(fill=tk.X, pady=(10, 0))
        
        self.bottom_frame = bottom_frame
        
    def create_widgets(self):
        """Crée les widgets"""
        # === FRAME SUPÉRIEUR ===
        tk.Button(self.top_frame, text="📂 Ouvrir Image", command=self.open_image, 
                 bg="#4CAF50", fg="white", font=("Arial", 10, "bold"), padx=10, pady=8).pack(side=tk.LEFT, padx=5, pady=5)
        
        tk.Button(self.top_frame, text="💾 Sauvegarder", command=self.save_image, 
                 bg="#2196F3", fg="white", font=("Arial", 10, "bold"), padx=10, pady=8).pack(side=tk.LEFT, padx=5, pady=5)
        
        tk.Button(self.top_frame, text="↻ Réinitialiser", command=self.reset_image, 
                 bg="#FF9800", fg="white", font=("Arial", 10, "bold"), padx=10, pady=8).pack(side=tk.LEFT, padx=5, pady=5)
        
        tk.Button(self.top_frame, text="📊 Comparer", command=self.compare_images, 
                 bg="#9C27B0", fg="white", font=("Arial", 10, "bold"), padx=10, pady=8).pack(side=tk.LEFT, padx=5, pady=5)
        
        # Info fichier
        self.info_label = tk.Label(self.top_frame, text="Aucune image chargée", bg="white", font=("Arial", 9))
        self.info_label.pack(side=tk.RIGHT, padx=10, pady=5)
        
        # === FRAME INFÉRIEUR ===
        # Scroll frame pour les contrôles
        canvas = tk.Canvas(self.bottom_frame, bg="white", highlightthickness=0)
        scrollbar = tk.Scrollbar(self.bottom_frame, orient=tk.HORIZONTAL, command=canvas.xview)
        scrollable_frame = tk.Frame(canvas, bg="white")
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(xscrollcommand=scrollbar.set)
        
        # Ajouter les contrôles
        self.add_controls(scrollable_frame)
        
        canvas.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        scrollbar.pack(fill=tk.X)
        
    def add_controls(self, parent):
        """Ajoute les contrôles d'amélioration"""
        # === SECTION DE BASE ===
        frame = tk.LabelFrame(parent, text="🔧 Contrôles Basiques", bg="white", font=("Arial", 10, "bold"), padx=10, pady=10)
        frame.pack(side=tk.LEFT, padx=5, fill=tk.Y)
        
        # Section Débruitage
        tk.Label(frame, text="🔇 Débruitage:", bg="white", font=("Arial", 9, "bold")).pack()
        self.denoise_method = tk.StringVar(value="bilateral")
        for method in ["bilateral", "gaussian", "morphological"]:
            tk.Radiobutton(frame, text=method.capitalize(), variable=self.denoise_method, 
                          value=method, bg="white", font=("Arial", 8)).pack(anchor=tk.W)
        
        tk.Label(frame, text="Force:", bg="white", font=("Arial", 8)).pack()
        self.denoise_strength = Scale(frame, from_=1, to=50, orient=HORIZONTAL, bg="white", length=120)
        self.denoise_strength.set(10)
        self.denoise_strength.pack()
        
        tk.Button(frame, text="Appliquer", command=self.apply_denoise, bg="#4CAF50", fg="white", font=("Arial", 8)).pack(pady=3, fill=tk.X)
        
        # Section Contraste
        tk.Label(frame, text="🎨 Contraste:", bg="white", font=("Arial", 9, "bold")).pack()
        tk.Label(frame, text="Force:", bg="white", font=("Arial", 8)).pack()
        self.contrast_strength = Scale(frame, from_=0.5, to=3.0, resolution=0.1, orient=HORIZONTAL, bg="white", length=120)
        self.contrast_strength.set(1.5)
        self.contrast_strength.pack()
        
        tk.Button(frame, text="Appliquer", command=self.apply_contrast, bg="#4CAF50", fg="white", font=("Arial", 8)).pack(pady=3, fill=tk.X)
        
        # Section Netteté
        tk.Label(frame, text="✨ Netteté:", bg="white", font=("Arial", 9, "bold")).pack()
        tk.Label(frame, text="Force:", bg="white", font=("Arial", 8)).pack()
        self.sharpen_strength = Scale(frame, from_=0.5, to=2.0, resolution=0.1, orient=HORIZONTAL, bg="white", length=120)
        self.sharpen_strength.set(1.0)
        self.sharpen_strength.pack()
        
        tk.Button(frame, text="Appliquer", command=self.apply_sharpen, bg="#4CAF50", fg="white", font=("Arial", 8)).pack(pady=3, fill=tk.X)
        
        # Section Saturation
        tk.Label(frame, text="🌈 Saturation:", bg="white", font=("Arial", 9, "bold")).pack()
        tk.Label(frame, text="Facteur:", bg="white", font=("Arial", 8)).pack()
        self.saturation_factor = Scale(frame, from_=0.5, to=2.0, resolution=0.1, orient=HORIZONTAL, bg="white", length=120)
        self.saturation_factor.set(1.2)
        self.saturation_factor.pack()
        
        tk.Button(frame, text="Appliquer", command=self.apply_saturation, bg="#4CAF50", fg="white", font=("Arial", 8)).pack(pady=3, fill=tk.X)
        
        # Section Agrandissement
        tk.Label(frame, text="🔍 Agrandissement:", bg="white", font=("Arial", 9, "bold")).pack()
        tk.Label(frame, text="Facteur:", bg="white", font=("Arial", 8)).pack()
        self.upscale_factor = Scale(frame, from_=1, to=4, orient=HORIZONTAL, bg="white", length=120)
        self.upscale_factor.set(2)
        self.upscale_factor.pack()
        
        tk.Label(frame, text="Méthode:", bg="white", font=("Arial", 8)).pack()
        self.upscale_method = tk.StringVar(value="lanczos")
        tk.Radiobutton(frame, text="Bicubic", variable=self.upscale_method, value="bicubic", bg="white", font=("Arial", 8)).pack(anchor=tk.W)
        tk.Radiobutton(frame, text="Lanczos", variable=self.upscale_method, value="lanczos", bg="white", font=("Arial", 8)).pack(anchor=tk.W)
        
        tk.Button(frame, text="Appliquer", command=self.apply_upscale, bg="#4CAF50", fg="white", font=("Arial", 8)).pack(pady=3, fill=tk.X)
        
        # Amélioration Auto
        tk.Button(frame, text="⚡ Automatique", command=self.apply_auto, bg="#FF9800", fg="white", height=3, font=("Arial", 9, "bold")).pack(pady=5, fill=tk.BOTH, expand=True)
        
        # === SECTION ARRIÈRE-PLAN ===
        frame = tk.LabelFrame(parent, text="🎬 Arrière-Plan & Flou", bg="white", font=("Arial", 10, "bold"), padx=10, pady=10)
        frame.pack(side=tk.LEFT, padx=5, fill=tk.Y)
        
        tk.Label(frame, text="Force flou:", bg="white", font=("Arial", 8)).pack()
        self.blur_strength = Scale(frame, from_=1, to=50, orient=HORIZONTAL, bg="white", length=120)
        self.blur_strength.set(15)
        self.blur_strength.pack()
        
        tk.Button(frame, text="Flouter arrière-plan", command=self.apply_blur_background, 
                 bg="#2196F3", fg="white", font=("Arial", 8)).pack(pady=3, fill=tk.X)
        
        tk.Button(frame, text="Flou sélectif (Portrait)", command=self.apply_selective_blur, 
                 bg="#2196F3", fg="white", font=("Arial", 8)).pack(pady=3, fill=tk.X)
        
        # Types de flou
        tk.Label(frame, text="Type de flou:", bg="white", font=("Arial", 8)).pack()
        self.blur_type = tk.StringVar(value="gaussian")
        for btype in ["gaussian", "motion", "zoom", "box"]:
            tk.Radiobutton(frame, text=btype.capitalize(), variable=self.blur_type, 
                          value=btype, bg="white", font=("Arial", 8)).pack(anchor=tk.W)
        
        tk.Button(frame, text="Appliquer flou personnalisé", command=self.apply_custom_blur, 
                 bg="#2196F3", fg="white", font=("Arial", 8)).pack(pady=3, fill=tk.X)
        
        tk.Button(frame, text="🎭 Suppression d'objet", command=self.launch_object_removal, 
                 bg="#E91E63", fg="white", font=("Arial", 9, "bold")).pack(pady=5, fill=tk.X)
        
        # === SECTION COULEUR & BLANC ===
        frame = tk.LabelFrame(parent, text="🎨 Couleur & Blanc", bg="white", font=("Arial", 10, "bold"), padx=10, pady=10)
        frame.pack(side=tk.LEFT, padx=5, fill=tk.Y)
        
        tk.Button(frame, text="⚪ Équilibre blanc auto", command=self.apply_white_balance, 
                 bg="#9C27B0", fg="white", font=("Arial", 8)).pack(pady=2, fill=tk.X)
        
        tk.Label(frame, text="Température:", bg="white", font=("Arial", 8)).pack()
        self.temp_strength = Scale(frame, from_=-50, to=50, orient=HORIZONTAL, bg="white", length=120)
        self.temp_strength.set(0)
        self.temp_strength.pack()
        
        tk.Button(frame, text="Plus chaud", command=lambda: self.apply_temperature(True), 
                 bg="#FF6F00", fg="white", font=("Arial", 8)).pack(pady=2, fill=tk.X)
        tk.Button(frame, text="Plus froid", command=lambda: self.apply_temperature(False), 
                 bg="#00B8E6", fg="white", font=("Arial", 8)).pack(pady=2, fill=tk.X)
        
        tk.Label(frame, text="Vibrance:", bg="white", font=("Arial", 8)).pack()
        self.vibrance_strength = Scale(frame, from_=0, to=100, orient=HORIZONTAL, bg="white", length=120)
        self.vibrance_strength.set(30)
        self.vibrance_strength.pack()
        
        tk.Button(frame, text="Appliquer vibrance", command=self.apply_vibrance, 
                 bg="#9C27B0", fg="white", font=("Arial", 8)).pack(pady=2, fill=tk.X)
        
        # === SECTION TONALITÉ AVANCÉE ===
        frame = tk.LabelFrame(parent, text="📊 Tonalité & Exposition", bg="white", font=("Arial", 10, "bold"), padx=10, pady=10)
        frame.pack(side=tk.LEFT, padx=5, fill=tk.Y)
        
        tk.Label(frame, text="Ombres:", bg="white", font=("Arial", 8)).pack()
        self.shadows = Scale(frame, from_=-100, to=100, orient=HORIZONTAL, bg="white", length=120)
        self.shadows.set(0)
        self.shadows.pack()
        
        tk.Label(frame, text="Hautes lumières:", bg="white", font=("Arial", 8)).pack()
        self.highlights = Scale(frame, from_=-100, to=100, orient=HORIZONTAL, bg="white", length=120)
        self.highlights.set(0)
        self.highlights.pack()
        
        tk.Button(frame, text="Appliquer ombres/lumières", command=self.apply_shadows_highlights, 
                 bg="#4CAF50", fg="white", font=("Arial", 8)).pack(pady=2, fill=tk.X)
        
        tk.Label(frame, text="Clarté:", bg="white", font=("Arial", 8)).pack()
        self.clarity_strength = Scale(frame, from_=0, to=100, orient=HORIZONTAL, bg="white", length=120)
        self.clarity_strength.set(30)
        self.clarity_strength.pack()
        
        tk.Button(frame, text="Appliquer clarté", command=self.apply_clarity, 
                 bg="#4CAF50", fg="white", font=("Arial", 8)).pack(pady=2, fill=tk.X)
        
        tk.Label(frame, text="Exposition (stops):", bg="white", font=("Arial", 8)).pack()
        self.exposure = Scale(frame, from_=-2, to=2, resolution=0.1, orient=HORIZONTAL, bg="white", length=120)
        self.exposure.set(0)
        self.exposure.pack()
        
        tk.Button(frame, text="Appliquer exposition", command=self.apply_exposure, 
                 bg="#4CAF50", fg="white", font=("Arial", 8)).pack(pady=2, fill=tk.X)
        
        # === SECTION EFFETS STYLISTIQUES ===
        frame = tk.LabelFrame(parent, text="✨ Effets Stylistiques", bg="white", font=("Arial", 10, "bold"), padx=10, pady=10)
        frame.pack(side=tk.LEFT, padx=5, fill=tk.Y)
        
        tk.Label(frame, text="Vignettage:", bg="white", font=("Arial", 8)).pack()
        self.vignette_strength = Scale(frame, from_=0, to=100, orient=HORIZONTAL, bg="white", length=120)
        self.vignette_strength.set(30)
        self.vignette_strength.pack()
        
        tk.Button(frame, text="Appliquer vignette", command=self.apply_vignette, 
                 bg="#FF9800", fg="white", font=("Arial", 8)).pack(pady=2, fill=tk.X)
        
        tk.Label(frame, text="Grain film:", bg="white", font=("Arial", 8)).pack()
        self.grain_strength = Scale(frame, from_=0, to=100, orient=HORIZONTAL, bg="white", length=120)
        self.grain_strength.set(20)
        self.grain_strength.pack()
        
        tk.Button(frame, text="Appliquer grain", command=self.apply_grain, 
                 bg="#FF9800", fg="white", font=("Arial", 8)).pack(pady=2, fill=tk.X)
        
        tk.Label(frame, text="Courbe S:", bg="white", font=("Arial", 8)).pack()
        self.curves_s_strength = Scale(frame, from_=0, to=100, orient=HORIZONTAL, bg="white", length=120)
        self.curves_s_strength.set(30)
        self.curves_s_strength.pack()
        
        tk.Button(frame, text="Appliquer courbe S", command=self.apply_curves_s, 
                 bg="#FF9800", fg="white", font=("Arial", 8)).pack(pady=2, fill=tk.X)
        
        # === SECTION NETTOYAGE & RETOUCHE ===
        frame = tk.LabelFrame(parent, text="🔧 Nettoyage & Retouche", bg="white", font=("Arial", 10, "bold"), padx=10, pady=10)
        frame.pack(side=tk.LEFT, padx=5, fill=tk.Y)
        
        tk.Button(frame, text="🚫 Supprimer yeux rouges", command=self.apply_red_eye_removal, 
                 bg="#F44336", fg="white", font=("Arial", 8)).pack(pady=2, fill=tk.X)
        
        tk.Label(frame, text="Texture détails:", bg="white", font=("Arial", 8)).pack()
        self.texture_strength = Scale(frame, from_=0, to=100, orient=HORIZONTAL, bg="white", length=120)
        self.texture_strength.set(20)
        self.texture_strength.pack()
        
        tk.Button(frame, text="Augmenter texture", command=self.apply_texture, 
                 bg="#4CAF50", fg="white", font=("Arial", 8)).pack(pady=2, fill=tk.X)
        
        tk.Label(frame, text="Suppression poussière:", bg="white", font=("Arial", 8)).pack()
        self.dust_strength = Scale(frame, from_=1, to=50, orient=HORIZONTAL, bg="white", length=120)
        self.dust_strength.set(10)
        self.dust_strength.pack()
        
        tk.Button(frame, text="Nettoyer poussière", command=self.apply_dust_removal, 
                 bg="#4CAF50", fg="white", font=("Arial", 8)).pack(pady=2, fill=tk.X)
        
        tk.Button(frame, text="⚡ Correction aber. chroma", command=self.apply_chromatic, 
                 bg="#4CAF50", fg="white", font=("Arial", 8)).pack(pady=2, fill=tk.X)
    
    # === MÉTHODES AVANCÉES ===
    def apply_blur_background(self):
        """Applique le floutage d'arrière-plan"""
        if self.enhancer is None:
            messagebox.showwarning("Attention", "Chargez une image d'abord!")
            return
        
        try:
            strength = self.blur_strength.get()
            tools = AdvancedImageTools(self.enhancer.image)
            self.current_image = tools.blur_background(strength)
            self.enhancer.image = self.current_image
            self.display_images()
            messagebox.showinfo("Succès", "Arrière-plan flouté!")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))
    
    def apply_selective_blur(self):
        """Applique le floutage sélectif (portrait)"""
        if self.enhancer is None:
            messagebox.showwarning("Attention", "Chargez une image d'abord!")
            return
        
        try:
            strength = self.blur_strength.get()
            tools = AdvancedImageTools(self.enhancer.image)
            self.current_image = tools.blur_background_selective(strength=strength)
            self.enhancer.image = self.current_image
            self.display_images()
            messagebox.showinfo("Succès", "Flou sélectif appliqué!")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))
    
    def apply_custom_blur(self):
        """Applique un flou personnalisé"""
        if self.enhancer is None:
            messagebox.showwarning("Attention", "Chargez une image d'abord!")
            return
        
        try:
            blur_type = self.blur_type.get()
            strength = self.blur_strength.get()
            tools = AdvancedImageTools(self.enhancer.image)
            self.current_image = tools.blur_selection(blur_type, strength)
            self.enhancer.image = self.current_image
            self.display_images()
            messagebox.showinfo("Succès", f"Flou {blur_type} appliqué!")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))
    
    def launch_object_removal(self):
        """Lance la fenêtre de suppression d'objet"""
        messagebox.showinfo("Suppression d'objet", 
            "Fonctionnalité future:\n\n"
            "1. Sélectionnez l'objet à supprimer\n"
            "2. Le programme le supprimera automatiquement\n\n"
            "Utilisez des outils comme 'removalai.com' en attendant.")
    
    def apply_white_balance(self):
        """Applique l'équilibre blanc automatique"""
        if self.enhancer is None:
            messagebox.showwarning("Attention", "Chargez une image d'abord!")
            return
        
        try:
            tools = AdvancedImageTools(self.enhancer.image)
            self.current_image = tools.auto_white_balance()
            self.enhancer.image = self.current_image
            self.display_images()
            messagebox.showinfo("Succès", "Équilibre blanc appliqué!")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))
    
    def apply_temperature(self, warm=True):
        """Applique la température des couleurs"""
        if self.enhancer is None:
            messagebox.showwarning("Attention", "Chargez une image d'abord!")
            return
        
        try:
            strength = abs(self.temp_strength.get())
            tools = AdvancedImageTools(self.enhancer.image)
            self.current_image = tools.color_temperature(warm, strength)
            self.enhancer.image = self.current_image
            self.display_images()
            messagebox.showinfo("Succès", f"Couleur {'chaude' if warm else 'froide'} appliquée!")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))
    
    def apply_vibrance(self):
        """Applique la vibrance"""
        if self.enhancer is None:
            messagebox.showwarning("Attention", "Chargez une image d'abord!")
            return
        
        try:
            strength = self.vibrance_strength.get()
            tools = AdvancedImageTools(self.enhancer.image)
            self.current_image = tools.vibrance(strength)
            self.enhancer.image = self.current_image
            self.display_images()
            messagebox.showinfo("Succès", "Vibrance appliquée!")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))
    
    def apply_shadows_highlights(self):
        """Applique ombres et hautes lumières"""
        if self.enhancer is None:
            messagebox.showwarning("Attention", "Chargez une image d'abord!")
            return
        
        try:
            shadows = self.shadows.get()
            highlights = self.highlights.get()
            tools = AdvancedImageTools(self.enhancer.image)
            self.current_image = tools.shadows_highlights(shadows, highlights)
            self.enhancer.image = self.current_image
            self.display_images()
            messagebox.showinfo("Succès", "Ombres et lumières ajustées!")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))
    
    def apply_clarity(self):
        """Applique la clarté"""
        if self.enhancer is None:
            messagebox.showwarning("Attention", "Chargez une image d'abord!")
            return
        
        try:
            strength = self.clarity_strength.get()
            tools = AdvancedImageTools(self.enhancer.image)
            self.current_image = tools.clarity(strength)
            self.enhancer.image = self.current_image
            self.display_images()
            messagebox.showinfo("Succès", "Clarté appliquée!")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))
    
    def apply_exposure(self):
        """Applique l'exposition"""
        if self.enhancer is None:
            messagebox.showwarning("Attention", "Chargez une image d'abord!")
            return
        
        try:
            stops = self.exposure.get()
            tools = AdvancedImageTools(self.enhancer.image)
            self.current_image = tools.exposure(stops)
            self.enhancer.image = self.current_image
            self.display_images()
            messagebox.showinfo("Succès", f"Exposition {stops:+.1f} stops appliquée!")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))
    
    def apply_vignette(self):
        """Applique le vignettage"""
        if self.enhancer is None:
            messagebox.showwarning("Attention", "Chargez une image d'abord!")
            return
        
        try:
            strength = self.vignette_strength.get()
            tools = AdvancedImageTools(self.enhancer.image)
            self.current_image = tools.vignette(strength)
            self.enhancer.image = self.current_image
            self.display_images()
            messagebox.showinfo("Succès", "Vignette appliquée!")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))
    
    def apply_grain(self):
        """Applique le grain film"""
        if self.enhancer is None:
            messagebox.showwarning("Attention", "Chargez une image d'abord!")
            return
        
        try:
            strength = self.grain_strength.get()
            tools = AdvancedImageTools(self.enhancer.image)
            self.current_image = tools.film_grain(strength)
            self.enhancer.image = self.current_image
            self.display_images()
            messagebox.showinfo("Succès", "Grain film appliqué!")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))
    
    def apply_curves_s(self):
        """Applique la courbe S"""
        if self.enhancer is None:
            messagebox.showwarning("Attention", "Chargez une image d'abord!")
            return
        
        try:
            strength = self.curves_s_strength.get()
            tools = AdvancedImageTools(self.enhancer.image)
            self.current_image = tools.curves_s(strength)
            self.enhancer.image = self.current_image
            self.display_images()
            messagebox.showinfo("Succès", "Courbe S appliquée!")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))
    
    def apply_red_eye_removal(self):
        """Supprime les yeux rouges"""
        if self.enhancer is None:
            messagebox.showwarning("Attention", "Chargez une image d'abord!")
            return
        
        try:
            tools = AdvancedImageTools(self.enhancer.image)
            self.current_image = tools.red_eye_removal()
            self.enhancer.image = self.current_image
            self.display_images()
            messagebox.showinfo("Succès", "Yeux rouges supprimés!")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))
    
    def apply_texture(self):
        """Augmente la texture"""
        if self.enhancer is None:
            messagebox.showwarning("Attention", "Chargez une image d'abord!")
            return
        
        try:
            strength = self.texture_strength.get()
            tools = AdvancedImageTools(self.enhancer.image)
            self.current_image = tools.increase_texture(strength)
            self.enhancer.image = self.current_image
            self.display_images()
            messagebox.showinfo("Succès", "Texture augmentée!")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))
    
    def apply_dust_removal(self):
        """Nettoie les poussières"""
        if self.enhancer is None:
            messagebox.showwarning("Attention", "Chargez une image d'abord!")
            return
        
        try:
            strength = self.dust_strength.get()
            tools = AdvancedImageTools(self.enhancer.image)
            self.current_image = tools.dust_removal(strength)
            self.enhancer.image = self.current_image
            self.display_images()
            messagebox.showinfo("Succès", "Poussière nettoyée!")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))
    
    def apply_chromatic(self):
        """Corrige l'aberration chromatique"""
        if self.enhancer is None:
            messagebox.showwarning("Attention", "Chargez une image d'abord!")
            return
        
        try:
            tools = AdvancedImageTools(self.enhancer.image)
            self.current_image = tools.chromatic_aberration_correction(2)
            self.enhancer.image = self.current_image
            self.display_images()
            messagebox.showinfo("Succès", "Aberration chromatique corrigée!")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))
    
    def open_image(self):
        """Ouvre une image"""
        file_path = filedialog.askopenfilename(
            filetypes=[("Images", "*.jpg *.jpeg *.png *.bmp *.tiff"), ("All Files", "*.*")]
        )
        
        if not file_path:
            return
        
        try:
            self.image_path = file_path
            self.enhancer = ImageEnhancer(file_path)
            self.original_image = self.enhancer.image.copy()
            self.current_image = self.enhancer.image.copy()
            
            # Afficher les images
            self.display_images()
            
            # Mettre à jour l'info
            size = os.path.getsize(file_path) / 1024  # KB
            height, width = self.enhancer.image.shape[:2]
            self.info_label.config(text=f"{os.path.basename(file_path)} | {width}x{height} | {size:.1f}KB")
            
        except Exception as e:
            messagebox.showerror("Erreur", f"Impossible de charger l'image:\n{str(e)}")
    
    def display_images(self):
        """Affiche les images"""
        if self.original_image is None or self.current_image is None:
            return
        
        # Redimensionner pour l'affichage
        display_size = (400, 300)
        
        # Image originale
        orig_img = cv2.cvtColor(self.original_image, cv2.COLOR_BGR2RGB)
        orig_pil = Image.fromarray(orig_img)
        orig_pil.thumbnail(display_size, Image.Resampling.LANCZOS)
        orig_photo = ImageTk.PhotoImage(orig_pil)
        self.left_image_label.config(image=orig_photo)
        self.left_image_label.image = orig_photo
        
        # Image améliorée
        curr_img = cv2.cvtColor(self.current_image, cv2.COLOR_BGR2RGB)
        curr_pil = Image.fromarray(curr_img)
        curr_pil.thumbnail(display_size, Image.Resampling.LANCZOS)
        curr_photo = ImageTk.PhotoImage(curr_pil)
        self.right_image_label.config(image=curr_photo)
        self.right_image_label.image = curr_photo
    
    def apply_denoise(self):
        """Applique la réduction de bruit"""
        if self.enhancer is None:
            messagebox.showwarning("Attention", "Chargez une image d'abord!")
            return
        
        try:
            method = self.denoise_method.get()
            strength = self.denoise_strength.get()
            self.current_image = self.enhancer.reduce_noise(method, strength)
            self.enhancer.image = self.current_image
            self.display_images()
            messagebox.showinfo("Succès", "Bruit réduit avec succès!")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))
    
    def apply_contrast(self):
        """Applique l'amélioration du contraste"""
        if self.enhancer is None:
            messagebox.showwarning("Attention", "Chargez une image d'abord!")
            return
        
        try:
            strength = self.contrast_strength.get()
            self.current_image = self.enhancer.enhance_contrast(strength)
            self.enhancer.image = self.current_image
            self.display_images()
            messagebox.showinfo("Succès", "Contraste amélioré!")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))
    
    def apply_sharpen(self):
        """Applique l'aiguisage"""
        if self.enhancer is None:
            messagebox.showwarning("Attention", "Chargez une image d'abord!")
            return
        
        try:
            strength = self.sharpen_strength.get()
            self.current_image = self.enhancer.sharpen(strength)
            self.enhancer.image = self.current_image
            self.display_images()
            messagebox.showinfo("Succès", "Image aiguisée!")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))
    
    def apply_saturation(self):
        """Applique l'ajustement de saturation"""
        if self.enhancer is None:
            messagebox.showwarning("Attention", "Chargez une image d'abord!")
            return
        
        try:
            factor = self.saturation_factor.get()
            self.current_image = self.enhancer.adjust_saturation(factor)
            self.enhancer.image = self.current_image
            self.display_images()
            messagebox.showinfo("Succès", "Saturation ajustée!")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))
    
    def apply_upscale(self):
        """Applique l'agrandissement"""
        if self.enhancer is None:
            messagebox.showwarning("Attention", "Chargez une image d'abord!")
            return
        
        try:
            scale = self.upscale_factor.get()
            method = self.upscale_method.get()
            self.current_image = self.enhancer.upscale(scale, method)
            self.enhancer.image = self.current_image
            self.display_images()
            messagebox.showinfo("Succès", f"Image agrandie {scale}x!")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))
    
    def apply_auto(self):
        """Applique l'amélioration automatique"""
        if self.enhancer is None:
            messagebox.showwarning("Attention", "Chargez une image d'abord!")
            return
        
        try:
            # Réinitialiser d'abord
            self.enhancer.image = self.original_image.copy()
            self.current_image = self.enhancer.auto_enhance()
            self.enhancer.image = self.current_image
            self.display_images()
            messagebox.showinfo("Succès", "Amélioration automatique appliquée!")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))
    
    def reset_image(self):
        """Réinitialise l'image"""
        if self.enhancer is None:
            messagebox.showwarning("Attention", "Chargez une image d'abord!")
            return
        
        self.current_image = self.original_image.copy()
        self.enhancer.image = self.current_image
        self.display_images()
        messagebox.showinfo("Succès", "Image réinitialisée!")
    
    def save_image(self):
        """Sauvegarde l'image améliorée"""
        if self.enhancer is None:
            messagebox.showwarning("Attention", "Chargez une image d'abord!")
            return
        
        file_path = filedialog.asksaveasfilename(
            defaultextension=".jpg",
            filetypes=[("JPEG", "*.jpg"), ("PNG", "*.png"), ("All Files", "*.*")]
        )
        
        if not file_path:
            return
        
        try:
            self.enhancer.image = self.current_image
            self.enhancer.save(file_path)
            messagebox.showinfo("Succès", f"Image sauvegardée:\n{file_path}")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))
    
    def compare_images(self):
        """Affiche une fenêtre de comparaison"""
        if self.enhancer is None:
            messagebox.showwarning("Attention", "Chargez une image d'abord!")
            return
        
        # Créer une nouvelle fenêtre
        compare_window = tk.Toplevel(self.root)
        compare_window.title("Comparaison Avant/Après")
        compare_window.geometry("800x600")
        
        # Frame pour avant/après côte à côte
        frame = tk.Frame(compare_window)
        frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Avant
        tk.Label(frame, text="AVANT", font=("Arial", 12, "bold")).pack(side=tk.LEFT)
        before_label = tk.Label(frame, bg="white")
        before_label.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        
        # Après
        tk.Label(frame, text="APRÈS", font=("Arial", 12, "bold")).pack(side=tk.RIGHT)
        after_label = tk.Label(frame, bg="white")
        after_label.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=5)
        
        # Afficher les images
        display_size = (350, 500)
        
        before_img = cv2.cvtColor(self.original_image, cv2.COLOR_BGR2RGB)
        before_pil = Image.fromarray(before_img)
        before_pil.thumbnail(display_size, Image.Resampling.LANCZOS)
        before_photo = ImageTk.PhotoImage(before_pil)
        before_label.config(image=before_photo)
        before_label.image = before_photo
        
        after_img = cv2.cvtColor(self.current_image, cv2.COLOR_BGR2RGB)
        after_pil = Image.fromarray(after_img)
        after_pil.thumbnail(display_size, Image.Resampling.LANCZOS)
        after_photo = ImageTk.PhotoImage(after_pil)
        after_label.config(image=after_photo)
        after_label.image = after_photo


def main():
    root = tk.Tk()
    gui = ImageEnhancerGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
