# 🎟️ EventHub API

EventHub is a backend REST API built using **Django** and **Django REST Framework (DRF)** for managing events and reservations. The API allows users to browse events, reserve seats, cancel reservations, and filter events and reservations.

---

## 🚀 Features

- Create, Read, Update and Delete (CRUD) Events
- Create Reservations
- Cancel Reservations
- Automatic Seat Deduction on Reservation
- Automatic Seat Restoration on Cancellation
- Event Filtering by Status and Venue
- Reservation Filtering by Event ID
- Request Logging Middleware
- Django Admin Support
- SQLite Database

---

## 🛠️ Technologies Used

- Python 3.x
- Django
- Django REST Framework (DRF)
- SQLite
- Git & GitHub

---

## 📁 Project Structure

```text
eventhub/
│
├── manage.py
├── requirements.txt
├── README.md
├── db.sqlite3
│
├── eventhub/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
└── events/
    ├── migrations/
    ├── admin.py
    ├── apps.py
    ├── middleware.py
    ├── models.py
    ├── serializers.py
    ├── tests.py
    ├── urls.py
    └── views.py
```

---

# ⚙️ Installation

## 1. Clone the repository

```bash
git clone https://github.com/Rajeev-Prajapati/EventHub-Project.git
```

## 2. Navigate to the project

```bash
cd EventHub-Project
```

## 3. Create a Virtual Environment

Windows

```bash
python -m venv venv
```

Activate

```bash
venv\Scripts\activate
```

## 4. Install dependencies

```bash
pip install -r requirements.txt
```

## 5. Apply migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

## 6. Run the development server

```bash
python manage.py runserver
```

Server runs at

```
http://127.0.0.1:8000/
```

---

# 📌 API Endpoints

## Event APIs

### Create Event

**POST**

```
/api/events/
```

### List Events

**GET**

```
/api/events/
```

### Get Event by ID

**GET**

```
/api/events/{id}/
```

### Update Event

**PUT**

```
/api/events/{id}/
```

### Delete Event

**DELETE**

```
/api/events/{id}/
```

### Filter Events by Status

**GET**

```
/api/events/?status=upcoming
```

### Filter Events by Venue

**GET**

```
/api/events/?venue=bangalore
```

---

## Reservation APIs

### Create Reservation

**POST**

```
/api/reservations/
```

### List Reservations

**GET**

```
/api/reservations/
```

### Get Reservation by ID

**GET**

```
/api/reservations/{id}/
```

### Delete Reservation

**DELETE**

```
/api/reservations/{id}/
```

### Cancel Reservation

**POST**

```
/api/reservations/{id}/cancel/
```

### Filter Reservations by Event

**GET**

```
/api/reservations/?event_id=1
```

---

# 🧪 Sample Request

## Create Event

```json
{
    "title": "PyCon India 2025",
    "venue": "NIMHANS Convention Centre, Bangalore",
    "date": "2025-09-20",
    "total_seats": 500,
    "available_seats": 500,
    "status": "upcoming"
}
```

---

## Reserve Seats

```json
{
    "event": 1,
    "attendee_name": "Priya Sharma",
    "attendee_email": "priya@example.com",
    "seats_reserved": 2
}
```

---

## Cancel Reservation

```
POST /api/reservations/1/cancel/
```

No request body is required.

---

# ✅ Testing Checklist

- Create an Event
- List all Events
- Filter Events by Status
- Filter Events by Venue
- Create Reservation
- Verify Seats are Deducted
- Test Overbooking (400 Bad Request)
- Cancel Reservation
- Verify Seats are Restored
- Filter Reservations by Event ID
- Verify Middleware Logs

---

# 📸 Postman Screenshots

The project includes testing for:

- Successful Event Creation
- Successful Reservation (201 Created)
- Overbooking Error (400 Bad Request)
- Successful Reservation Cancellation

---

# 📝 Design Decision

The reservation logic is implemented inside the `ReservationSerializer.create()` method. When a reservation is successfully created, the available seats for the selected event are immediately reduced before saving the reservation. Similarly, the custom `cancel` action restores the reserved seats and updates the reservation status to `cancelled`.

This approach keeps the business logic centralized within the API layer, making the code easier to maintain and ensuring that seat availability remains consistent throughout the reservation process.

---

# 👨‍💻 Author

**Rajeev Prajapati**

GitHub: https://github.com/Rajeev-Prajapati
