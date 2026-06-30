"""Review routes."""

from fastapi import APIRouter, Depends, status

from backend.app.api.deps import get_current_user, get_review_service
from backend.app.models.user import User
from backend.app.schemas.review import ReviewCreate, ReviewRead
from backend.app.services.review_service import ReviewService

router = APIRouter(tags=["Reviews"])


@router.post(
    "/reviews",
    summary="Create review",
    description="Leave a rating and text review for a venue.",
    response_model=ReviewRead,
    status_code=status.HTTP_201_CREATED,
)
def create_review(
    payload: ReviewCreate,
    current_user: User = Depends(get_current_user),
    service: ReviewService = Depends(get_review_service),
) -> ReviewRead:
    """Create a review for the current user."""

    return ReviewRead.model_validate(service.create_review(current_user.id, payload))


@router.get(
    "/venues/{venue_id}/reviews",
    summary="List venue reviews",
    description="Return all reviews written for the specified venue.",
    response_model=list[ReviewRead],
)
def list_reviews(venue_id: int, service: ReviewService = Depends(get_review_service)) -> list[ReviewRead]:
    """Return reviews for a venue."""

    return [ReviewRead.model_validate(review) for review in service.list_reviews(venue_id)]
