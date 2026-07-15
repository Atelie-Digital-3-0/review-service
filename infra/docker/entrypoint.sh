set -e

echo "Iniciando o servidor FastAPI..."
# exec uvicorn --host 0.0.0.0 --port 8002 main:app
exec uv run fastapi run main.py