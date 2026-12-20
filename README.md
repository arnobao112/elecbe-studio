# ElecBE Studio

**Logiciel professionnel de conception électrique pour installations résidentielles belges.**

ElecBE Studio permet de passer d'une description en langage naturel à un projet électrique structuré comprenant le tableau électrique, le schéma unifilaire, le plan de position, les contrôles réglementaires RGIE et les documents préparatoires.

---

## ⚠️ Avertissements importants

1. **Logiciel en développement** — Cette version (0.1.0) est une base fonctionnelle. Toutes les fonctionnalités ne sont pas encore implémentées.
2. **Règles RGIE non validées** — Les règles réglementaires sont des **placeholders**. Elles demonstrating l'architecture mais ne doivent JAMAIS être utilisées pour des décisions de conformité. Les sources RGIE officielles doivent être importées et validées par un professionnel.
3. **Symboles non validés** — Les symboles électriques sont des représentations de base non validées contre les normes NBN.
4. **Pas un certificat** — Les documents générés ne constituent pas un certificat de conformité officiel.

---

## 📋 Fonctionnalités implémentées (v0.1.0)

### Backend
- ✅ API REST FastAPI complète
- ✅ Models de données SQLAlchemy (Projets, Installations, Tableaux, Circuits, etc.)
- ✅ Moteur de calcul électrique (courant, chute de tension, section de câble)
- ✅ Moteur RGIE (architecture avec règles placeholder non validées)
- ✅ Moteur de dessin SVG (schémas unifilaires, disposition tableau)
- ✅ Base de données SQLite
- ✅ Tests automatisés (Pytest)

### Frontend
- ✅ Interface React + TypeScript + Vite + Tailwind
- ✅ Tableau de bord
- ✅ Gestion des projets (CRUD)
- ✅ Éditeur de schéma unifilaire (génération SVG)
- ✅ Vérifications RGIE (affichage des règles)
- ✅ Notes de calcul (courant, chute de tension)
- ✅ Mode clair/sombre
- ✅ Interface responsive

### Non implémenté (à venir)
- ⏳ Éditeur de tableau électrique interactif
- ⏳ Éditeur de plan de position
- ⏳ Assistant IA (Ollama/Mistral)
- ⏳ Assistant documentaire RAG
- ⏳ Exports PDF, DXF, Excel
- ⏳ Nomenclature et catalogues
- ⏳ Projets de démonstration
- ⏳ Import/export JSON complet
- ⏳ Gestion multi-utilisateurs

---

## 🚀 Installation rapide

### Prérequis
- Python 3.10+
- Node.js 18+
- Git

### Installation

```bash
git clone https://github.com/arnoba112/elecbe-studio.git
cd elecbe-studio
chmod +x install.sh
./install.sh
```

### Démarrage

```bash
chmod +x start.sh
./start.sh
```

L'application sera accessible sur:
- Frontend: http://localhost:5173
- API: http://localhost:8000
- Documentation API: http://localhost:8000/docs

---

## 📁 Structure du projet

```
ElecBE-Studio/
├── backend/
│   ├── api/              # API FastAPI
│   ├── models/           # Models SQLAlchemy
│   ├── database/         # Configuration base de données
│   ├── electrical_engine/ # Moteur de calcul électrique
│   ├── rgie_engine/      # Moteur réglementaire RGIE
│   ├── drawing_engine/   # Moteur de dessin SVG
│   └── tests/            # Tests automatisés
├── frontend/
│   ├── src/
│   │   ├── components/   # Composants React
│   │   ├── pages/        # Pages de l'application
│   │   ├── services/     # Services API
│   │   ├── store/        # State management (Zustand)
│   │   └── types/        # Types TypeScript
│   └── ...
├── regulation/           # Règles RGIE (sources, validées, en attente)
├── symbols/              # Bibliothèque de symboles
├── catalogs/             # Catalogues fabricants
├── examples/             # Projets de démonstration
├── docs/                 # Documentation
├── install.sh            # Script d'installation
├── start.sh              # Script de démarrage
└── README.md
```

---

## 🧮 Moteur de calcul électrique

### Calcul de courant

**Monophasé:** `I = P / (U × cos φ)`

**Triphasé:** `I = P / (√3 × U × cos φ)`

### Chute de tension

**Monophasé:** `ΔU = (2 × L × I × ρ) / S`

**Triphasé:** `ΔU = (√3 × L × I × ρ) / S`

où ρ = 0.0175 Ω·mm²/m (cuivre)

### Sections de câble standards (Belgique)

| Section (mm²) | Ampacité (A) |
|---------------|--------------|
| 1.5 | 16 |
| 2.5 | 20 |
| 4 | 25 |
| 6 | 32 |
| 10 | 50 |
| 16 | 63 |
| 25 | 80 |
| 35 | 100 |
| 50 | 125 |

---

## ✅ Moteur RGIE

Le moteur RGIE fournit l'**architecture** pour la vérification réglementaire.

### Statuts des règles

- `validated` — Règle validée contre les sources officielles
- `non_validated` — Règle placeholder (par défaut)
- `implemented` — Fonction de vérification implémentée
- `not_implemented` — Pas encore implémentée

### États de vérification

- `verified` — Conforme
- `non_compliance` — Non-conformité détectée
- `missing_info` — Information manquante
- `manual_check_required` — Vérification manuelle nécessaire
- `not_applicable` — Non applicable
- `rule_not_implemented` — Règle non implémentée
- `rule_not_validated` — Règle non validée

---

## 🧪 Tests

### Backend

```bash
cd backend
source venv/bin/activate
pytest
```

### Frontend

```bash
cd frontend
npm test
```

---

## 🛠️ Technologies utilisées

| Composant | Technologie |
|-----------|-------------|
| Frontend | React, TypeScript, Vite, Tailwind CSS |
| Backend | Python, FastAPI, SQLAlchemy, Pydantic |
| Base de données | SQLite |
| Tests | Pytest, Vitest |
| Dessin | SVG natif |
| State management | Zustand |

---

## 📄 Licence

Ce projet est en développement. Consultez le fichier LICENSE pour plus d'informations.

---

## 🤝 Contribution

Ce projet est en développement actif. Les contributions sont les bienvenues.

---

## 📞 Support

Pour toute question ou problème, ouvrez une issue sur GitHub.

---

## 📜 Disclaimer légal

ElecBE Studio est un logiciel en développement à des fins éducatives et de démonstration.
Les calculs et vérifications réglementaires ne doivent pas être utilisés sans validation
par un installateur électricien agréé et un organisme de contrôle reconnu en Belgique.
