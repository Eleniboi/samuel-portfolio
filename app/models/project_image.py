from app import db


class ProjectImage(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    feature_id = db.Column(
        db.Integer,
        db.ForeignKey("feature.id"),
        nullable=False
    )

    image_url = db.Column(
        db.String(500),
        nullable=False
    )

    public_id = db.Column(
        db.String(255),
        nullable=False
    )

    caption = db.Column(
        db.String(255),
        nullable=True
    )

    alt_text = db.Column(
        db.String(255),
        nullable=False
    )

    sort_order = db.Column(
        db.Integer,
        default=0,
        nullable=False
    )
