"""Database models for GovFlow AI.

This layer defines the core entities only. Authentication, complaint
submission, routing logic, and dashboards are built on top of these in
later phases.
"""

import enum
from datetime import datetime

from werkzeug.security import check_password_hash, generate_password_hash

from extensions import db


def _enum_values(enum_cls):
    """Store enum member *values* (e.g. 'citizen') in the database."""
    return [member.value for member in enum_cls]


class UserRole(str, enum.Enum):
    CITIZEN = "citizen"
    OFFICER = "officer"
    ADMIN = "admin"


class ComplaintStatus(str, enum.Enum):
    SUBMITTED = "submitted"
    UNDER_REVIEW = "under_review"
    ASSIGNED = "assigned"
    IN_PROGRESS = "in_progress"
    RESOLVED = "resolved"
    REJECTED = "rejected"
    CLOSED = "closed"


class ComplaintPriority(str, enum.Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(190), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    phone_number = db.Column(db.String(20))
    address = db.Column(db.String(255))
    role = db.Column(
        db.Enum(UserRole, values_callable=_enum_values),
        nullable=False,
        default=UserRole.CITIZEN,
    )
    is_active = db.Column(db.Boolean, nullable=False, default=True)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    updated_at = db.Column(
        db.DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    complaints = db.relationship(
        "Complaint", back_populates="user", foreign_keys="Complaint.user_id"
    )
    assigned_complaints = db.relationship(
        "Complaint",
        back_populates="assigned_officer",
        foreign_keys="Complaint.assigned_officer_id",
    )
    status_changes = db.relationship(
        "ComplaintStatusHistory",
        back_populates="changed_by_user",
        foreign_keys="ComplaintStatusHistory.changed_by",
    )

    def set_password(self, password):
        """Hash and store a password (never stores plain text)."""
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        """Verify a password against the stored hash."""
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f"<User {self.email} ({self.role.value})>"


class Department(db.Model):
    __tablename__ = "departments"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False, unique=True)
    description = db.Column(db.Text)
    department_code = db.Column(db.String(20), nullable=False, unique=True)
    contact_email = db.Column(db.String(190))
    is_active = db.Column(db.Boolean, nullable=False, default=True)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    categories = db.relationship("ComplaintCategory", back_populates="department")
    complaints = db.relationship("Complaint", back_populates="department")

    def __repr__(self):
        return f"<Department {self.department_code} {self.name}>"


class ComplaintCategory(db.Model):
    """Category used for automated complaint routing.

    ``keywords`` is JSON routing metadata (e.g. keyword lists, synonyms)
    that the rule-based classification engine will use in later phases.
    """

    __tablename__ = "complaint_categories"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False, unique=True)
    description = db.Column(db.Text)
    department_id = db.Column(
        db.Integer, db.ForeignKey("departments.id"), nullable=False
    )
    keywords = db.Column(db.JSON, default=list)
    is_active = db.Column(db.Boolean, nullable=False, default=True)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    department = db.relationship("Department", back_populates="categories")
    complaints = db.relationship("Complaint", back_populates="category")

    def __repr__(self):
        return f"<ComplaintCategory {self.name}>"


class Complaint(db.Model):
    __tablename__ = "complaints"

    id = db.Column(db.Integer, primary_key=True)
    reference_number = db.Column(
        db.String(32), nullable=False, unique=True, index=True
    )
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    category_id = db.Column(
        db.Integer, db.ForeignKey("complaint_categories.id"), nullable=False
    )
    department_id = db.Column(
        db.Integer, db.ForeignKey("departments.id"), nullable=False
    )
    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text, nullable=False)
    priority = db.Column(
        db.Enum(ComplaintPriority, values_callable=_enum_values),
        nullable=False,
        default=ComplaintPriority.MEDIUM,
    )
    status = db.Column(
        db.Enum(ComplaintStatus, values_callable=_enum_values),
        nullable=False,
        default=ComplaintStatus.SUBMITTED,
    )
    assigned_officer_id = db.Column(db.Integer, db.ForeignKey("users.id"))
    resolution_notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    updated_at = db.Column(
        db.DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    user = db.relationship(
        "User", back_populates="complaints", foreign_keys=[user_id]
    )
    category = db.relationship("ComplaintCategory", back_populates="complaints")
    department = db.relationship("Department", back_populates="complaints")
    assigned_officer = db.relationship(
        "User", back_populates="assigned_complaints", foreign_keys=[assigned_officer_id]
    )
    status_history = db.relationship(
        "ComplaintStatusHistory",
        back_populates="complaint",
        cascade="all, delete-orphan",
    )

    def __repr__(self):
        return f"<Complaint {self.reference_number} {self.status.value}>"


class ComplaintStatusHistory(db.Model):
    """Records every status change a complaint goes through.

    Provides the transparent, auditable tracking GovFlow AI is built around.
    """

    __tablename__ = "complaint_status_history"

    id = db.Column(db.Integer, primary_key=True)
    complaint_id = db.Column(
        db.Integer, db.ForeignKey("complaints.id"), nullable=False, index=True
    )
    previous_status = db.Column(db.Enum(ComplaintStatus, values_callable=_enum_values))
    new_status = db.Column(
        db.Enum(ComplaintStatus, values_callable=_enum_values), nullable=False
    )
    changed_by = db.Column(db.Integer, db.ForeignKey("users.id"))
    note = db.Column(db.String(500))
    changed_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    complaint = db.relationship("Complaint", back_populates="status_history")
    changed_by_user = db.relationship(
        "User", back_populates="status_changes", foreign_keys=[changed_by]
    )

    def __repr__(self):
        return f"<ComplaintStatusHistory {self.complaint_id}: {self.new_status.value}>"