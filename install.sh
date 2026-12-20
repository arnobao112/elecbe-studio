#!/bin/bash
# ElecBE Studio - Script d'installation

set -e

echo "=================================="
echo "  ElecBE Studio - Installation"
echo "=================================="
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 n'est pas installé"
    echo "Installez Python 3.10+ depuis https://python.org"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
echo "✓ Python $PYTHON_VERSION détecté"

# Check Node
if ! command -v node &> /dev/null; then
    echo "❌ Node.js n'est pas installé"
    echo "Installez Node.js 18+ depuis https://nodejs.org"
    exit 1
fi

NODE_VERSION=$(node --version)
echo "✓ Node.js $NODE_VERSION détecté"

# Install backend dependencies
echo ""
echo "📦 Installation des dépendances backend..."
cd backend
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
cd ..
echo "✓ Backend installé"

# Install frontend dependencies
echo ""
echo "📦 Installation des dépendances frontend..."
cd frontend
npm install
cd ..
echo "✓ Frontend installé"

# Create necessary directories
echo ""
echo "📁 Création des dossiers..."
mkdir -p exports examples data
cd backend && mkdir -p data && cd ..
echo "✓ Dossiers créés"

# Create .env from example
if [ ! -f .env ]; then
    cp .env.example .env
    echo "✓ Fichier .env créé"
fi

echo ""
echo "=================================="
echo "  ✅ Installation terminée!"
echo "=================================="
echo ""
echo "Pour démarrer l'application:"
echo "  ./start.sh"
echo ""
