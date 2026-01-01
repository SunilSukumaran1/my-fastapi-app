# FastAPI Project Template

A production-ready FastAPI project template with JWT authentication, request validation, structured architecture, and comprehensive testing setup.

## 🎯 Project Goals

This template demonstrates:
- **Clean Architecture**: Organized folder structure following best practices
- **JWT Authentication**: Secure token-based authentication system
- **Request Validation**: Pydantic models with custom validators
- **Error Handling**: Global exception middleware and custom error responses
- **Testing**: Comprehensive test suite with pytest
- **Docker Support**: Containerized deployment ready
- **Type Safety**: Full type hints throughout the codebase

## 📁 Project Structure

```
my-fastapi-app/
├── app/
│   ├── main.py                 # Application entry point
│   ├── config.py               # Configuration settings
│   ├── auth/                   # Authentication module
│   │   ├── __init__.py
│   │   ├── auth_bearer.py      # JWT Bearer authentication
│   │   ├── auth_handler.py     # Token generation & validation
│   │   ├── deps.py             # Authentication dependencies
│   │   └── routes_auth.py      # Auth endpoints (login, etc.)
│   ├── core/                   # Core functionality
│   │   ├── __init__.py
│   │   ├── middleware.py       # Global exception middleware
│   │   ├── exceptions.py       # Custom exceptions
│   │   └── handlers.py         # Exception handlers
│   ├── schema/                 # Pydantic schemas
│   │   └── users.py            # User validation models
│   └── users/                  # Users module
│       ├── __init__.py
│       ├── routes_users.py     # User endpoints
│       └── service.py          # Business logic
├── tests/
│   ├── conftest.py             # Pytest configuration
│   └── test_users.py           # User endpoint tests
├── DockerFile                  # Docker configuration
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## 🏗️ Architecture Highlights

### Modular Design
- **Separation of Concerns**: Each module handles specific functionality
- **Routers**: Organized by feature/domain (auth, users, etc.)
- **Services**: Business logic separated from route handlers
- **Schemas**: Centralized validation models

### Authentication Flow
1. User sends credentials to `/auth/login`
2. Server validates and returns JWT token
3. Client includes token in `Authorization: Bearer <token>` header
4. Protected routes verify token using `JWTBearer` dependency

### Validation Strategy
- **Pydantic Models**: Automatic request/response validation
- **Custom Validators**: Field-level validation with `@field_validator`
- **Type Safety**: Full type hints for IDE support

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- pip or poetry for dependency management

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd my-fastapi-app
   ```

2. **Create virtual environment**
   ```bash
   python -m venv .venv
   ```

3. **Activate virtual environment**
   
   Windows (PowerShell):
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```
   
   Windows (CMD):
   ```cmd
   .venv\Scripts\activate.bat
   ```
   
   Linux/Mac:
   ```bash
   source .venv/bin/activate
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

**Development Server**
```bash
uvicorn app.main:app --reload
```

**Production Server**
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

**Using Docker**
```bash
docker build -t fastapi-app .
docker run -p 8000:8000 fastapi-app
```

### Access the API
- **API Docs (Swagger)**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/openapi.json

## 🔐 Authentication

### Login
```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=admin&password=admin123"
```

Response:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### Using Protected Endpoints
```bash
curl -X GET "http://localhost:8000/users/getUserDetails" \
  -H "Authorization: Bearer <your-token>"
```

## ✅ Request Validation

### User Creation Schema
```python
class UserCreate(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    email: str = Field(...)
    password: str = Field(..., min_length=8)

    @field_validator('username')
    def validate_username(cls, v):
        if ' ' in v:
            raise ValueError('Username must not contain spaces')
        return v
    
    @field_validator('email')
    def validate_email(cls, v):
        email_regex = r'^[\w\.-]+@[\w\.-]+\.\w{2,4}$'
        if not re.fullmatch(email_regex, v):
            raise ValueError('Invalid email format')
        return v
```

