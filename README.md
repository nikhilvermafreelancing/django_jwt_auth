# Django JWT Authentication Project

A Django project with JWT (JSON Web Token) authentication using `djangorestframework-simplejwt`.

## Features

- Custom User model with email-based authentication
- JWT token authentication with access and refresh tokens
- Token blacklisting for security
- PostgreSQL database support
- REST API endpoints for user management

## Project Setup

### Prerequisites

- Python 3.8+
- PostgreSQL database
- pip (Python package manager)

### 1. Clone and Navigate to Project

```bash
cd django_jwt_auth
```

### 2. Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Environment Configuration

Create a `.env` file in the project root with the following variables:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
DATABASE_NAME=your_database_name
DATABASE_USER=your_database_user
PASSWORD=your_database_password
HOST=localhost
```

### 5. Database Setup

1. Create a PostgreSQL database
2. Run migrations:

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create Superuser

```bash
python manage.py createsuperuser
```

### 7. Run Development Server

```bash
python manage.py runserver
```

## JWT Token Generation and Usage

### Available Endpoints

- **Token Generation**: `POST /api/token/`
- **Token Refresh**: `POST /api/token/refresh/`
- **Token Verification**: `POST /api/token/verify/`
- **User List**: `GET /accounts/user-list/`

### 1. Generate Access Token

To get an access token, send a POST request to `/api/token/`:

```bash
curl -X POST http://localhost:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "your-email@example.com",
    "password": "your-password"
  }'
```

**Response:**
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

### 2. Using Access Token

Include the access token in the Authorization header:

```bash
curl -X GET http://localhost:8000/accounts/user-list/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN_HERE"
```

### 3. Refresh Token

When the access token expires (15 minutes), use the refresh token:

```bash
curl -X POST http://localhost:8000/api/token/refresh/ \
  -H "Content-Type: application/json" \
  -d '{
    "refresh": "your-refresh-token-here"
  }'
```

### 4. Verify Token

Check if a token is valid:

```bash
curl -X POST http://localhost:8000/api/token/verify/ \
  -H "Content-Type: application/json" \
  -d '{
    "token": "your-token-here"
  }'
```

## JWT Configuration

The JWT settings are configured in `settings.py`:

```python
SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(minutes=15),  # Access token expires in 15 minutes
    "REFRESH_TOKEN_LIFETIME": timedelta(days=7),     # Refresh token expires in 7 days
    "ROTATE_REFRESH_TOKENS": True,                   # Generate new refresh token on refresh
    "BLACKLIST_AFTER_ROTATION": True,                # Blacklist old refresh tokens
    "ALGORITHM": "HS256",                            # JWT algorithm
    "AUTH_HEADER_TYPES": ("Bearer",),                # Authorization header type
}
```

## Custom User Model

The project uses a custom user model (`CustomUser`) with the following fields:

- `id`: Unique identifier (BSON ObjectId)
- `name`: User's full name
- `mobile`: Phone number
- `email`: Email address (used for authentication)
- `is_staff`: Staff status
- `is_active`: Active status
- `date_joined`: Account creation date

## API Endpoints

### Authentication Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/token/` | Generate access and refresh tokens |
| POST | `/api/token/refresh/` | Refresh access token |
| POST | `/api/token/verify/` | Verify token validity |

### User Endpoints

| Method | Endpoint | Description | Authentication |
|--------|----------|-------------|----------------|
| GET | `/accounts/user-list/` | Get list of active users | Required |

## Security Features

1. **Token Blacklisting**: Old refresh tokens are blacklisted after rotation
2. **Short-lived Access Tokens**: 15-minute expiration for access tokens
3. **Long-lived Refresh Tokens**: 7-day expiration for refresh tokens
4. **Email-based Authentication**: Uses email instead of username
5. **Custom User Model**: Extensible user model with additional fields

## Development Workflow

1. **Start Development Server**:
   ```bash
   python manage.py runserver
   ```

2. **Create a User** (via Django admin or API):
   - Access admin panel at `http://localhost:8000/admin/`
   - Or create users programmatically

3. **Generate Tokens**:
   - Use the `/api/token/` endpoint with user credentials

4. **Access Protected Endpoints**:
   - Include the access token in the Authorization header

## Testing with curl

### Complete Authentication Flow

```bash
# 1. Generate tokens
curl -X POST http://localhost:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"email": "admin@example.com", "password": "your-password"}'

# 2. Use access token to access protected endpoint
curl -X GET http://localhost:8000/accounts/user-list/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"

# 3. Refresh token when access token expires
curl -X POST http://localhost:8000/api/token/refresh/ \
  -H "Content-Type: application/json" \
  -d '{"refresh": "YOUR_REFRESH_TOKEN"}'
```

## Troubleshooting

### Common Issues

1. **Database Connection Error**: Ensure PostgreSQL is running and credentials are correct
2. **Migration Errors**: Run `python manage.py makemigrations` and `python manage.py migrate`
3. **Token Expired**: Use refresh token to get a new access token
4. **Authentication Failed**: Check email and password, ensure user is active

### Environment Variables

Make sure all required environment variables are set in your `.env` file:
- `SECRET_KEY`
- `DEBUG`
- `DATABASE_NAME`
- `DATABASE_USER`
- `PASSWORD`
- `HOST`

## Production Deployment

For production deployment:

1. Set `DEBUG=False` in environment variables
2. Use a strong `SECRET_KEY`
3. Configure proper database credentials
4. Set up HTTPS
5. Configure proper `ALLOWED_HOSTS`
6. Use environment-specific settings

## Additional Resources

- [Django REST Framework Documentation](https://www.django-rest-framework.org/)
- [Simple JWT Documentation](https://django-rest-framework-simplejwt.readthedocs.io/)
- [Django Documentation](https://docs.djangoproject.com/) 