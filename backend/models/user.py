from __future__ import annotations

from enum import StrEnum

from sqlalchemy import Enum, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.database import Base
from backend.models.core import BaseModelMixin, TimestampMixin


class UserRole(StrEnum):
    ADMIN = "admin"
    ACCOUNTANT = "accountant"
    MANAGER = "manager"


class User(Base, BaseModelMixin, TimestampMixin):
    __tablename__ = "users"
    __table_args__ = (UniqueConstraint("email", name="uq_users_email"),)

    email: Mapped[str] = mapped_column(String(255), nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    full_name: Mapped[str] = mapped_column(String(255), nullable=False)
    role: Mapped[UserRole] = mapped_column(Enum(UserRole, name="user_role"), nullable=False)

    memberships = relationship("CompanyMembership", back_populates="user", cascade="all, delete-orphan")
