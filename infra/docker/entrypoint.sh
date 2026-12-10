set -e

echo "Iniciando o servidor FastAPI..."
# exec uvicorn --host 0.0.0.0 --port 8002 main:app
exec uv run uvicorn main:app --host 0.0.0.0 --port "${PORT:-8002}"
