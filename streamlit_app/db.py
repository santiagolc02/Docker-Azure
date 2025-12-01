from sqlalchemy import create_engine, Column, Integer, Text, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime
import os

DATABASE_URL = (
    f"postgresql://{os.getenv('POSTGRES_USER')}:{os.getenv('POSTGRES_PASSWORD')}"
    f"@{os.getenv('POSTGRES_HOST')}:{os.getenv('POSTGRES_PORT')}/"
    f"{os.getenv('POSTGRES_DB')}"
)

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()

class Prediction(Base):
    __tablename__ = "predictions"

    id = Column(Integer, primary_key=True, index=True)
    passenger_data = Column(Text)
    prediction = Column(Text)
    timestamp = Column(DateTime, default=datetime.utcnow)

# 🔥 CREA LA TABLA AUTOMÁTICAMENTE SI NO EXISTE
Base.metadata.create_all(engine)


def insert_prediction(passenger_data, prediction):
    session = SessionLocal()
    entry = Prediction(
        passenger_data=passenger_data,
        prediction=prediction,
        timestamp=datetime.utcnow()
    )
    session.add(entry)
    session.commit()
    session.close()


def get_predictions():
    session = SessionLocal()
    rows = session.query(Prediction).order_by(Prediction.timestamp.desc()).all()
    session.close()
    return rows
