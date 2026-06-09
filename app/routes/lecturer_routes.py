from flask import Blueprint

from app.controllers.lectures_controllers import (
    create_lecturer,
    get_lecturers,
    get_lecturer,
    update_lecturer,
    delete_lecturer
)

lecturer_bp = Blueprint("lecturers", __name__, url_prefix="/api/lecturers")


@lecturer_bp.route("", methods=["POST"])
def create_lecturer_route():
    return create_lecturer()


@lecturer_bp.route("", methods=["GET"])
def get_lecturers_route():
    return get_lecturers()


@lecturer_bp.route("/<int:lecturer_id>", methods=["GET"])
def get_lecturer_route(lecturer_id):
    return get_lecturer(lecturer_id)


@lecturer_bp.route("/<int:lecturer_id>", methods=["PUT"])
def update_lecturer_route(lecturer_id):
    return update_lecturer(lecturer_id)


@lecturer_bp.route("/<int:lecturer_id>", methods=["DELETE"])
def delete_lecturer_route(lecturer_id):
    return delete_lecturer(lecturer_id)