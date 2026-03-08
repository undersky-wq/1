from __future__ import annotations

from enum import StrEnum

from sqlalchemy import Enum, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.database import Base
from backend.models.core import BaseModelMixin, TimestampMixin


class CounterpartyType(StrEnum):
    CLIENT = "client"
    SUPPLIER = "supplier"
    BOTH = "both"


class Counterparty(Base, BaseModelMixin, TimestampMixin):
    __tablename__ = "counterparties"

    company_id: Mapped[str] = mapped_column(ForeignKey("companies.id", ondelete="CASCADE"), nullable=False, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    tax_id: Mapped[str] = mapped_column(String(32), nullable=False)
    type: Mapped[CounterpartyType] = mapped_column(Enum(CounterpartyType, name="counterparty_type"), nullable=False)
    bank_account: Mapped[str | None] = mapped_column(String(64), nullable=True)

    company = relationship("Company")
