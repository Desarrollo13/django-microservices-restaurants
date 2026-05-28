# Restaurant Microservices

Microservices architecture built with Django REST Framework, Docker, PostgreSQL, JWT Authentication and NGINX API Gateway.

## Architecture

```text
Client
   ↓
NGINX API Gateway
   ↓
--------------------------------
users-service
orders-service
```

## Features

* Django REST Framework
* JWT Authentication
* Dockerized services
* PostgreSQL databases
* NGINX API Gateway
* Inter-service communication
* REST APIs
* Distributed architecture

## Services

### users-service

Responsible for:

* User registration
* Authentication
* JWT token generation
* User information

### orders-service

Responsible for:

* Orders management
* JWT validation
* Communication with users-service

## Technologies

* Python
* Django
* Django REST Framework
* PostgreSQL
* Docker
* Docker Compose
* NGINX
* JWT

## Run Project

### Build containers

```bash
docker compose up --build
```

### Run migrations

```bash
docker compose exec users_service python manage.py migrate

docker compose exec orders_service python manage.py migrate
```

## API Gateway

```text
http://127.0.0.1:9000
```

## Example Endpoints

### Register User

```text
POST /api/users/api/register/
```

### Login

```text
POST /api/users/api/token/
```

### Create Order

```text
POST /api/orders/
```

### Get Orders

```text
GET /api/orders/
```

## Concepts Applied

* Microservices
* Distributed systems
* Service-to-service communication
* JWT authentication
* API Gateway pattern
* Docker containers
* REST architecture
