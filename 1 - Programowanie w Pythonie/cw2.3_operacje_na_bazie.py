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
    select,
    update,
    delete,
)
from sqlalchemy.orm import declarative_base, Session


Base = declarative_base()


class Experiment(Base):
    __tablename__ = "experiment"

    id = Column(Integer, primary_key=True)
    title = Column(String)
    created_at = Column(DateTime)
    type = Column(Integer)
    finished = Column(Boolean, default=False)


class DataPointz(Base):
    __tablename__ = "datapointz"

    id = Column(Integer, primary_key=True)
    real_value = Column(Float)
    target_value = Column(Float)


# Połączenie z plikiem SQLite
engine = create_engine("sqlite:///experiments.db")

# Tworzy tabele, jeśli jeszcze ich nie ma
Base.metadata.create_all(engine)


with Session(engine) as session:
    # Tworzymy 2 przykładowe eksperymenty
    eksperymenty = [
        Experiment(
            title="Eksperyment 1",
            created_at=datetime.now(),
            type=random.randint(1, 3),
        ),
        Experiment(
            title="Eksperyment 2",
            created_at=datetime.now(),
            type=random.randint(1, 3),
        ),
    ]

    # Tworzymy 10 przykładowych punktów danych
    punkty = []

    for i in range(10):
        punkty.append(
            DataPointz(
                real_value=round(random.uniform(0, 100), 2),
                target_value=round(random.uniform(0, 100), 2),
            )
        )

    session.add_all(eksperymenty)
    session.add_all(punkty)
    session.commit()

    # Pobieramy i wyświetlamy dodane rekordy
    pobrane_eksperymenty = session.scalars(
        select(Experiment)
    ).all()

    pobrane_punkty = session.scalars(
        select(DataPointz)
    ).all()

    print("Eksperymenty:")
    for eksperyment in pobrane_eksperymenty:
        print(
            eksperyment.id,
            eksperyment.title,
            eksperyment.created_at,
            eksperyment.type,
            eksperyment.finished,
        )

    print("\nPunkty danych:")
    for punkt in pobrane_punkty:
        print(punkt.id, punkt.real_value, punkt.target_value)

    # Ustawiamy finished na True dla wszystkich eksperymentów
    session.execute(
        update(Experiment).values(finished=True)
    )
    session.commit()

    print("\nUstawiono finished=True dla eksperymentów.")

    # Usuwamy wszystkie rekordy z obu tabel
    session.execute(delete(DataPointz))
    session.execute(delete(Experiment))
    session.commit()

    print("Usunięto wszystkie wiersze z obu tabel.")
