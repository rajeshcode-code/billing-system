from fastapi import APIRouter, Depends
from fastapi.responses import Response
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.csv_service import generate_purchase_csv


router = APIRouter(
    prefix="/export",
    tags=["Export"],
)


@router.get("/purchases")
def export_purchases(
    db: Session = Depends(get_db),
):
    csv_data = generate_purchase_csv(db)

    return Response(
        content=csv_data,
        media_type="text/csv",
        headers={
            "Content-Disposition": (
                "attachment; filename=purchases.csv"
            )
        },
    )