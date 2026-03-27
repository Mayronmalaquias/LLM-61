MARKET_SALE_TOOL = {
    "type": "function",
    "name": "analisar_imovel_venda",
    "description": (
        "Consulta a API de análise de mercado para venda de um imóvel "
        "e retorna os dados reais do cluster informado."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "tipoImovel": {
                "type": "string",
                "description": "Tipo do imóvel, por exemplo: apartamento, casa"
            },
            "bairro": {
                "type": "string",
                "description": "Nome do bairro"
            },
            "nrCluster": {
                "type": "integer",
                "description": "Número do cluster"
            },
            "quartos": {
                "type": "integer",
                "description": "Número de quartos"
            },
            "vagas": {
                "type": "integer",
                "description": "Número de vagas de garagem"
            },
            "metragem": {
                "type": "integer",
                "description": "Área do imóvel em m²"
            }
        },
        "required": ["tipoImovel", "bairro", "nrCluster", "quartos"],
        "additionalProperties": False
    }
}