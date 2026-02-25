# Assistant Juridique Tunisien (RAG)

Ce projet est un chatbot intelligent spécialisé dans le droit du travail tunisien. Il utilise la technique du RAG (Retrieval-Augmented Generation) pour extraire des informations précises depuis des documents PDF officiels.

## Fonctionnalités
- Recherche sémantique dans le Code du Travail et les conventions collectives.
- Génération de réponses contextuelles via le modèle Llama-3.3-70b (Groq).
- Interface de chat intuitive sous Streamlit.
- Mise à jour dynamique de la base de connaissances.

## Installation

1. Cloner le projet :
   cd tunisian-legal-rag

2. Installer les bibliothèques nécessaires :
   pip install streamlit langchain-groq langchain-huggingface langchain-chroma python-dotenv sentence-transformers pypdf

3. Configuration :
   Créer un fichier .env à la racine du projet et y ajouter votre clé API :
   GROQ_API_KEY=votre_cle_ici

## Utilisation

1. Initialisation ou mise à jour de la base de données :
   Si vous ajoutez de nouveaux PDF dans le dossier /data, lancez :
   python src/update_db.py

2. Lancement de l'application :
   python -m streamlit run src/app.py

## Structure des dossiers
- src/app.py : Interface utilisateur Streamlit.
- src/engine.py : Logique RAG et connexion au LLM.
- src/update_db.py : Script d'indexation et de mise à jour des PDF.
- data/ : Dossier source pour les documents PDF.
- vector_db/ : Base de données vectorielle locale.

## Clause de non-responsabilité
Cet outil est un prototype expérimental à usage privé. Les informations fournies ne remplacent pas un avis juridique professionnel.