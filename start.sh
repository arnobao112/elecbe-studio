#!/bin/bash
# ElecBE Studio - Script de démarrage

set -e

 echo "=================================="
echo "  ElecBE Studio - Démarrage"
echo "=================================="
echo ""

# Check if installed
if [ ! -d "backend/venv" ]; then
    echo "❌ Application non installée. Exécutez ./install.sh d'abord."
    exit 1
fi

# Start backend
echo "🚀 Démarrage du backend (port 8000)..."
cd backend
source venv/bin/activate
python -m uvicorn api.main:app --host 0.0.0.0 --port 8000 &
BACKEND_PID=$!
cd ..

# Wait for backend to start
echo "⏳ Attente du backend..."
sleep 3

# Start frontend
echo "🚀 Démarrage du frontend (port 5173)..."
cd frontend
npm run dev &
FRONTEND_PID=$!
cd ..

echo ""
echo "=================================="
echo "  ✅ ElecBE Studio démarré!"
echo "=================================="
echo ""
echo "Frontend: http://localhost:5173"
echo "API:      http://localhost:8000"
echo "Docs API: http://localhost:8000/docs"
echo ""
echo "Appuyez sur Ctrl+C pour arrêter"
echo ""

# Wait for interrupt
trap "kill $BACKEND_PID $FRONTEND_PID; exit" INT
wait
