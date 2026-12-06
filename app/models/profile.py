
from app import db


class Profile(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    full_name = db.Column(
        db.String(150),
        nullable=False
    )

    professional_title = db.Column(
        db.String(200),
        nullable=False
    )

    bio = db.Column(
        db.Text,
        nullable=False
    )

    profile_image = db.Column(
        db.String(500),
        nullable=True
    )

    email = db.Column(
        db.String(150),
        nullable=False
    )

    location = db.Column(
        db.String(150),
        nullable=True
    )

    github_url = db.Column(
        db.String(255),
        nullable=True
    )

    linkedin_url = db.Column(
        db.String(255),
        nullable=True
    )

    website_url = db.Column(
        db.String(255),
        nullable=True
    )
