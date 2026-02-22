from datetime import datetime
from uuid import uuid4

from sqlalchemy import Column, DateTime, String
from sqlalchemy.dialects.postgresql import UUID as PGUUID
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class BaseModel(Base):
    """
    Modelo base para todas as entidades do banco de dados.
    """

    __abstract__ = True

    id = Column(
        PGUUID(as_uuid=True),
        primary_key=True,
        default=uuid4,
        index=True,
    )
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)


class ProcessRecord(BaseModel):
    """
    Modelo para representar um registro de processamento (Exemplo de entidade).
    """

    __tablename__ = "process_records"

    name = Column(String, index=True, nullable=False)
    status = Column(String, index=True, nullable=False, default="PENDING")
    result = Column(String, nullable=True)
