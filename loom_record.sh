#!/bin/bash
echo " Fly Your Tech - Loom Demo Recording"
echo "======================================"

echo -e "\n 1  STARTING BACKEND..."
cd ~/fly-your-tech-assignment/backend
source venv/bin/activate
python3 -m uvicorn app:app --host 0.0.0.0 --port 8000 --reload &
BACKEND_PID=$!
sleep 3

echo -e "\n Backend running on http://localhost:8000"

echo -e "\n 2  TESTING ALL ENDPOINTS..."
echo -e "\n Health Check:"
curl -s http://localhost:8000/health | python3 -m json.tool

echo -e "\n  Available Tools:"
curl -s http://localhost:8000/tools | python3 -m json.tool

echo -e "\n 3  DEMO ALL 3 TOOLS..."
echo -e "\n Tool 1 - Knowledge Base:"
curl -s -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"What services do you offer?"}' | python3 -m json.tool

echo -e "\n Tool 2 - Lead Management:"
curl -s -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Show me customer leads"}' | python3 -m json.tool

echo -e "\n Tool 3 - Email Scheduler:"
curl -s -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Schedule an email"}' | python3 -m json.tool

echo -e "\n 4 STARTING FRONTEND..."
cd ../frontend
npm run dev &
FRONTEND_PID=$!
sleep 3

echo -e "\n Frontend running on http://localhost:5173"
echo -e "\n Open browser and test:"
echo "1. What services do you offer?"
echo "2. What is your pricing?"
echo "3. Show me customer leads"
echo "4. Schedule a meeting"

echo -e "\n Recording ready! Start Loom and show:"
echo "1. Backend terminal"
echo "2. API testing"
echo "3. Browser chat demo"
echo "4. Code structure"

echo -e "\nPress Ctrl+C to stop"
trap "kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; exit" INT
wait
