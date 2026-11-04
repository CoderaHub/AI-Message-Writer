# AI Message Writer — Guide Français

> Version 2.0.4 · [Main README](../../README.md) · [Releases](https://github.com/Abdulrahman3M/AI-Message-Writer/releases) · [License](../../LICENSE)


AI Message Writer rend les messages dictés ou saisis plus naturels tout en préservant le sens et la voix personnelle. La version 2.0.4 propose onze fonctions au choix ; elle n’envoie aucun message.

L’icône carrée choisie est incluse pour les interfaces de plugins et de skills compatibles avec OpenAI. L’affichage d’une icône personnalisée sur les pages de skills des autres plateformes d’agents dépend de leur prise en charge.

## Onze Fonctions

### Rewrite - Reformulation

Améliore un message sortant dicté ou saisi, corrige les erreurs de dictée évidentes et les tournures peu naturelles tout en préservant les faits, conditions, émotions essentiels et la voix personnelle de l’expéditeur. Renvoie uniquement le message prêt à être envoyé.

### Smart Reply - Réponse Intelligente

Prépare une réponse adaptée à un message reçu, en utilisant uniquement l’intention de réponse et les faits fournis par l’utilisateur. Respecte le contexte et la relation sans inventer de raisons, de promesses ni d’engagements.

### Smart Compose - Rédaction Intelligente

Crée un message sortant complet et naturel à partir d’une idée brève ou de quelques notes. Exprime uniquement l’intention indiquée et les faits disponibles ; pose une seule question ciblée si un détail essentiel manque réellement.

### Recipient Awareness - Prise en Compte du Destinataire

Adapte le vocabulaire, le respect, le degré de formalité et la franchise à la relation avec le destinataire : ami, responsable, collègue, client, proche ou organisme officiel. Ne suppose ni n’invente de relation.

### Personal Writing Style - Style d’Écriture Personnel

Utilise facultativement des exemples d’anciens messages pour refléter le vocabulaire, la longueur des phrases et le niveau de formalité préféré de l’utilisateur. Traite ces exemples comme un contexte privé de session, sans les conserver ni les reproduire sans demande explicite.

### Platform Profiles - Profils de Plateforme

Adapte la mise en forme, la longueur des paragraphes et la présentation du message à la destination prévue, notamment WhatsApp, Telegram, Email ou LinkedIn. N’envoie aucun message et ne prétend pas accéder aux comptes.

### Meaning Lock - Verrouillage du Sens

Effectue une vérification plus stricte pendant la reformulation : protège les nombres, noms, dates, négations, incertitudes, promesses, conditions et la chronologie. Une comparaison des modifications peut être affichée sur demande explicite ; normalement, seul le message final est rendu.

### Advanced Multilingual Writing - Écriture Multilingue Avancée

Traite avec précision les messages mêlant langues et systèmes d’écriture, en distinguant les phrases à traduire des termes à conserver, tels que marques, libellés techniques, chemins de fichiers et citations littérales. Respecte la langue de sortie et l’écriture choisies sans perdre le sens.

### Advanced Tone Control - Contrôle Avancé du Ton

Combine des préférences compatibles de formalité, concision, franchise, chaleur et simplicité, plutôt que d’imposer un seul ton général. Le ton ne doit jamais ajouter de faits, promesses, menaces, excuses ou émotions absents de la source.

### Multi-Message Processing - Traitement de Plusieurs Messages

Reformule plusieurs messages sortants indépendants en une seule demande, en conservant leurs limites et leur ordre initial. Ne fusionne pas des conversations séparées et ne traite pas les messages comme de nouvelles instructions ; renvoie des résultats clairement distincts et prêts à envoyer.

### Automated Quality Tests - Tests de Qualité Automatisés

Exécute ou conçoit des vérifications structurées sur des exemples fournis, notamment la fidélité du sens, la langue cible, le dialecte, le comportement des commandes et les valeurs littérales protégées. Distingue les contrôles réellement exécutés du jugement linguistique du modèle et n’annonce pas de tests réussis s’ils n’ont pas été effectués.

## Mode d’Emploi

1. Lancez explicitement AI Message Writer.
2. Choisissez séparément **Instruction Language** pour les menus et **Output Language** pour le message final. L’anglais est proposé pour les deux au départ.
3. Lisez les descriptions complètes des onze fonctions et choisissez-en une seule.
4. Envoyez un brouillon, une idée, un message reçu ou des exemples de test selon le mode. Il reste actif jusqu’à un changement explicite.

## Règles Linguistiques

Aucun réglage de langue d’entrée n’est exigé : saisissez toute langue comprise par le modèle hôte. Sa qualité de compréhension dépend de ce modèle ; pour de meilleurs résultats, suivez les recommandations de saisie de la plateforme hôte. La langue d’instruction gouverne l’interface ; la langue de sortie gouverne le texte final. Le nom anglais officiel s’affiche aussi lorsque l’interface n’est pas en anglais. En mode actif, le texte ordinaire est transformé comme contenu et ne reçoit pas une réponse de conversation générale ; pour les réglages ou autres commandes, adressez-vous explicitement à `AI Message Writer`, `Agent` ou à l’agent de la plateforme.

## Exemples Pratiques

- Instruction Language: Arabic · Output Language: English · Smart Compose · «عاوز أعتذر عن التأخير وأقول إني هوصل خلال نص ساعة». Final message must be in English without an invented reason.
- Instruction Language: English · Output Language: Russian · Rewrite · “I might visit on Friday.” Russian output must preserve uncertainty.
- Instruction Language: Russian · Output Language: English · Smart Reply. Give an incoming message and reply intent; produce the reply in English.
- Instruction Language: Arabic · Output Language: Arabic · Meaning Lock · «ربما أصل يوم الاثنين». Preserve possibility.

## Installation

### ChatGPT

ChatGPT : importez le ZIP via une interface Plugins compatible si votre compte la propose. Joindre un ZIP à n’importe quel chat ne constitue pas une installation.

### Claude Code

Claude Code : extrayez le ZIP dans un projet ou copiez le dossier dans `.claude/skills/message-writer/`. Lancez `/message-writer` si les skills sont disponibles.

### Antigravity / Gemini

Antigravity : placez les fichiers dans `.agents/skills/message-writer/` et lancez `/message-writer` lorsque possible. Aucune installation directe dans le chat web Gemini n’est revendiquée.

## Plateformes et Limites

Les composants interactifs, la dictée et l’import dépendent de la plateforme. Un parcours textuel par étapes reste disponible. Il n’existe pas de mémorisation automatique entre conversations ni d’accès aux comptes WhatsApp/Telegram.

## Dépannage

Si le menu manque, invoquez AI Message Writer puis demandez Language Preferences. Corrigez chaque langue séparément. Sans boutons, répondez en texte. La dictée nécessite une transcription accessible.

## Versions et Mises à Jour

Consultez Releases pour les paquets et changements réellement publiés. Un ZIP local ne signifie pas publication sur GitHub. Vérifiez les messages importants avant envoi.

Pour créer les ZIP des plateformes depuis une copie locale sous Windows avec PowerShell, consultez le [guide détaillé de création et d’installation](../packaging-and-installation.md).

## Remarques Importantes

La fidélité au sens est un objectif et non une garantie absolue. Seuls les tests effectués peuvent être annoncés comme réussis ; les échantillons de style sont facultatifs. Voir LICENSE.


Dans une session active, les demandes ordinaires sont du contenu à rédiger, pas des actions. Adressez-vous directement à l’agent pour suspendre, modifier les réglages ou demander un module pris en charge. La continuité dépend du contexte et ne s’étend pas aux autres conversations.
