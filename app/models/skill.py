
from app import db


class Skill(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(100),
        nullable=False
    )

    category = db.Column(
        db.String(100),
        nullable=False
    )

    proficiency = db.Column(
        db.String(50),
        nullable=False,
        default="Currently Exploring"
    )

    description = db.Column(
        db.String(255),
        nullable=True
    )

    sort_order = db.Column(
        db.Integer,
        default=0,
        nullable=False
    )
