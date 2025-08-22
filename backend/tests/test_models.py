import pytest
from tortoise.contrib.test import TestCase
from tortoise import Tortoise

from app.models import User
from app.utils import hash_password, verify_password


class TestUserModel(TestCase):
    """Test cases for the User model"""

    async def test_create_user(self):
        """Test creating a user with valid data"""
        user_data = {
            "email": "test@example.com",
            "hashed_password": hash_password("testpassword123"),
            "full_name": "Test User"
        }
        
        user = await User.create(**user_data)
        
        assert user.id is not None
        assert user.email == "test@example.com"
        assert user.full_name == "Test User"
        assert user.hashed_password != "testpassword123"  # Password should be hashed
        assert verify_password("testpassword123", user.hashed_password)
        assert user.created_at is not None
        assert user.updated_at is not None

    async def test_user_email_unique_constraint(self):
        """Test that email uniqueness is enforced"""
        user_data = {
            "email": "unique@example.com",
            "hashed_password": hash_password("password123"),
            "full_name": "First User"
        }
        
        # Create first user
        await User.create(**user_data)
        
        # Try to create second user with same email
        user_data["full_name"] = "Second User"
        
        with pytest.raises(Exception):  # Should raise IntegrityError or similar
            await User.create(**user_data)

    async def test_user_str_representation(self):
        """Test the string representation of User model"""
        user = await User.create(
            email="repr@example.com",
            hashed_password=hash_password("password123"),
            full_name="Repr Test User"
        )
        
        expected_str = f"User(id={user.id}, email=repr@example.com, full_name=Repr Test User)"
        assert str(user) == expected_str

    async def test_user_fields_validation(self):
        """Test that user fields accept valid data"""
        user = await User.create(
            email="valid@example.com",
            hashed_password=hash_password("validpassword123"),
            full_name="Valid User Name",
            avatar_url="https://example.com/avatar.jpg"
        )
        
        assert user.email == "valid@example.com"
        assert user.full_name == "Valid User Name"
        assert user.avatar_url == "https://example.com/avatar.jpg"

    async def test_user_avatar_url_optional(self):
        """Test that avatar_url is optional"""
        user = await User.create(
            email="noavatar@example.com",
            hashed_password=hash_password("password123"),
            full_name="No Avatar User"
        )
        
        assert user.avatar_url is None