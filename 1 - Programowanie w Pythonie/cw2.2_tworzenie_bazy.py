from sqlalchemy import create_engine, Column, Integer, String, DateTime, Float, Boolean
from sqlalchemy.orm import declarative_base


# Klasa bazowa dla tabel
Base = declarative_base()


# Tabela Experiment
class Experiment(Base):
    __tablename__ = "experiment"

    id = Column(Integer, primary_key=True)
    title = Column(String)
    created_at = Column(DateTime)
    type = Column(Integer)
    finished = Column(Boolean, default=False)


# Tabela DataPointz
class DataPointz(Base):
    __tablename__ = "datapointz"

    id = Column(Integer, primary_key=True)
    real_value = Column(Float)
    target_value = Column(Float)


# Połączenie z plikiem SQLite
engine = create_engine("sqlite:///experiments.db")

# Utworzenie tabel zdefiniowanych powyżej
Base.metadata.create_all(engine)

print("Baza danych i tabele zostały utworzone.")
