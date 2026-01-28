from sqlalchemy.orm import Session
from db import engine, SessionLocal
from models import Base, Knowledge
from embeddings import get_embedding
import random


Base.metadata.create_all(engine)
print("Knowledge table created.")


sample_data = [
    "Refunds are allowed within 14 days.",
    "A receipt is required for refunds.",
    "Support hours are from 9am to 5pm.",
    "Shipping usually takes 3–5 business days for local orders.",
    "International shipping can take 10–15 business days.",
    "For password resets, go to your account settings and click 'Reset password'.",
    "Your account information can be updated under 'Profile Settings'.",
    "We accept payments via credit card, PayPal, and bank transfer.",
    "The company was founded in 2015.",
    "Our head office is located in Cairo, Egypt.",
    "We have another office in Alexandria, Egypt.",
    "To track your order, visit the 'Orders' page and click 'Track Order'.",
    "You can cancel your order within 24 hours of placement.",
    "For warranty claims, a valid receipt and warranty card are required.",
    "Our software supports Windows, MacOS, and Linux operating systems.",
    "Users must be at least 13 years old to create an account.",
    "We provide a free trial period of 7 days for new users.",
    "The premium subscription includes additional features like analytics and reporting.",
    "Contact support via email at support@example.com for urgent issues.",
    "Our privacy policy ensures that your data is never shared with third parties without consent."
]

with SessionLocal() as session:
    for line in sample_data:
        # Option 1: real embedding from OpenAI
        # embedding = get_embedding(line)
        # Option 2: random embedding for testing
        embedding = [random.random() for _ in range(1536)]
        session.add(Knowledge(content=line, embedding=embedding))
    session.commit()

print("Sample data inserted successfully.")
