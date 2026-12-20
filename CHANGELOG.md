# Changelog

Toutes les modifications notables de ElecBE Studio sont documentées dans ce fichier.

## [0.1.0] - 2024-12-20

### Ajouté
- Structure complète du projet (backend + frontend)
- API FastAPI avec endpoints pour projets, installations, tableaux, circuits
- Models SQLAlchemy pour toutes les entités électriques
- Moteur de calcul électrique (courant, chute de tension, section de câble)
- Moteur RGIE avec architecture de règles (placeholders non validés)
- Moteur de dessin SVG pour schémas unifilaires
- Interface React + TypeScript + Vite + Tailwind
- Pages: Dashboard, Projets, Schéma unifilaire, RGIE, Calculs, Paramètres
- Tests automatisés (Pytest pour le backend)
- Scripts d'installation et de démarrage
- Documentation README complète

### Avertissements
- Toutes les règles RGIE sont des placeholders non validés
- Les symboles SVG ne sont pas validés contre les normes NBN
- Plusieurs fonctionnalités sont marquées "en développement"

## [Non publié]

### Prévu
- Éditeur de tableau électrique interactif
- Éditeur de plan de position
- Assistant IA (Ollama/Mistral)
- Assistant documentaire RAG
- Exports PDF, DXF, Excel
- Nomenclature et catalogues
- Projets de démonstration
- Import/export JSON complet
