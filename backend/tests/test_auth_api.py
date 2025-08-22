import pytest
from fastapi.testclient import TestClient
from tortoise.contrib.test import TestCase

from app.main import app
from app.models import User
from app.utils import verify_password


class TestAuthAPI(TestCase):
    """Test cases for authentication API endpoints"""

    def setUp(self):
        self.client = TestClient(app)

    async def test_register_user_success(self):
        """Test successful user registration"""
        user_data = {
            "email": "newuser@example.com",
            "password": "securepassword123",
            "full_name": "New User"
        }
        
        response = self.client.post("/auth/register", json=user_data)
        
        assert response.status_code == 201
        data = response.json()
        
        assert data["email"] == user_data["email"]
        assert data["full_name"] == user_data["full_name"]
        assert "id" in data
        assert "created_at" in data
        assert data["message"] == "User registered successfully"
        
        # Verify user was created in database
        user = await User.get(email=user_data["email"])
        assert user is not None
        assert verify_password(user_data["password"], user.hashed_password)

    async def test_register_user_duplicate_email(self):
        """Test registration with duplicate email returns 409"""
        # Create a user first
        await User.create(
            email="existing@example.com",
            hashed_password="hashedpassword",
            full_name="Existing User"
        )
        
        user_data = {
            "email": "existing@example.com",
            "password": "newpassword123",
            "full_name": "Another User"
        }
        
        response = self.client.post("/auth/register", json=user_data)
        
        assert response.status_code == 409
        data = response.json()
        assert "already registered" in data["detail"].lower()

    def test_register_user_invalid_email(self):
        """Test registration with invalid email format"""
        user_data = {
            "email": "invalid-email",
            "password": "validpassword123",
            "full_name": "Test User"
        }
        
        response = self.client.post("/auth/register", json=user_data)
        
        assert response.status_code == 422  # Validation error

    def test_register_user_short_password(self):
        """Test registration with password too short"""
        user_data = {
            "email": "test@example.com",
            "password": "short",
            "full_name": "Test User"
        }
        
        response = self.client.post("/auth/register", json=user_data)
        
        assert response.status_code == 422  # Validation error

    def test_register_user_empty_full_name(self):
        """Test registration with empty full name"""
        user_data = {
            "email": "test@example.com",
            "password": "validpassword123",
            "full_name": ""
        }
        
        response = self.client.post("/auth/register", json=user_data)
        
        assert response.status_code == 422  # Validation error

    def test_register_user_missing_fields(self):
        """Test registration with missing required fields"""
        user_data = {
            "email": "test@example.com"
            # Missing password and full_name
        }
        
        response = self.client.post("/auth/register", json=user_data)
        
        assert response.status_code == 422  # Validation error

    def test_register_user_extra_whitespace(self):
        """Test registration handles whitespace in full name"""
        user_data = {
            "email": "whitespace@example.com",
            "password": "validpassword123",
            "full_name": "  Whitespace User  "
        }
        
        response = self.client.post("/auth/register", json=user_data)
        
        assert response.status_code == 201
        data = response.json()
        assert data["full_name"] == "Whitespace User"  # Should be trimmed