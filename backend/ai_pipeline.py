from textblob import TextBlob

categories = {

    "refund": [
        "refund",
        "money back",
        "return"
    ],

    "shipping": [
        "shipping",
        "delivery",
        "late package"
    ],

    "payment": [
        "payment",
        "transaction",
        "card"
    ],

    "damaged_product": [
        "broken",
        "damaged",
        "cracked"
    ],

    "login_issue": [
        "login",
        "password",
        "account"
    ]
}


def categorize_ticket(message):

    message = message.lower()

    for category, keywords in categories.items():

        for keyword in keywords:

            if keyword in message:
                return category

    return "other"


def analyze_sentiment(message):

    analysis = TextBlob(message)

    polarity = analysis.sentiment.polarity

    if polarity > 0:
        return "POSITIVE"

    elif polarity < 0:
        return "NEGATIVE"

    else:
        return "NEUTRAL"


def frustration_score(message, sentiment):

    score = 0

    escalation_words = [
        "angry",
        "terrible",
        "worst",
        "again",
        "frustrated"
    ]

    for word in escalation_words:

        if word in message.lower():
            score += 2

    if sentiment == "NEGATIVE":
        score += 5

    return score


def generate_response(category):

    responses = {

        "refund":
        "We apologize for the inconvenience. Your refund request is being processed.",

        "shipping":
        "We are sorry for the delay. Our logistics team is checking your shipment.",

        "payment":
        "We understand your payment issue. Please retry or verify your payment method.",

        "damaged_product":
        "We regret the damaged product issue. We can arrange a replacement.",

        "login_issue":
        "Please reset your password using the Forgot Password option.",

        "other":
        "Thank you for contacting support. Our team will assist you shortly."
    }

    return responses.get(category, responses["other"])