import os
import random
from datetime import datetime

from sqlalchemy import (
    create_engine,
    Column,
    Integer,
    String,
    DateTime,
    Float,
    Boolean,
    ForeignKey,
    select,
)
from sqlalchemy.orm import declarative_base, relationship, Session


# Usuwamy starą bazę, jeśli taki plik istnieje
if os.path.exists("experiments.db"):
    os.remove("experiments.db")


Base = declarative_base()


class Experiment(Base):
    __tablename__ = "experiment"

    id = Column(Integer, primary_key=True)
    title = Column(String)
    created_at = Column(DateTime)
    type = Column(Integer)
    finished = Column(Boolean, default=False)

    # Jeden eksperyment może mieć wiele punktów danych
    datapoints = relationship("DataPoint", back_populates="experiment")


class DataPoint(Base):
    __tablename__ = "datapoint"

    id = Column(Integer, primary_key=True)
    real_value = Column(Float)
    target_value = Column(Float)

    # Klucz obcy wskazuje na id eksperymentu
    experiment_id = Column(Integer, ForeignKey("experiment.id"))

    # Punkt danych należy do jednego eksperymentu
    experiment = relationship("Experiment", back_populates="datapoints")


# Tworzymy połączenie z nowym plikiem bazy
engine = create_engine("sqlite:///experiments.db")

# Tworzymy tabele
Base.metadata.create_all(engine)


with Session(engine) as session:
    eksperyment1 = Experiment(
        title="Eksperyment 1",
        created_at=datetime.now(),
        type=1,
    )

    eksperyment2 = Experiment(
        title="Eksperyment 2",
        created_at=datetime.now(),
        type=2,
    )

    # Dodajemy 10 punktów do pierwszego eksperymentu
    for i in range(10):
        punkt = DataPoint(
            real_value=round(random.uniform(0, 100), 2),
            target_value=round(random.uniform(0, 100), 2),
        )
        eksperyment1.datapoints.append(punkt)

    # Dodajemy 10 punktów do drugiego eksperymentu
    for i in range(10):
        punkt = DataPoint(
            real_value=round(random.uniform(0, 100), 2),
            target_value=round(random.uniform(0, 100), 2),
        )
        eksperyment2.datapoints.append(punkt)

    session.add_all([eksperyment1, eksperyment2])
    session.commit()

    # Pobieramy eksperymenty i wyświetlamy ich punkty
    eksperymenty = session.scalars(select(Experiment)).all()

    for eksperyment in eksperymenty:
        print(f"\n{eksperyment.title}")
        print(f"Liczba punktów: {len(eksperyment.datapoints)}")

        for punkt in eksperyment.datapoints:
            print(
                f"  real_value: {punkt.real_value}, "
                f"target_value: {punkt.target_value}"
            )

print("\nUtworzono bazę i dodano 20 punktów danych.")
