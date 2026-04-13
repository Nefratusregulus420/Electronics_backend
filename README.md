# Electronics Ecommerce Backend

This is the backend for the Electronics Ecommerce website, built with Django and Django REST Framework.

## Setup Instructions

### Prerequisites
- Python 3.10+
- PostgreSQL

### Local Development
1. Clone the repository.
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Create a `.env` file in the root directory and add the following:
   ```env
   DATABASE_URL=your_postgresql_url
   SECRET_KEY=your_secret_key
   DEBUG=True
   ALLOWED_HOSTS=localhost,127.0.0.1
   ```
5. Run migrations:
   ```bash
   python manage.py migrate
   ```
6. Start the development server:
   ```bash
   python manage.py runserver
   ```

## Deployment Instructions

### AWS Deployment (ECS/Fargate)
This project is configured for deployment using AWS CodePipeline and ECS.

1. **Dockerize**: The `Dockerfile` is provided for containerization.
2. **Build**: `buildspec.yml` is used by AWS CodeBuild to build and push the image to ECR.
3. **Deploy**: Use AWS ECS with Fargate to run the container. Ensure environment variables are set in the Task Definition.

### Security Features
- **Database Health Check**: Middleware included to handle connectivity issues gracefully.
- **SQLi/XSS Detection**: Security middleware to detect and block malicious payloads.
- **Rate Limiting**: Integrated rate limiting for sensitive endpoints.

## API Documentation
- `/api/auth/register/` - User registration
- `/api/auth/login/` - User login (JWT based)
- `/api/auth/profile/` - User profile
- `/api/products/` - Product listings
- `/api/cart/` - Cart management
