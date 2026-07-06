# 📱 WHAT-YOU - Analyseur d'Export WhatsApp

**Créé par hacker_tchadien**

> ⚠️ **USAGE ÉTHIQUE UNIQUEMENT** - Cet outil analyse UNIQUEMENT les fichiers que VOUS exportez depuis VOTRE propre WhatsApp.

## 🎯 Objectif

Analyser, organiser et visualiser les données de vos propres conversations WhatsApp exportées légalement depuis l'application.

## 📥 Comment Exporter vos Discussions WhatsApp

### Sur Android :
1. Ouvrez WhatsApp
2. Allez dans la conversation
3. Menu (3 points) → **Plus** → **Exporter la discussion**
4. Choisissez **"Sans médias"** ou **"Inclure les médias"**
5. Sauvegardez le fichier `.zip` ou `.txt`

### Sur iPhone :
1. Ouvrez WhatsApp
2. Allez dans Paramètres → Discussions → Exporter la discussion
3. Choisissez la conversation
4. Envoyez-vous le fichier par email

## 🚀 Installation

```bash
cd WHAT-YOU
pip install -r requirements.txt
```

## 📂 Structure des Fichiers Exportés WhatsApp

```
WhatsApp Chat avec [Nom]/
├── _chat.txt          # Fichier texte des messages
├── IMG-20240101.jpg   # Images
├── VID-20240101.mp4   # Vidéos
├── AUD-20240101.mp3   # Audios
├── STK-20240101.webp  # Stickers
├── DOC-20240101.pdf   # Documents
└── ...
```

## 🛠️ Utilisation

### 1. Analyser un Export

```bash
python whatsapp_analyzer.py --input "/chemin/vers/WhatsApp Chat avec [Nom]"
```

### 2. Exporter les Médias

```bash
python whatsapp_analyzer.py --input "/chemin/vers/export" --export-media
```

### 3. Générer un Rapport HTML

```bash
python whatsapp_analyzer.py --input "/chemin/vers/export" --html
```

### 4. Analyser une Conversation Spécifique

```bash
python whatsapp_analyzer.py --input "/chemin/vers/export" --contact "Amadou"
```

## 📊 Fonctionnalités

- ✅ Parsing des fichiers `_chat.txt`
- ✅ Extraction et organisation des médias
- ✅ Statistiques détaillées (messages, mots, activité)
- ✅ Timeline de la conversation
- ✅ Word cloud des mots les plus utilisés
- ✅ Export HTML interactif
- ✅ Recherche dans les messages
- ✅ Analyse sentimentale basique
- ✅ Export CSV des données

## 🔒 Sécurité & Éthique

- **Ce script ne pirate PAS WhatsApp**
- **Il ne peut accéder qu'aux données QUE VOUS exportez**
- **WhatsApp utilise un chiffrement de bout en bout (E2EE)**
- **Respectez la vie privée des autres**
- **N'utilisez pas les données à des fins malveillantes**

## 🌍 Pour la Communauté Tchadienne

Cet outil est créé pour :
- Apprendre l'analyse de données avec Python
- Comprendre le parsing de fichiers texte
- Organiser ses propres données
- Développer des compétences en cybersécurité éthique

## 📞 Support

Pour toute question ou suggestion, contactez : **hacker_tchadien**

---

**⚠️ AVERTISSEMENT :** L'utilisation de cet outil pour espionner ou accéder aux données d'autrui sans consentement est illégale et contraire à l'éthique. Utilisez-le uniquement sur vos propres données.
