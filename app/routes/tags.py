# app/routes/tags.py
from flask import Blueprint, jsonify
from ..models import Tag
from ..schemas import TagSchema

bp = Blueprint('tags', __name__)

@bp.route('/', methods=['GET'])
def list_tags():
    tags = Tag.query.order_by(Tag.name).all()
    return TagSchema(many=True).dump(tags)

@bp.route('/<string:slug>', methods=['GET'])
def get_tag(slug):
    tag = Tag.query.filter_by(slug=slug).first_or_404()
    return TagSchema().dump(tag)
