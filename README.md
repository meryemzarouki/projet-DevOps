# Flask REST API – Learning Project

A simple REST API built with Flask, created as part of a learning exercise to understand basic backend architecture and API design.

## 🔧 Features

- `GET /users` – Returns a list of all users
- `GET /users/<user_id>` – Returns a specific user by ID
- `POST /users` – Adds a new user (with `name` in request body)
- `PUT /users/<user_id>` – Updates an existing user's name
- `DELETE /users/<user_id>` – Deletes a user by ID
- `GET /` – Returns a health check message: "Flask API is running"

## 🐳 Docker Support

The project includes a basic Dockerfile for containerized deployment.

```bash
docker build -t flask-rest-api .
docker run -p 5000:5000 flask-rest-api
```

## 📂 Project Structure

```
flask_rest_api/
├── app.py              # Main Flask app
├── requirements.txt    # Python dependencies
├── Dockerfile          # For containerization
└── client/             # (Placeholder for frontend or test clients)
```

## 📚 Tech Stack

- Python 3.11
- Flask
- Docker

## ⚠️ Notes

- No real persistence or database – this is a learning-focused mock API.
- Intended as a demonstration of basic REST + Docker concepts.
- API tested using Postman during development.


## 🙋‍♂️ Author

Noam Cohen  
[LinkedIn](https://www.linkedin.com/in/noam-cohen-a7802b275/) 