from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.denomination import Denomination
from app.schemas.denomination import (
    DenominationCreate,
    DenominationResponse,
    DenominationUpdate,
)


router = APIRouter(
    prefix="/denominations",
    tags=["Denominations"],
)


@router.post(
    "/",
    response_model=DenominationResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_denomination(
    denomination_data: DenominationCreate,
    db: Session = Depends(get_db),
):
    existing = db.scalar(
        select(Denomination).where(
            Denomination.value == denomination_data.value
        )
    )

    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Denomination already exists.",
        )

    denomination = Denomination(
        value=denomination_data.value,
        available_count=denomination_data.available_count,
    )

    db.add(denomination)
    db.commit()
    db.refresh(denomination)

    return denomination


@router.get(
    "/",
    response_model=list[DenominationResponse],
)
def get_denominations(
    db: Session = Depends(get_db),
):
    denominations = db.scalars(
        select(Denomination).order_by(
            Denomination.value.desc()
        )
    ).all()

    return denominations


@router.get(
    "/{denomination_id}",
    response_model=DenominationResponse,
)
def get_denomination(
    denomination_id: int,
    db: Session = Depends(get_db),
):
    denomination = db.get(
        Denomination,
        denomination_id,
    )

    if not denomination:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Denomination not found.",
        )

    return denomination


@router.put(
    "/{denomination_id}",
    response_model=DenominationResponse,
)
def update_denomination(
    denomination_id: int,
    denomination_data: DenominationUpdate,
    db: Session = Depends(get_db),
):
    denomination = db.get(
        Denomination,
        denomination_id,
    )

    if not denomination:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Denomination not found.",
        )

    denomination.available_count = (
        denomination_data.available_count
    )

    db.commit()
    db.refresh(denomination)

    return denomination


@router.delete(
    "/{denomination_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_denomination(
    denomination_id: int,
    db: Session = Depends(get_db),
):
    denomination = db.get(
        Denomination,
        denomination_id,
    )

    if not denomination:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Denomination not found.",
        )

    db.delete(denomination)
    db.commit()

    return None