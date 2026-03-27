CLIENT_HISTORY_TOOL = {
    "name": "buscar_historico_cliente",
    "description": (
        "Consulta o histórico do cliente na base da empresa, incluindo "
        "atendimentos, visitas, negociações e interações anteriores."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "cliente_id": {
                "type": "string",
                "description": "Identificador único do cliente"
            }
        },
        "required": ["cliente_id"],
    },
}