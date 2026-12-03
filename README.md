# Sistema de Gestión Agrícola - Ministerio de Agricultura

## Descripción
Plataforma web para la gestión de productores, tierras e incidencias agrícolas.

## Tecnologías
*   Backend: Django
*   Base de Datos: PostgreSQL
*   Frontend: Tailwind CSS + Jinja2

## Estructura de Datos
*   **Usuarios:** Autenticación nativa + Perfil (Rol y Cédula única).
*   **Tierras:** Fincas con validación de hectáreas (>0.01).
*   **Incidencias:** Reportes con clasificación de tipos y estados.

## Seguridad
*   Rutas protegidas con `@login_required`.
*   Validación de correos duplicados.
*   Filtro de datos por rol (Productores solo ven sus datos).

## Instalación
1. Clonar el repositorio.
2. Crear entorno virtual: `python -m venv venv`
3. Instalar dependencias: `pip install -r requirements.txt`
4. Configurar base de datos PostgreSQL.
5. Ejecutar migraciones: `python manage.py migrate`
6. Iniciar servidor: `python manage.py runserver`