from flask import Blueprint, request, jsonify
from app.services.salas_services import SalasService

salas_bp = Blueprint('salas', __name__, url_prefix='/salas')

@salas_bp.route("/", methods=["GET"])
def listar_salas():
    try:
        salas = SalasService.get_all()
        return jsonify([s.to_dict() for s in salas]), 200
    except Exception as e:
        return jsonify({"erro": str(e)}), 500
    
@salas_bp.route("/<int:id_sala>", methods=["GET"])
def obter_sala(id_sala):
    try:
        sala = SalasService.get_by_id(id_sala)
        if not sala:
            return jsonify({"erro": "Sala não encontrada"}), 404
        return jsonify(sala.to_dict()), 200
    except Exception as e:
        return jsonify({"erro": str(e)}), 500
    
@salas_bp.route("/", methods=["POST"])
def criar_sala():
    try:
        data = request.get_json()
        nova_sala = SalasService.create(data)
        return jsonify(nova_sala.to_dict()), 201
    except ValueError as e:
        return jsonify({"erro": str(e)}), 400
    except RuntimeError as e:
        return jsonify({"erro": str(e)}), 500
    
@salas_bp.route("/<int:id_sala>", methods=["PUT"])
def atualizar_sala(id_sala):
    try:
        data = request.get_json()
        sala_atualizada = SalasService.update(id_sala, data)
        if not sala_atualizada:
            return jsonify({"erro": "Sala não encontrada"}), 404
        return jsonify(sala_atualizada.to_dict()), 200
    except ValueError as e:
        return jsonify({"erro": str(e)}), 400
    except RuntimeError as e:
        return jsonify({"erro": str(e)}), 500
    
@salas_bp.route("/<int:id_sala>", methods=["DELETE"])
def deletar_sala(id_sala):
    try:
        sucesso = SalasService.delete(id_sala)
        if not sucesso:
            return jsonify({"erro": "Sala não encontrada"}), 404
        return jsonify({"mensagem": "Sala deletada com sucesso"}), 200
    except RuntimeError as e:
        return jsonify({"erro": str(e)}), 500