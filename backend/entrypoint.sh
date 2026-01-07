#!/bin/sh

# Script para asegurar que la base de datos esté disponible antes de iniciar Django

set -e

host="$DB_HOST"
port="$DB_PORT"

# Bucle hasta que el puerto de la base de datos esté abierto
until nc -z "$host" "$port"; do
  >&2 echo "Postgres is unavailable - sleeping"
  sleep 1
done

>&2 echo "Postgres is up - executing command"

# Ejecutar el comando pasado a este script (el comando de docker-compose)
exec "$@"
