# AI-Powered Customer Support Insight Platform

## Objective

This project analyzes customer support tickets using AI techniques to generate business insights, detect customer sentiment, categorize complaints, and generate suggested responses for support agents.

---

# Technologies Used

## Backend
- FastAPI
- Python
- SQLAlchemy

## Frontend
- Streamlit

## Database
- PostgreSQL

## AI/NLP
- TextBlob Sentiment Analysis
- Rule-Based Categorization

## DevOps
- Docker
- Docker Compose
- GitHub Actions

---

# Features

- Ticket categorization
- Sentiment analysis
- Frustration scoring
- AI-generated support responses
- Dashboard analytics
- Dockerized deployment

---

# AI Choices

The project uses lightweight NLP approaches for efficient inference and low deployment cost.

TextBlob was used for sentiment analysis because:
- fast
- lightweight
- easy deployment

Rule-based categorization was used because:
- interpretable
- simple to maintain
- sufficient for prototype deployment

---

# Data Pipeline

Raw CSV Data
    ↓
Cleaning
    ↓
AI Enrichment
    ↓
Database Storage
    ↓
Dashboard Analytics

---

# Scalability

The backend APIs can be horizontally scaled.

AI processing can be moved into background workers for large-scale deployments.

PostgreSQL provides reliable structured storage.

Docker enables portable deployment across environments.

---

# Business Value

The system helps:
- reduce support costs
- identify recurring issues
- improve customer retention
- prioritize high-frustration customers

---

# Metrics Tracked

- total tickets
- negative sentiment percentage
- issue categories
- frustration score
- unresolved complaints