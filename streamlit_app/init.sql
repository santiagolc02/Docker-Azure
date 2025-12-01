CREATE TABLE IF NOT EXISTS predictions (
    id SERIAL PRIMARY KEY,
    passenger_data TEXT NOT NULL,
    prediction TEXT NOT NULL,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
