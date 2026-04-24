from __future__ import annotations
import uuid
from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

class Base(DeclarativeBase):
    pass

class Tenant(Base):
    __tablename__ = "tenants"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    workspaces: Mapped[list["Workspace"]] = relationship(back_populates="tenant", cascade="all, delete-orphan")
    role_assignments: Mapped[list["RoleAssignment"]] = relationship(back_populates="tenant", cascade="all, delete-orphan")

class Workspace(Base):
    __tablename__ = "workspaces"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    tenant_id: Mapped[str] = mapped_column(String, ForeignKey("tenants.id"), nullable=False)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    tenant: Mapped[Tenant] = relationship(back_populates="workspaces")
    role_assignments: Mapped[list["RoleAssignment"]] = relationship(back_populates="workspace", cascade="all, delete-orphan")

class Principal(Base):
    __tablename__ = "principals"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    type: Mapped[str] = mapped_column(String(50), nullable=False)
    display_name: Mapped[str] = mapped_column(String(255), nullable=False)
    role_assignments: Mapped[list["RoleAssignment"]] = relationship(back_populates="principal", cascade="all, delete-orphan")

class RoleAssignment(Base):
    __tablename__ = "role_assignments"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    principal_id: Mapped[str] = mapped_column(String, ForeignKey("principals.id"), nullable=False)
    tenant_id: Mapped[str] = mapped_column(String, ForeignKey("tenants.id"), nullable=False)
    workspace_id: Mapped[str] = mapped_column(String, ForeignKey("workspaces.id"), nullable=False)
    role: Mapped[str] = mapped_column(String(100), nullable=False)

    principal: Mapped[Principal] = relationship(back_populates="role_assignments")
    tenant: Mapped[Tenant] = relationship(back_populates="role_assignments")
    workspace: Mapped[Workspace] = relationship(back_populates="role_assignments")
