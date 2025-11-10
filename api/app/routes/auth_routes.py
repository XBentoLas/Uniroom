from flask import Blueprint, request, jsonify

auth_bp = Blueprint("auth_bp", __name__)

# Usuários simulados (pode substituir depois por banco real)
USERS = {
    "admin@uniroom.com": {"password": "1234", "role": "admin"},
    "prof@uniroom.com": {"password": "1234", "role": "professor"},
    "aluno@uniroom.com": {"password": "1234", "role": "aluno"},
}

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    email = data.get("email")
    password = data.get("password")

    user = USERS.get(email)

    if user and user["password"] == password:
        return jsonify({
            "message": "Login bem-sucedido!",
            "role": user["role"]
        }), 200
    else:
        return jsonify({"error": "Email ou senha incorretos"}), 401
