# Archivo Dockerfile para el backend (Django)

# Usar una imagen base de Python
FROM python:3.9-slim-bullseye

# Establecer variables de entorno
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Instalar dependencias del sistema
RUN apt-get update \
  && apt-get -y install netcat-traditional \
  && apt-get clean

# Crear y establecer el directorio de trabajo
WORKDIR /app

# Instalar dependencias de Python
COPY requirements.txt /app/
RUN pip install --upgrade pip
RUN pip install -r requirements.txt

# Copiar el código de la aplicación
COPY . /app/

# Exponer el puerto
EXPOSE 8000

# Script de entrada
ENTRYPOINT ["/app/entrypoint.sh"]

