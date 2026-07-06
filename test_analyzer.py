#!/usr/bin/env python3
"""
Test du parser WhatsApp avec un exemple de conversation
Créé par hacker_tchadien
"""

import os
import tempfile
from whatsapp_analyzer import WhatsAppParser, WhatsAppAnalyzer

def test_parser():
    """Teste le parser avec l'exemple"""
    print("🧪 TEST DU PARSER WHATSAPP")
    print("=" * 50)
    
    # Créer un fichier temporaire
    with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False, encoding='utf-8') as f:
        f.write("""[01/01/2024, 10:00:00] Amadou: Salam! Ca va?
[01/01/2024, 10:01:15] Moi: Wa alaykoum salam! Ca va bien merci. Et toi?
[01/01/2024, 10:02:30] Amadou: Hamdoulillah. J'ai trouvé un bon cours de Python
[01/01/2024, 10:03:45] Moi: Waouh! Partage le lien stp
[01/01/2024, 10:04:20] Amadou: C'est ALLIM par HIDDEN_WORLD
[01/01/2024, 10:05:10] Moi: Merci frère! Je vais checker ça
[01/01/2024, 10:06:00] Amadou: <fichier joint: cours_python.pdf>
[01/01/2024, 10:07:30] Moi: <Médias omis>
[02/01/2024, 09:00:00] Amadou: Tu as commencé le cours?
[02/01/2024, 09:30:15] Moi: Oui! C'est très bien expliqué
[02/01/2024, 09:31:00] Amadou: Parfait! On se fait une session ce soir?
[02/01/2024, 09:45:20] Moi: Carrément! À 20h?
[02/01/2024, 09:46:00] Amadou: OK 👍
""")
        temp_file = f.name
    
    try:
        # Parser
        parser = WhatsAppParser(temp_file)
        messages = parser.parse()
        
        print(f"✅ {len(messages)} messages parsés")
        
        # Afficher les 3 premiers messages
        print("\n📋 Exemples de messages:")
        for msg in messages[:3]:
            print(f"  [{msg['date']} {msg['time']}] {msg['sender']}: {msg['content'][:50]}...")
        
        # Analyser
        analyzer = WhatsAppAnalyzer(messages)
        stats = analyzer.get_stats()
        
        print(f"\n📊 Statistiques:")
        print(f"  Total messages: {stats['total_messages']}")
        print(f"  Expéditeurs: {stats['unique_senders']}")
        print(f"  Mots: {stats['total_words']}")
        print(f"  Fichiers: {stats['files_shared']}")
        print(f"  Médias omis: {stats['media_omitted']}")
        
        # Top mots
        top_words = analyzer.get_top_words(5)
        print(f"\n🔤 Top mots:")
        for word, count in top_words:
            print(f"  {word}: {count}")
        
        # Activité par heure
        hourly = analyzer.get_activity_by_hour()
        print(f"\n⏰ Activité par heure:")
        for hour, count in sorted(hourly.items())[:5]:
            print(f"  {hour:02d}h: {count} messages")
        
        print("\n✅ Test réussi!")
        
    finally:
        os.unlink(temp_file)

if __name__ == "__main__":
    test_parser()
