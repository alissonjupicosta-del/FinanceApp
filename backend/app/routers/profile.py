from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.deps import get_current_user
from app.schemas.profile import ProfileResponse, ProfileUpdate
from app.schemas.user import UserResponse
from app.services.profile_service import get_profile, update_profile

router = APIRouter(prefix="/profile", tags=["profile"])

@router.get("", response_model=ProfileResponse)
def read_profile(current_user: UserResponse = Depends(get_current_user), db: Session = Depends(get_db)):
    return get_profile(db, current_user.id)

@router.put("", response_model=ProfileResponse)
def edit_profile(profile_update: ProfileUpdate, current_user: UserResponse = Depends(get_current_user), db: Session = Depends(get_db)):
    return update_profile(db, current_user.id, profile_update)
