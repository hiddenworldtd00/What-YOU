#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║  WHAT-YOU - Analyseur & Exporteur WhatsApp                                   ║
║  Créé par: hacker_tchadien                                                   ║
║                                                                              ║
║  Outil ÉTHIQUE et LÉGAL pour analyser vos propres exports WhatsApp.          ║
║  Ce script ne pirate RIEN - il lit uniquement les fichiers QUE VOUS          ║
║  avez exportés manuellement depuis WhatsApp.                                 ║
║                                                                              ║
║  Comment exporter depuis WhatsApp:                                             ║
║  1. Ouvrez la discussion                                                     ║
║  2. Menu (3 points) → Plus → Exporter la discussion                          ║
║  3. Choisir "Avec les médias"                                                ║
║  4. Envoyer par email ou sauvegarder le fichier .zip                         ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

import os
import sys
import re
import json
import zipfile
import shutil
from datetime import datetime
from collections import Counter, defaultdict
from pathlib import Path


class Couleurs:
    VERT = '\033[92m'
    BLEU = '\033[94m'
    CYAN = '\033[96m'
    JAUNE = '\033[93m'
    ROUGE = '\033[91m'
    MAGENTA = '\033[95m'
    BLANC = '\033[97m'
    GRAS = '\033[1m'
    FIN = '\033[0m'


def c(texte, couleur):
    return f"{couleur}{texte}{Couleurs.FIN}"


def banniere():
    print(c("""
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║   ██╗    ██╗██╗  ██╗ █████╗ ████████╗    ██╗   ██╗ ██████╗ ██╗   ██╗        ║
║   ██║    ██║██║  ██║██╔══██╗╚══██╔══╝    ╚██╗ ██╔╝██╔═══██╗██║   ██║        ║
║   ██║ █╗ ██║███████║███████║   ██║        ╚████╔╝ ██║   ██║██║   ██║        ║
║   ██║███╗██║██╔══██║██╔══██║   ██║         ╚██╔╝  ██║   ██║██║   ██║        ║
║   ╚███╔███╔╝██║  ██║██║  ██║   ██║          ██║   ╚██████╔╝╚██████╔╝        ║
║    ╚══╝╚══╝ ╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝          ╚═╝    ╚═════╝  ╚═════╝         ║
║                                                                              ║
║              Analyseur & Exporteur WhatsApp Éthique                          ║
║                   Créé par: hacker_tchadien 🇹🇩                               ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
""", Couleurs.VERT))


class WhatsAppAnalyzer:
    def __init__(self, chemin_export):
        self.chemin_export = Path(chemin_export)
        self.dossier_travail = Path("what_you_temp")
        self.messages = []
        self.contact = "Inconnu"
        self.stats = {}
        self.medias = []
        
    def extraire_zip(self):
        """Extrait le fichier ZIP exporté par WhatsApp"""
        print(c("[+] Extraction de l'archive...", Couleurs.BLEU))
        
        if self.dossier_travail.exists():
            shutil.rmtree(self.dossier_travail)
        self.dossier_travail.mkdir()
        
        with zipfile.ZipFile(self.chemin_export, 'r') as z:
            z.extractall(self.dossier_travail)
        
        print(c("[✓] Archive extraite avec succès!", Couleurs.VERT))
        return True
    
    def trouver_fichier_chat(self):
        """Trouve le fichier _chat.txt dans l'export"""
        for fichier in self.dossier_travail.rglob("*_chat.txt"):
            return fichier
        for fichier in self.dossier_travail.rglob("*.txt"):
            if "chat" in fichier.name.lower():
                return fichier
        return None
    
    def parser_messages(self):
        """Parse le fichier de chat WhatsApp"""
        fichier_chat = self.trouver_fichier_chat()
        if not fichier_chat:
            print(c("[✗] Fichier de chat non trouvé!", Couleurs.ROUGE))
            return False
        
        print(c(f"[+] Analyse de: {fichier_chat.name}", Couleurs.BLEU))
        
        # Patterns pour différents formats WhatsApp
        pattern_android = r'(\d{1,2}/\d{1,2}/\d{2,4}),?\s+(\d{1,2}:\d{2}(?::\d{2})?)\s*(?:-|\])\s*([^:]+):\s*(.+)'
        pattern_ios = r'\[(\d{1,2}/\d{1,2}/\d{2,4}),?\s+(\d{1,2}:\d{2}:\d{2})\]\s*([^:]+):\s*(.+)'
        
        with open(fichier_chat, 'r', encoding='utf-8', errors='ignore') as f:
            contenu = f.read()
        
        lignes = contenu.split('\n')
        
        for ligne in lignes:
            ligne = ligne.strip()
            if not ligne:
                continue
            
            match = re.match(pattern_android, ligne) or re.match(pattern_ios, ligne)
            
            if match:
                date_str, heure, auteur, message = match.groups()
                
                # Détecter le type de message
                type_msg = "texte"
                if "<Médias omis>" in message or "media omitted" in message.lower():
                    type_msg = "media_omis"
                elif message.endswith(('.jpg', '.jpeg', '.png', '.gif', '.webp')):
                    type_msg = "image"
                elif message.endswith(('.mp4', '.avi', '.mov')):
                    type_msg = "video"
                elif message.endswith(('.mp3', '.ogg', '.aac', '.m4a')):
                    type_msg = "audio"
                elif message.endswith(('.pdf', '.doc', '.docx', '.xls', '.xlsx', '.ppt', '.pptx')):
                    type_msg = "document"
                elif "http" in message:
                    type_msg = "lien"
                elif "vocal" in message.lower() or "ptt" in message.lower():
                    type_msg = "vocal"
                
                self.messages.append({
                    'date': date_str,
                    'heure': heure,
                    'auteur': auteur.strip(),
                    'message': message.strip(),
                    'type': type_msg
                })
        
        if self.messages:
            # Essayer de détecter le nom du contact
            for msg in self.messages[:10]:
                if msg['auteur'] not in ['Vous', 'You', 'Moi', 'Me']:
                    self.contact = msg['auteur']
                    break
        
        print(c(f"[✓] {len(self.messages)} messages analysés", Couleurs.VERT))
        return True
    
    def trouver_medias(self):
        """Trouve tous les médias dans l'export"""
        print(c("[+] Recherche des médias...", Couleurs.BLEU))
        
        extensions = {
            'images': ['.jpg', '.jpeg', '.png', '.gif', '.webp', '.bmp'],
            'videos': ['.mp4', '.avi', '.mov', '.mkv', '.3gp'],
            'audios': ['.mp3', '.ogg', '.aac', '.m4a', '.opus'],
            'documents': ['.pdf', '.doc', '.docx', '.xls', '.xlsx', '.ppt', '.pptx', '.txt'],
            'vocaux': ['.ptt', '.oga']
        }
        
        for type_media, exts in extensions.items():
            for ext in exts:
                for fichier in self.dossier_travail.rglob(f"*{ext}"):
                    self.medias.append({
                        'chemin': str(fichier),
                        'nom': fichier.name,
                        'type': type_media,
                        'taille': fichier.stat().st_size
                    })
        
        print(c(f"[✓] {len(self.medias)} médias trouvés", Couleurs.VERT))
        return True
    
    def calculer_stats(self):
        """Calcule les statistiques de la conversation"""
        if not self.messages:
            return
        
        auteurs = Counter(msg['auteur'] for msg in self.messages)
        types = Counter(msg['type'] for msg in self.messages)
        
        # Mots les plus fréquents
        tous_mots = []
        for msg in self.messages:
            if msg['type'] == 'texte':
                mots = re.findall(r'\b\w+\b', msg['message'].lower())
                tous_mots.extend(mots)
        
        mots_communs = Counter(tous_mots).most_common(10)
        
        # Heures les plus actives
        heures = Counter(msg['heure'].split(':')[0] for msg in self.messages)
        
        self.stats = {
            'total_messages': len(self.messages),
            'auteurs': dict(auteurs),
            'types_messages': dict(types),
            'mots_plus_frequents': mots_communs,
            'heures_actives': dict(heures.most_common(5)),
            'premier_message': self.messages[0] if self.messages else None,
            'dernier_message': self.messages[-1] if self.messages else None,
            'total_medias': len(self.medias),
            'taille_medias': sum(m['taille'] for m in self.medias)
        }
    
    def afficher_stats(self):
        """Affiche les statistiques"""
        if not self.stats:
            return
        
        print(c("\n" + "═" * 70, Couleurs.CYAN))
        print(c(f"  📊 STATISTIQUES - Discussion avec {self.contact}", Couleurs.GRAS + Couleurs.VERT))
        print(c("═" * 70, Couleurs.CYAN))
        
        print(c(f"\n  📨 Total messages: {self.stats['total_messages']}", Couleurs.BLANC))
        print(c(f"  🖼️  Total médias: {self.stats['total_medias']}", Couleurs.BLANC))
        
        taille_mb = self.stats['taille_medias'] / (1024 * 1024)
        print(c(f"  💾 Taille médias: {taille_mb:.2f} MB", Couleurs.BLANC))
        
        print(c("\n  👥 Messages par personne:", Couleurs.JAUNE))
        for auteur, count in self.stats['auteurs'].items():
            barre = "█" * int(count / max(self.stats['auteurs'].values()) * 30)
            print(c(f"     {auteur:20s} {barre} {count}", Couleurs.BLANC))
        
        print(c("\n  📁 Types de messages:", Couleurs.JAUNE))
        for type_msg, count in self.stats['types_messages'].items():
            emoji = {"texte": "💬", "image": "🖼️", "video": "🎬", "audio": "🎵", 
                     "document": "📄", "lien": "🔗", "vocal": "🎤", "media_omis": "📎"}
            print(c(f"     {emoji.get(type_msg, '📎')} {type_msg:15s} {count}", Couleurs.BLANC))
        
        print(c("\n  🔤 Mots les plus fréquents:", Couleurs.JAUNE))
        for mot, count in self.stats['mots_plus_frequents']:
            print(c(f"     '{mot}' - {count} fois", Couleurs.BLANC))
        
        print(c("\n  ⏰ Heures les plus actives:", Couleurs.JAUNE))
        for heure, count in self.stats['heures_actives'].items():
            print(c(f"     {heure}h - {count} messages", Couleurs.BLANC))
        
        if self.stats['premier_message']:
            print(c(f"\n  📅 Premier message: {self.stats['premier_message']['date']} "
                    f"par {self.stats['premier_message']['auteur']}", Couleurs.CYAN))
        
        print(c("\n" + "═" * 70, Couleurs.CYAN))
    
    def exporter_medias(self, dossier_sortie="WHAT-YOU_Export"):
        """Exporte tous les médias organisés par type"""
        print(c(f"\n[+] Export des médias vers '{dossier_sortie}'...", Couleurs.BLEU))
        
        dossier = Path(dossier_sortie)
        if dossier.exists():
            shutil.rmtree(dossier)
        
        categories = {
            'images': dossier / 'Images',
            'videos': dossier / 'Videos',
            'audios': dossier / 'Audios',
            'documents': dossier / 'Documents',
            'vocaux': dossier / 'Messages_Vocaux',
            'autres': dossier / 'Autres'
        }
        
        for cat in categories.values():
            cat.mkdir(parents=True)
        
        compteurs = defaultdict(int)
        
        for media in self.medias:
            cat = media['type'] if media['type'] in categories else 'autres'
            dest = categories[cat] / media['nom']
            
            # Éviter les doublons de noms
            if dest.exists():
                nom_base = dest.stem
                extension = dest.suffix
                dest = categories[cat] / f"{nom_base}_{compteurs[cat]}{extension}"
            
            shutil.copy2(media['chemin'], dest)
            compteurs[cat] += 1
        
        # Créer un rapport
        rapport = dossier / 'RAPPORT.txt'
        with open(rapport, 'w', encoding='utf-8') as f:
            f.write(f"RAPPORT WHAT-YOU - Export WhatsApp\n")
            f.write(f"{'='*50}\n")
            f.write(f"Contact: {self.contact}\n")
            f.write(f"Date d'export: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n")
            f.write(f"\nTotal messages: {self.stats.get('total_messages', 0)}\n")
            f.write(f"Total médias: {len(self.medias)}\n")
            f.write(f"\nRépartition:\n")
            for cat, count in compteurs.items():
                f.write(f"  - {cat}: {count}\n")
        
        print(c(f"[✓] Export terminé! Dossier: {dossier.absolute()}", Couleurs.VERT))
        print(c(f"[i] Répartition:", Couleurs.JAUNE))
        for cat, count in compteurs.items():
            print(c(f"    {cat}: {count} fichiers", Couleurs.BLANC))
        
        return True
    
    def exporter_conversation(self, dossier_sortie="WHAT-YOU_Export"):
        """Exporte la conversation en JSON et HTML"""
        dossier = Path(dossier_sortie)
        dossier.mkdir(exist_ok=True)
        
        # Export JSON
        json_file = dossier / 'conversation.json'
        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump({
                'contact': self.contact,
                'date_export': datetime.now().isoformat(),
                'total_messages': len(self.messages),
                'messages': self.messages,
                'stats': self.stats
            }, f, ensure_ascii=False, indent=2)
        
        # Export HTML
        html_file = dossier / 'conversation.html'
        with open(html_file, 'w', encoding='utf-8') as f:
            f.write(self._generer_html())
        
        print(c(f"[✓] Conversation exportée en JSON et HTML", Couleurs.VERT))
        return True
    
    def _generer_html(self):
        """Génère une page HTML de la conversation"""
        messages_html = ""
        for msg in self.messages:
            couleur = "#00ff41" if msg['auteur'] in ['Vous', 'You', 'Moi', 'Me'] else "#00d4ff"
            emoji = {"texte": "💬", "image": "🖼️", "video": "🎬", "audio": "🎵", 
                     "document": "📄", "lien": "🔗", "vocal": "🎤", "media_omis": "📎"}.get(msg['type'], "📎")
            
            messages_html += f"""
            <div class="message">
                <span class="auteur" style="color: {couleur}">{msg['auteur']}</span>
                <span class="date">{msg['date']} {msg['heure']}</span>
                <div class="contenu">{emoji} {msg['message']}</div>
            </div>
            """
        
        return f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>WHAT-YOU - Conversation avec {self.contact}</title>
    <style>
        body {{ background: #0a0a0a; color: #e0e0e0; font-family: 'Segoe UI', sans-serif; max-width: 800px; margin: 0 auto; padding: 20px; }}
        h1 {{ color: #00ff41; text-align: center; font-family: 'Courier New', monospace; }}
        .message {{ background: #1a1a1a; border-radius: 10px; padding: 15px; margin: 10px 0; border-left: 3px solid #00ff41; }}
        .auteur {{ font-weight: bold; font-size: 14px; }}
        .date {{ color: #666; font-size: 12px; float: right; }}
        .contenu {{ margin-top: 8px; font-size: 15px; line-height: 1.5; }}
        .footer {{ text-align: center; color: #00ff41; margin-top: 30px; font-family: 'Courier New'; }}
    </style>
</head>
<body>
    <h1>💬 Conversation avec {self.contact}</h1>
    <p style="text-align:center;color:#666">Exporté le {datetime.now().strftime('%d/%m/%Y %H:%M')}</p>
    {messages_html}
    <div class="footer">WHAT-YOU | Créé par hacker_tchadien 🇹🇩</div>
</body>
</html>"""
    
    def nettoyer(self):
        """Nettoie le dossier temporaire"""
        if self.dossier_travail.exists():
            shutil.rmtree(self.dossier_travail)
    
    def executer(self):
        """Exécute l'analyse complète"""
        banniere()
        
        if not self.chemin_export.exists():
            print(c(f"[✗] Fichier non trouvé: {self.chemin_export}", Couleurs.ROUGE))
            return False
        
        try:
            if self.chemin_export.suffix == '.zip':
                self.extraire_zip()
            else:
                self.dossier_travail.mkdir(exist_ok=True)
                shutil.copytree(self.chemin_export, self.dossier_travail, dirs_exist_ok=True)
            
            self.parser_messages()
            self.trouver_medias()
            self.calculer_stats()
            self.afficher_stats()
            
            print(c("\n" + "─" * 70, Couleurs.CYAN))
            print(c("  📦 EXPORT DES DONNÉES", Couleurs.GRAS + Couleurs.VERT))
            print(c("─" * 70, Couleurs.CYAN))
            
            self.exporter_medias()
            self.exporter_conversation()
            
            print(c("\n" + "═" * 70, Couleurs.VERT))
            print(c("  ✅ ANALYSE ET EXPORT TERMINÉS!", Couleurs.GRAS + Couleurs.VERT))
            print(c("═" * 70, Couleurs.VERT))
            
        finally:
            self.nettoyer()
        
        return True


def menu_principal():
    banniere()
    
    print(c("""
    📖 COMMENT UTILISER WHAT-YOU:
    
    1. Exportez votre discussion depuis WhatsApp:
       - Ouvrez la conversation
       - Menu (3 points) → Plus → Exporter la discussion
       - Choisir "Avec les médias"
       - Envoyez-vous le fichier .zip par email
    
    2. Placez le fichier .zip dans ce dossier
    
    3. Lancez ce script avec le chemin du fichier
    
    """, Couleurs.BLANC))
    
    chemin = input(c("📁 Chemin du fichier ZIP exporté: ", Couleurs.JAUNE)).strip()
    
    if not chemin:
        print(c("[✗] Aucun fichier spécifié!", Couleurs.ROUGE))
        return
    
    analyzer = WhatsAppAnalyzer(chemin)
    analyzer.executer()


if __name__ == "__main__":
    if len(sys.argv) > 1:
        analyzer = WhatsAppAnalyzer(sys.argv[1])
        analyzer.executer()
    else:
        print("vous")