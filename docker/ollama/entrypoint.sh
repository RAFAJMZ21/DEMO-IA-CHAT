#!/bin/sh
set -e
echo "Esperando Ollama..."
sleep 5
echo "Descargando modelo llama3.1:8b..."
ollama pull llama3.1:8b || echo "Modelo no disponible, se intentará en runtime"
echo "Ollama listo"
