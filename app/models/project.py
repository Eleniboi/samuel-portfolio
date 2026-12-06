from app import db


class Project(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    title = db.Column(
        db.String(150),
        nullable=False
    )

    description = db.Column(
        db.Text,
        nullable=False
    )

    project_url = db.Column(
        db.String(255),
        nullable=True
    )

    features = db.relationship(
        "Feature",
        backref="project",
        cascade="all, delete-orphan",
        lazy=True
    )