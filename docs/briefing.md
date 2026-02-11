# Hotel Reservation System - Training Project

## Project context

This project simulates a real hotel reservation system built with microservices architecture. The goal is to practice fundamental concepts of modern backend development: inter-service communication, data persistence, containerization, and architectural best practices.

The system consists of two independent applications:

**Provider API**: Simulates an external hotel provider service. Returns hardcoded data about hotels and available rooms.

**Client API**: Acts as an intermediary between end users and the provider. Queries hotel information, manages bookings, and persists them to a database.

## Learning objectives

- HTTP communication between independent services
- REST API development with Django
- Docker container management and inter-container communication
- Database migrations
- Data model design
- Hexagonal architecture and domain separation
- Environment variable configuration

## Tech stack

- **Python 3.x** with **Django**
- **Docker** and **Docker Compose**
- **SQLite** as database
- HTTP communication between services

## General architecture

```mermaid
flowchart LR
    User[User] --> Client[Client API]
    Client --> Provider[Provider API]
    Client --> DB[(SQLite)]
```

Users interact only with the Client API. It consumes the Provider API to obtain hotel and room information, and persists bookings in its own database.

---

## Milestone 1: Provider API - Simulated external service

**Objective**: Create REST service that simulates a hotel provider with hardcoded data.

### Phases

**1. Initial setup**

Create Django project inside a Docker container. The container must expose a port accessible from the host and from other containers.

**2. Endpoint GET /hotels**

Return complete list of hotels. Each hotel must include: id, name, city, brief description.

**3. Endpoint GET /hotels/{hotel_id}**

Return detailed hotel information: same fields as listing plus extended description, hotel services, and complete list of available rooms. Each room includes: id, number, type, capacity, price per night.

**4. Endpoint POST /bookings**

Simulate booking confirmation. Receives booking data and returns confirmation with a generated booking_id. Does not persist anything, just returns simulated response.

**5. Validation**

Endpoints accessible from outside the container, correct JSON responses with consistent hardcoded data.

### Deliverable

Docker container with REST API running on exposed port. Dockerfile and requirements.txt included in repository.

---

## Milestone 2: Client API - Provider queries

**Objective**: Application that acts as intermediary between end user and external provider.

### Phases

**1. Initial setup**

Django project in separate Docker container from provider. Folder architecture following domain separation principles.

**2. Communication configuration**

Environment variables for provider URL. HTTP client configured to make calls to external service.

**3. Endpoint GET /hotels**

Call corresponding provider endpoint, receive data and return it to client. Optionally apply transformations or data enrichment.

**4. Endpoint GET /hotels/{hotel_id}/rooms**

Call provider detail, process response and return available room information for requested hotel.

**5. Validation**

Inter-container communication working correctly. Client API responds with data obtained from Provider.

### Deliverable

Second container successfully communicating with provider. Code architecture organized by domains or layers.

---

## Milestone 3: Reservation system - Persistence

**Objective**: Allow creating and querying bookings by storing them in database.

### Phases

**1. Data model**

Design booking model including: hotel_id, room_id, check-in date, check-out date, number of guests, booking status, creation timestamps.

**2. Database migration**

Create Django migration that generates table in SQLite. Execute migration inside container.

**3. Endpoint POST /bookings**

Receive booking data from user, call provider's booking endpoint to simulate it, persist booking in local database with received data.

**4. Endpoint GET /bookings**

Retrieve all bookings stored in database and return them in JSON format.

**5. Validation**

Bookings saving correctly in SQLite. Queries returning persisted data. Verify data survives container restarts.

### Deliverable

Complete system with working persistence. SQLite database with bookings table created via migration.

---

## Milestone 4: Complete orchestration

**Objective**: Integrated system deployable with a single command.

### Phases

**1. Volumes**

Configure volume for SQLite persistence across container restarts. Data must survive `docker-compose down`.

**2. Documentation**

README with clear startup instructions, list of available endpoints, request examples and expected responses.

### Deliverable

Running `docker-compose up` brings up entire functional system. Single command to start or stop all infrastructure.

---

## Hardcoded data - Provider API

### GET /hotels - Expected response

```json
{
  "hotels": [
    {
      "id": "hotel_001",
      "name": "Hotel Plaza Mayor",
      "city": "Madrid",
      "description": "Centrally located hotel in the heart of Madrid"
    },
    {
      "id": "hotel_002",
      "name": "Hotel Ritz Barcelona",
      "city": "Barcelona",
      "description": "Luxury and elegance facing the Mediterranean Sea"
    },
    {
      "id": "hotel_003",
      "name": "Hotel Alhambra Palace",
      "city": "Granada",
      "description": "Privileged views of the Alhambra"
    },
    {
      "id": "hotel_004",
      "name": "Hotel Marqués de Riscal",
      "city": "Elciego",
      "description": "Unique experience in Rioja Alavesa"
    }
  ]
}
```

### GET /hotels/{hotel_id} - Expected response

```json
{
  "id": "hotel_001",
  "name": "Hotel Plaza Mayor",
  "city": "Madrid",
  "description": "Centrally located hotel in the heart of Madrid",
  "extended_description": "Our boutique hotel offers a unique experience in the historic center of Madrid. Steps away from Plaza Mayor, Puerta del Sol and the capital's main museums.",
  "amenities": [
    "Free WiFi",
    "Buffet breakfast",
    "24h gym",
    "24h reception",
    "Room service"
  ],
  "rooms": [
    {
      "id": "room_101",
      "number": "101",
      "type": "single",
      "capacity": 1,
      "price_per_night": 85.00
    },
    {
      "id": "room_102",
      "number": "102",
      "type": "double",
      "capacity": 2,
      "price_per_night": 120.00
    },
    {
      "id": "room_201",
      "number": "201",
      "type": "superior double",
      "capacity": 2,
      "price_per_night": 150.00
    },
    {
      "id": "room_301",
      "number": "301",
      "type": "suite",
      "capacity": 4,
      "price_per_night": 280.00
    }
  ]
}
```

### POST /bookings - Expected request

```json
{
  "hotel_id": "hotel_001",
  "room_id": "room_102",
  "check_in": "2026-03-15",
  "check_out": "2026-03-18",
  "guests": 2
}
```

### POST /bookings - Expected response

```json
{
  "booking_id": "BK789456123",
  "status": "confirmed"
}
```

---

## Additional notes

**Code architecture**: Application of hexagonal architecture concepts, domain separation and SOLID principles is expected. Exact structure is at developer's discretion.

**Error handling**: Implement appropriate HTTP responses for error cases such as hotel not found, invalid booking data, inter-service communication errors.

**Environment variables**: All URLs, ports and configurations must be parameterizable via environment variables, never hardcoded.

**Commits**: Small, descriptive commits after each completed phase are recommended. Pull requests will be reviewed milestone by milestone.