from django.db import connections
from django.db.utils import OperationalError
from django.http import JsonResponse
import logging

logger = logging.getLogger(__name__)

class DatabaseHealthCheckMiddleware:
    """
    Middleware to handle database connectivity issues gracefully.
    """
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        try:
            # Check if default database connection is working
            connections['default'].ensure_connection()
        except OperationalError as e:
            logger.error(f"Database connection error: {e}")
            return JsonResponse({
                "status": "error",
                "message": "Service temporarily unavailable due to database connectivity issues. Please try again later."
            }, status=503)
        except Exception as e:
            logger.error(f"Unexpected error during database health check: {e}")
            # We don't block other errors here, let Django handle them or other middleware
            pass

        return self.get_response(request)
