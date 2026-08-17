from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy import text

from app import models
from app.config import settings
from app.database import Base, engine
from app.routers import billing
from app.routers import denominations
from app.routers import products
from app.routers import purchases
from app.routers.csv import router as csv_router


app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    description="Billing System Mini Task",
)


Base.metadata.create_all(bind=engine)


templates = Jinja2Templates(
    directory="app/templates"
)


# -------------------------------------------------
# Billing Page
# -------------------------------------------------

@app.get(
    "/billing-page",
    response_class=HTMLResponse,
)
def billing_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="billing.html",
        context={
            "request": request,
        },
    )
@app.get(
    "/bill-result",
    response_class=HTMLResponse,
)
def bill_result(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="bill_result.html",
        context={
            "request": request,
        },
    )
@app.get(
    "/purchases-page",
    response_class=HTMLResponse,
)
def purchases_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="purchases.html",
        context={
            "request": request,
        },
    )

# -------------------------------------------------
# API Routers
# -------------------------------------------------

app.include_router(products.router)
app.include_router(denominations.router)
app.include_router(purchases.router)
app.include_router(billing.router)
app.include_router(csv_router)


# -------------------------------------------------
# Health Check
# -------------------------------------------------

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": settings.app_name,
    }


# -------------------------------------------------
# Database Test
# -------------------------------------------------

@app.get("/db-test")
def database_test():
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT 1")
        )

        value = result.scalar()

    return {
        "database": "connected",
        "result": value,
    }