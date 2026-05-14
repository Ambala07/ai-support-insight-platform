from fastapi import FastAPI, Depends, UploadFile, File
from sqlalchemy.orm import Session

import pandas as pd

from database import SessionLocal, engine
from models import Base

from crud import (
    create_ticket,
    get_all_tickets
)

from ai_pipeline import (
    categorize_ticket,
    analyze_sentiment,
    frustration_score,
    generate_response
)

Base.metadata.create_all(bind=engine)

app = FastAPI()


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


@app.get("/")
def home():

    return {
        "message": "AI Support Insight Platform Running"
    }


@app.post("/upload-csv/")
async def upload_csv(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    df = pd.read_csv(file.file)

    for _, row in df.iterrows():

        category = categorize_ticket(row["message"])

        sentiment = analyze_sentiment(
            row["message"]
        )

        frustration = frustration_score(
            row["message"],
            sentiment
        )

        response = generate_response(category)

        ticket_data = {

            "timestamp":
            str(row["timestamp"]),

            "customer_id":
            str(row["customer_id"]),

            "channel":
            str(row["channel"]),

            "message":
            str(row["message"]),

            "agent_reply":
            str(row["agent_reply"]),

            "product":
            str(row["product"]),

            "order_value":
            float(row["order_value"]),

            "customer_country":
            str(row["customer_country"]),

            "resolution_status":
            str(row["resolution_status"]),

            "category":
            category,

            "sentiment":
            sentiment,

            "frustration_score":
            frustration,

            "suggested_response":
            response
        }

        create_ticket(db, ticket_data)

    return {
        "status": "CSV uploaded successfully"
    }


@app.get("/tickets")
def tickets(
    db: Session = Depends(get_db)
):

    return get_all_tickets(db)


@app.get("/insights")
def insights(
    db: Session = Depends(get_db)
):

    tickets = get_all_tickets(db)

    total = len(tickets)

    negative = sum(
        1 for t in tickets
        if t.sentiment == "NEGATIVE"
    )

    categories = {}

    for t in tickets:

        categories[t.category] = (
            categories.get(t.category, 0) + 1
        )

    return {

        "total_tickets":
        total,

        "negative_tickets":
        negative,

        "categories":
        categories
    }