Invalid requests automatically return 422 status with detailed error messages.

## 🧪 Testing

### Running Tests

**All tests**
```bash
pytest
```

**With verbose output**
```bash
pytest -v
```

**Specific test file**
```bash
pytest tests/test_users.py
```

**Specific test function**
```bash
pytest tests/test_users.py::test_get_user_details_success
```

**With coverage**
```bash
pytest --cov=app --cov-report=html
```

### Test Structure
- **Fixture-based setup**: Using `conftest.py` for shared configuration
- **Mocked dependencies**: Tests isolated from external dependencies
- **Test client**: FastAPI's `TestClient` for integration testing
- **Monkeypatch**: Service layer mocking for unit tests

## 📦 Key Dependencies

| Package | Purpose |
|---------|---------|
| `fastapi` | Modern, fast web framework |
| `uvicorn` | ASGI server |
| `pydantic` | Data validation using Python type hints |
| `python-jose` | JWT token generation and validation |
| `passlib` | Password hashing |
| `bcrypt` | Secure password hashing algorithm |
| `pytest` | Testing framework |
| `httpx` | HTTP client (used by TestClient) |

## 🔧 Configuration

Edit `app/config.py` for application settings:

```python
SECRET_KEY = "your_secret_key_here"  # Change in production!
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30
```

**⚠️ Important**: Use environment variables for sensitive configuration in production:
```python
import os
SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key")
```

## 🛡️ Security Best Practices

1. **Change SECRET_KEY**: Use a strong, random secret key in production
2. **HTTPS Only**: Deploy behind HTTPS in production
3. **Password Hashing**: Uses bcrypt for secure password storage
4. **Token Expiration**: JWT tokens expire after 30 minutes (configurable)
5. **Input Validation**: All inputs validated through Pydantic models
6. **Error Handling**: Sensitive error details hidden from clients

## 📝 API Endpoints

### Authentication
- `POST /auth/login` - User login (returns JWT token)

### Users (Protected)
- `GET /users/getUserDetails` - Get current user details
- `POST /users/createUser` - Create new user
- `GET /users/error` - Demo error handling

## 🐳 Docker Deployment

Build and run the container:
```bash
docker build -t my-fastapi-app .
docker run -d -p 8000:8000 --name fastapi-container my-fastapi-app
```

View logs:
```bash
docker logs fastapi-container
```

Stop container:
```bash
docker stop fastapi-container
```

## 🌱 Future Enhancements

- [ ] Database integration (PostgreSQL/MySQL)
- [ ] SQLAlchemy ORM models
- [ ] Alembic migrations
- [ ] CORS configuration
- [ ] Rate limiting
- [ ] Logging configuration
- [ ] Environment-based settings
- [ ] CI/CD pipeline
- [ ] API versioning
- [ ] Async database operations
- [ ] Redis caching
- [ ] WebSocket support

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 💡 Tips & Best Practices

### Code Organization
- Keep routes thin - move business logic to services
- Use dependency injection for database sessions, configs, etc.
- Separate schemas for request/response models
- Group related endpoints in routers

### Testing
- Test business logic separately from API endpoints
- Use fixtures for common test setup
- Mock external dependencies
- Aim for high test coverage on critical paths

### Performance
- Use async/await for I/O operations
- Implement connection pooling for databases
- Cache frequently accessed data
- Use background tasks for long operations

### Development Workflow
```bash
# Activate environment
.\.venv\Scripts\Activate.ps1

# Run with auto-reload
uvicorn app.main:app --reload

# Run tests on file changes
pytest-watch

# Format code
black app/ tests/

# Lint code
ruff check app/ tests/
```

## 📚 Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [JWT Best Practices](https://tools.ietf.org/html/rfc8725)
- [Python Type Hints](https://docs.python.org/3/library/typing.html)

---

**Happy Coding! 🚀**

For questions or issues, please open an issue on GitHub.
