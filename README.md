# Assistant Juridique Tunisien (RAG)

Ce projet est un chatbot intelligent spécialisé dans le droit du travail tunisien. Il utilise la technique du RAG (Retrieval-Augmented Generation) pour extraire des informations précises depuis des documents PDF officiels.

## Fonctionnalités
- Recherche sémantique dans le Code du Travail et les conventions collectives.
- Génération de réponses contextuelles via le modèle Llama-3.3-70b (Groq).
- Interface de chat intuitive sous Streamlit.
- Support complet de l'encodage UTF-8 pour le français et l'arabe.

## Installation

1. Cloner le projet :
   cd tunisian-legal-rag

2. Installer les bibliothèques nécessaires :
   pip install streamlit langchain-groq langchain-huggingface langchain-chroma python-dotenv sentence-transformers

3. Configuration :
   Créer un fichier .env à la racine du projet et y ajouter votre clé API :
   GROQ_API_KEY=votre_cle_ici

## Utilisation

1. Préparation de la base de données (si nouveaux documents) :
   python src/database.py

2. Lancement de l'application :
   python -m streamlit run src/app.py

## Structure des dossiers
- src/app.py : Interface utilisateur.
- src/engine.py : Moteur de recherche et de génération.
- src/database.py : Script d'indexation des PDF.
- data/ : Contient les sources législatives (PDF).
- vector_db/ : Base de données vectorielle générée.

## Clause de non-responsabilité
Cet outil est un prototype expérimental. Les informations fournies ne constituent pas un avis juridique formel. Consultez toujours un professionnel du droit pour toute situation contractuelle réelle.
👨‍💻 Author
Ahmed Baccari
2nd Year Computer Engineering Student