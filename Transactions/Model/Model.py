from sqlalchemy import create_engine, Column, Integer, String, DECIMAL
from sqlalchemy.orm import declarative_base, sessionmaker
from decimal import Decimal

server = 'DESKTOP-DOGCDD4\\SQLEXPRESS'
database = 'Praktikum_bd'

conn_str = f"mssql+pyodbc://@{server}/{database}?driver=ODBC+Driver+17+for+SQL+Server&trusted_connection=yes"

engine = create_engine(conn_str)
Session = sessionmaker(bind=engine)
Base = declarative_base()


class Account(Base):
    __tablename__ = 'Accounts'

    ID = Column(Integer, primary_key=True)
    Name = Column(String(50))
    Balance = Column(DECIMAL(10, 2))


class Transaction(Base):
    __tablename__ = 'Transactions'

    ID = Column(Integer, primary_key=True)
    FromAccount = Column(Integer)
    ToAccount = Column(Integer)
    Amount = Column(DECIMAL(10, 2))

def get_session():
    return Session()