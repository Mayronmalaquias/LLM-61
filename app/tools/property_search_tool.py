PROPERTY_SEARCH_TOOL = {
    "name": "buscar_imoveis",
    "description": (
        "Busca imóveis disponíveis na base da empresa com base em filtros "
        "como bairro, cidade, tipo, faixa de preço e número de quartos."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "cidade": {
                "type": "string",
                "description": "Cidade onde buscar imóveis"
            },
            "bairro": {
                "type": "string",
                "description": "Bairro do imóvel"
            },
            "tipo": {
                "type": "string",
                "description": "Tipo do imóvel: apartamento, casa ou comercial"
            },
            "preco_min": {
                "type": "number",
                "description": "Preço mínimo"
            },
            "preco_max": {
                "type": "number",
                "description": "Preço máximo"
            },
            "quartos": {
                "type": "integer",
                "description": "Quantidade mínima de quartos"
            },
        },
        "required": [],
    },
}