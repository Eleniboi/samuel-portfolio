
from app import db


class Feature(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    project_id = db.Column(
        db.Integer,
        db.ForeignKey("project.id"),
        nullable=False
    )

    title = db.Column(
        db.String(150),
        nullable=False
    )

    description = db.Column(
        db.Text,
        nullable=False
    )

    images = db.relationship(
        "ProjectImage",
        backref="feature",
        cascade="all, delete-orphan",
        lazy=True
    )
