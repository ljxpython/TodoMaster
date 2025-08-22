from fastapi import APIRouter, HTTPException, status
from tortoise.exceptions import IntegrityError
from app.models import User
from app.schemas import UserRegistrationRequest, UserRegistrationResponse, ErrorResponse
from app.utils import hash_password

router = APIRouter(prefix="/auth", tags=["authentication"])


@router.post("/register", 
             response_model=UserRegistrationResponse,
             status_code=status.HTTP_201_CREATED,
             responses={
                 400: {"model": ErrorResponse, "description": "Bad Request"},
                 409: {"model": ErrorResponse, "description": "Email already exists"}
             })
async def register_user(user_data: UserRegistrationRequest):
    """
    Register a new user account.
    
    - **email**: User's email address (must be unique)
    - **password**: User's password (minimum 8 characters)
    - **full_name**: User's full name
    """
    try:
        # Check if user with this email already exists
        existing_user = await User.filter(email=user_data.email).first()
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email already registered"
            )
        
        # Hash the password
        hashed_password = hash_password(user_data.password)
        
        # Create new user
        user = await User.create(
            email=user_data.email,
            hashed_password=hashed_password,
            full_name=user_data.full_name
        )
        
        return UserRegistrationResponse(
            id=user.id,
            email=user.email,
            full_name=user.full_name,
            created_at=user.created_at,
            message="User registered successfully"
        )
        
    except HTTPException:
        # Re-raise HTTP exceptions (like our duplicate email check)
        raise
    except IntegrityError:
        # Handle database constraint violations (e.g., duplicate email)
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered"
        )
    except Exception as e:
        # Log the error for debugging (in production, use proper logging)
        import traceback
        print(f"Unexpected error during registration: {str(e)}")
        print(traceback.format_exc())
        
        # Handle any other unexpected errors
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )