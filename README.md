# MonitorSGC - Sistema de Monitoreo de Servicios

Este proyecto es una aplicación full-stack para monitorear el estado de servicios web (URLs/IPs), notificar sobre fallos y visualizar el estado y los incidentes a través de un dashboard.

## Stack Tecnológico

- **Backend**: Django, Django REST Framework
- **Frontend**: React (Vite), Material-UI
- **Base de Datos**: PostgreSQL
- **Tareas Asíncronas**: Celery, Redis
- **Contenerización**: Docker, Docker Compose

## Estructura del Proyecto

```
/
├── backend/            # Proyecto Django
├── frontend/           # Proyecto React
├── .env.dev            # Variables de entorno para desarrollo
├── docker-compose.yml  # Orquestación de servicios
└── README.md
```

## Configuración y Puesta en Marcha

### Prerrequisitos

- Docker y Docker Compose instalados.
- Un bot de Telegram y un Chat ID (opcional, para notificaciones).

### Pasos

1.  **Clonar el repositorio (si aplica)**
    ```bash
    git clone <url-del-repositorio>
    cd MonitorSGC
    ```

2.  **Configurar Variables de Entorno**
    - Copia el archivo `.env.dev` o renómbralo.
    - Edita `.env.dev` y añade tus credenciales, especialmente para Telegram:
      ```
      TELEGRAM_BOT_TOKEN='TU_TOKEN_DE_TELEGRAM'
      TELEGRAM_CHAT_ID='TU_CHAT_ID'
      ```

3.  **Construir y Levantar los Contenedores**
    - Ejecuta el siguiente comando desde la raíz del proyecto. La primera vez puede tardar varios minutos en construir las imágenes y descargar las dependencias.
    ```bash
    docker-compose up --build
    ```

4.  **Crear un Superusuario (Django)**
    - Una vez que los contenedores estén en ejecución, abre otra terminal y ejecuta:
    ```bash
    docker-compose exec backend python manage.py createsuperuser
    ```
    - Sigue las instrucciones para crear tu cuenta de administrador.

5.  **Acceder a la Aplicación**
    - **Frontend (React)**: [http://localhost:5173](http://localhost:5173)
    - **Backend (Django API)**: [http://localhost:8000/api/v1/](http://localhost:8000/api/v1/)
    - **Admin de Django**: [http://localhost:8000/admin/](http://localhost:8000/admin/)

## Uso

1.  **Iniciar Sesión**: Accede a [http://localhost:5173](http://localhost:5173) y haz login con las credenciales del superusuario que creaste.
2.  **Añadir Objetivos de Monitoreo**:
    - Como admin/superuser, ve al Admin de Django: [http://localhost:8000/admin/](http://localhost:8000/admin/).
    - En la sección "MONITOR", añade nuevos "Monitor Targets". Celery Beat los recogerá automáticamente para empezar a monitorearlos.
    - *Nota: La interfaz para gestionar esto desde React aún es un ejemplo y debe ser implementada.*
3.  **Ver el Dashboard**: En el frontend, el dashboard mostrará los servicios y su estado (Online/Offline) y una lista de los incidentes registrados.

## Roles de Usuario (RBAC)

- **Superusuario**: Acceso total. Creado a través de la línea de comandos.
- **Administrator**: Puede gestionar usuarios y objetivos de monitoreo.
- **Technician**: Puede ver el dashboard y marcar incidentes como "resueltos".
- **Analyst**: Acceso de solo lectura al dashboard y los reportes.

Para asignar roles, crea usuarios en el Admin de Django y asigna el rol correspondiente en su perfil.
