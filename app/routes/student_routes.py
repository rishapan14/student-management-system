from flask import Blueprint

from app.controllers.student_controller import (
    create_student,
    get_students,
    get_student,
    update_student,
    delete_student
)

student_bp = Blueprint("students", __name__, url_prefix="/api/students")


@student_bp.route("", methods=["POST"])
def create_student_route():
    return create_student()


@student_bp.route("", methods=["GET"])
def get_students_route():
    return get_students()


@student_bp.route("/<int:student_id>", methods=["GET"])
def get_student_route(student_id):
    return get_student(student_id)


@student_bp.route("/<int:student_id>", methods=["PUT"])
def update_student_route(student_id):
    return update_student(student_id)


@student_bp.route("/<int:student_id>", methods=["DELETE"])
def delete_student_route(student_id):
    return delete_student(student_id)