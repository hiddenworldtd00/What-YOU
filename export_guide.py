#!/usr/bin/env python3
"""
WHAT-YOU - Guide d'Export WhatsApp
Créé par hacker_tchadien

Ce script guide l'utilisateur pour exporter ses données WhatsApp
et les organiser pour analyse.
"""

import os
import shutil
from datetime import datetime
from pathlib import Path


def afficher_guide():
    """Affiche le guide complet d'export WhatsApp."""
    print("""
╔══════════════════════════════════════════════════════════════════════╗
║           📱 GUIDE D'EXPORT WHATSAPP - WHAT-YOU                      ║
║              Créé par hacker_tchadien                                ║
╚══════════════════════════════════════════════════════════════════════╝

🎯 OBJECTIF : Exporter VOS propres conversations WhatsApp pour analyse

═══════════════════════════════════════════════════════════════════════
📱 ÉTAPE 1 : EXPORTER SUR ANDROID
═══════════════════════════════════════════════════════════════════════

1️⃣  Ouvrez WhatsApp
2️⃣  Allez dans la conversation que vous voulez exporter
3️⃣  Tapez sur le nom du contact en haut
4️⃣  Défilez vers le bas → "Exporter la discussion"
5️⃣  Choisissez :
    • "SANS MÉDIAS" - Pour un fichier .txt léger
    • "INCLURE LES MÉDIAS" - Pour tout exporter (images, vidéos, etc.)
6️⃣  Choisissez comment l'envoyer :
    • Email à vous-même
    • Google Drive
    • Telegram Saved Messages
    • Bluetooth / USB

═══════════════════════════════════════════════════════════════════════
🍎 ÉTAPE 2 : EXPORTER SUR IPHONE
═══════════════════════════════════════════════════════════════════════

1️⃣  Ouvrez WhatsApp
2️⃣  Allez dans Paramètres (coin inférieur droit)
3️⃣  Discussions → Exporter la discussion
4️⃣  Choisissez la conversation
5️⃣  Choisissez "Attacher les médias" ou non
6️⃣  Envoyez-vous le fichier par email

═══════════════════════════════════════════════════════════════════════
💻 ÉTAPE 3 : ORGANISER LES FICHIERS
═══════════════════════════════════════════════════════════════════════

Une fois reçu, vous aurez un fichier ZIP. Extrayez-le :

📁 WhatsApp Chat avec [Nom du Contact]/
├── _chat.txt              ← Fichier principal des messages
├── IMG-20240101-WA0001.jpg
├── IMG-20240101-WA0002.jpg
├── VID-20240101-WA0001.mp4
├── AUD-20240101-WA0001.opus
├── STK-20240101-WA0001.webp
├── DOC-20240101-WA0001.pdf
└── ...

═══════════════════════════════════════════════════════════════════════
🚀 ÉTAPE 4 : ANALYSER AVEC WHAT-YOU
═══════════════════════════════════════════════════════════════════════

Placez le dossier extrait dans le dossier "exports/" puis :

    python whatsapp_analyzer.py --input "exports/WhatsApp Chat avec [Nom]"

═══════════════════════════════════════════════════════════════════════
📊 EXEMPLES DE COMMANDES
═══════════════════════════════════════════════════════════════════════

# Analyse basique
python whatsapp_analyzer.py --input "exports/WhatsApp Chat avec Amadou"

# Avec export des médias
python whatsapp_analyzer.py --input "exports/WhatsApp Chat avec Amadou" --export-media

# Rapport HTML
python whatsapp_analyzer.py --input "exports/WhatsApp Chat avec Amadou" --html

# Rechercher un mot
python whatsapp_analyzer.py --input "exports/WhatsApp Chat avec Amadou" --search "projet"

═══════════════════════════════════════════════════════════════════════
⚠️ RAPPEL ÉTHIQUE
═══════════════════════════════════════════════════════════════════════

• Ce script analyse UNIQUEMENT vos propres exports
• Vous ne pouvez PAS accéder aux conversations d'autrui
• Respectez la vie privée de vos contacts
• N'utilisez pas ces données à des fins malveillantes

═══════════════════════════════════════════════════════════════════════
""")


def creer_structure_exports():
    """Crée la structure de dossiers pour les exports."""
    dossiers = [
        "exports",
        "exports/organises",
        "exports/rapports",
        "exports/medias"
    ]
    
    for dossier in dossiers:
        Path(dossier).mkdir(parents=True, exist_ok=True)
    
    print("✅ Structure de dossiers créée:")
    print("   📁 exports/          - Placez vos exports WhatsApp ici")
    print("   📁 exports/organises/ - Médias organisés")
    print("   📁 exports/rapports/  - Rapports HTML générés")
    print("   📁 exports/medias/    - Médias extraits")


def organiser_medias(chemin_export):
    """Organise les médias d'un export WhatsApp."""
    if not os.path.exists(chemin_export):
        print(f"❌ Dossier non trouvé: {chemin_export}")
        return
    
    dossier_medias = Path("exports/medias") / Path(chemin_export).name
    dossier_medias.mkdir(parents=True, exist_ok=True)
    
    categories = {
        "images": [".jpg", ".jpeg", ".png", ".webp", ".gif"],
        "videos": [".mp4", ".avi", ".mov", ".mkv"],
        "audios": [".opus", ".mp3", ".m4a", ".wav", ".aac"],
        "documents": [".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".txt"],
        "stickers": [".webp"]
    }
    
    for categorie in categories:
        (dossier_medias / categorie).mkdir(exist_ok=True)
    
    fichiers_copies = {cat: 0 for cat in categories}
    fichiers_copies["autres"] = 0
    
    for fichier in os.listdir(chemin_export):
        chemin_fichier = os.path.join(chemin_export, fichier)
        if os.path.isfile(chemin_fichier) and fichier != "_chat.txt":
            extension = Path(fichier).suffix.lower()
            
            categorie_trouvee = False
            for categorie, extensions in categories.items():
                if extension in extensions:
                    destination = dossier_medias / categorie / fichier
                    shutil.copy2(chemin_fichier, destination)
                    fichiers_copies[categorie] += 1
                    categorie_trouvee = True
                    break
            
            if not categorie_trouvee:
                destination = dossier_medias / "autres" / fichier
                shutil.copy2(chemin_fichier, destination)
                fichiers_copies["autres"] += 1
    
    print(f"\n✅ Médias organisés dans: {dossier_medias}")
    for categorie, count in fichiers_copies.items():
        if count > 0:
            print(f"   📂 {categorie}: {count} fichiers")


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "--organiser":
        if len(sys.argv) > 2:
            organiser_medias(sys.argv[2])
        else:
            print("Usage: python export_guide.py --organiser <chemin_export>")
    else:
        afficher_guide()
        print("\n")
        creer_structure_exports()
        print("\n💡 Conseil: Exportez d'abord une conversation depuis WhatsApp,")
        print("   placez-la dans le dossier 'exports/', puis lancez l'analyseur.")
