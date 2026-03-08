from __future__ import annotations

from enum import StrEnum

from sqlalchemy import Enum, ForeignKey, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.database import Base
from backend.models.core import BaseModelMixin, TimestampMixin


class MembershipRole(StrEnum):
    OWNER = "owner"
    ACCOUNTANT = "accountant"
    MANAGER = "manager"


class Company(Base, BaseModelMixin, TimestampMixin):
    __tablename__ = "companies"

    name: Mapped[str] = mapped_column(String(255), nullable=False)
    tax_id: Mapped[str] = mapped_column(String(32), nullable=False, unique=True)
    currency: Mapped[str] = mapped_column(String(8), nullable=False, default="RUB")

    memberships = relationship("CompanyMembership", back_populates="company", cascade="all, delete-orphan")
    bank_accounts = relationship("BankAccount", back_populates="company", cascade="all, delete-orphan")


class CompanyMembership(Base, BaseModelMixin, TimestampMixin):
    __tablename__ = "company_memberships"
    __table_args__ = (UniqueConstraint("company_id", "user_id", name="uq_company_memberships_company_user"),)

    company_id: Mapped[str] = mapped_column(ForeignKey("companies.id", ondelete="CASCADE"), nullable=False)
    user_id: Mapped[str] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    role: Mapped[MembershipRole] = mapped_column(Enum(MembershipRole, name="membership_role"), nullable=False)

    company = relationship("Company", back_populates="memberships")
    user = relationship("User", back_populates="memberships")
