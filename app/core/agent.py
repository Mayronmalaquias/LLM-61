import json
from openai import AsyncOpenAI

from app.core.config import settings
from app.core.memory import get_history, save_turn
from app.core.system_prompt import SYSTEM_PROMPT

from app.services.api_client import (
    analisar_imovel_venda,
    analisar_imovel_aluguel,
)

from app.tools.market_sale_tool import MARKET_SALE_TOOL
from app.tools.market_rent_tool import MARKET_RENT_TOOL


client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)

TOOLS = [
    MARKET_SALE_TOOL,
    MARKET_RENT_TOOL,
]

TOOL_HANDLERS = {
    "analisar_imovel_venda": analisar_imovel_venda,
    "analisar_imovel_aluguel": analisar_imovel_aluguel,
}


def _montar_input_com_historico(historico: list[dict], pergunta: str) -> list[dict]:
    itens = []

    for msg in historico:
        itens.append({
            "role": msg["role"],
            "content": [{"type": "input_text", "text": msg["content"]}]
        })

    itens.append({
        "role": "user",
        "content": [{"type": "input_text", "text": pergunta}]
    })

    return itens


async def responder(session_id: str, pergunta: str) -> str:
    historico = get_history(session_id)
    input_items = _montar_input_com_historico(historico, pergunta)

    response = await client.responses.create(
        model=settings.OPENAI_MODEL,
        instructions=SYSTEM_PROMPT,
        input=input_items,
        tools=TOOLS,
    )

    while True:
        function_calls = [
            item for item in response.output
            if item.type == "function_call"
        ]

        if not function_calls:
            break

        tool_outputs = []

        for call in function_calls:
            tool_name = call.name
            handler = TOOL_HANDLERS.get(tool_name)

            if not handler:
                tool_outputs.append({
                    "type": "function_call_output",
                    "call_id": call.call_id,
                    "output": json.dumps({
                        "erro": f"Ferramenta '{tool_name}' não implementada."
                    }, ensure_ascii=False)
                })
                continue

            try:
                arguments = json.loads(call.arguments)
                resultado = await handler(**arguments)

                tool_outputs.append({
                    "type": "function_call_output",
                    "call_id": call.call_id,
                    "output": json.dumps(resultado, ensure_ascii=False)
                })

            except Exception as e:
                tool_outputs.append({
                    "type": "function_call_output",
                    "call_id": call.call_id,
                    "output": json.dumps({
                        "erro": f"Falha ao executar {tool_name}: {str(e)}"
                    }, ensure_ascii=False)
                })

        response = await client.responses.create(
            model=settings.OPENAI_MODEL,
            instructions=SYSTEM_PROMPT,
            input=tool_outputs,
            previous_response_id=response.id,
            tools=TOOLS,
        )

    texto_final = response.output_text.strip()
    save_turn(session_id, pergunta, texto_final)
    return texto_final