from sqlalchemy import Column,Integer,Float,DateTime
from sqlalchemy.ext.declarative import declarative_base

Base=declarative_base()

class RiskEvent(Base):

    __tablename__="risk_events"

    id=Column(Integer,primary_key=True)
    risk=Column(Float)