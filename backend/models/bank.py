from __future__ import annotations

from datetime import date, datetime
from decimal import Decimal
from enum import StrEnum

from sqlalchemy import Date, DateTime, Enum, ForeignKey, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.database import Base
from backend.models.core import BaseModelMixin, TimestampMixin


class TransactionDirection(StrEnum):
    INCOMING = "incoming"
    OUTGOING = "outgoing"


class BankStatement(Base, BaseModelMixin, TimestampMixin):
    __tablename__ = "bank_statements"

    company_id: Mapped[str] = mapped_column(ForeignKey("companies.id", ondelete="CASCADE"), nullable=False, index=True)
    bank_account_id: Mapped[str] = mapped_column(ForeignKey("bank_accounts.id", ondelete="CASCADE"), nullable=False)
    statement_date: Mapped[date] = mapped_column(Date, nullable=False)
    source_filename: Mapped[str] = mapped_column(String(255), nullable=False)

    transactions = relationship("BankTransaction", back_populates="statement", cascade="all, delete-orphan")


class BankAccount(Base, BaseModelMixin, TimestampMixin):
    __tablename__ = "bank_accounts"

    company_id: Mapped[str] = mapped_column(ForeignKey("companies.id", ondelete="CASCADE"), nullable=False, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    account_number: Mapped[str] = mapped_column(String(64), nullable=False)
    bank_name: Mapped[str] = mapped_column(String(255), nullable=False)
    bic: Mapped[str] = mapped_column(String(16), nullable=False)
    currency: Mapped[str] = mapped_column(String(8), nullable=False, default="RUB")

    company = relationship("Company", back_populates="bank_accounts")


class BankTransaction(Base, BaseModelMixin, TimestampMixin):
    __tablename__ = "bank_transactions"

    company_id: Mapped[str] = mapped_column(ForeignKey("companies.id", ondelete="CASCADE"), nullable=False, index=True)
    statement_id: Mapped[str] = mapped_column(ForeignKey("bank_statements.id", ondelete="CASCADE"), nullable=False)
    transaction_date: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    amount: Mapped[Decimal] = mapped_column(Numeric(18, 2), nullable=False)
    direction: Mapped[TransactionDirection] = mapped_column(Enum(TransactionDirection, name="transaction_direction"), nullable=False)
    payment_purpose: Mapped[str] = mapped_column(Text, nullable=False)
    counterparty_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    ai_operation_type: Mapped[str | None] = mapped_column(String(128), nullable=True)
    ai_counterparty_id: Mapped[str | None] = mapped_column(ForeignKey("counterparties.id", ondelete="SET NULL"), nullable=True)
    ai_debit_account: Mapped[str | None] = mapped_column(String(32), nullable=True)
    ai_credit_account: Mapped[str | None] = mapped_column(String(32), nullable=True)
    is_confirmed: Mapped[bool] = mapped_column(default=False, nullable=False)

    statement = relationship("BankStatement", back_populates="transactions")
