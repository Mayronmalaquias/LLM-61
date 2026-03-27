from collections import defaultdict
from typing import Dict, List

_MEMORY: Dict[str, List[dict]] = defaultdict(list)


def get_history(session_id: str) -> List[dict]:
    return list(_MEMORY[session_id])


def save_turn(session_id: str, pergunta: str, resposta: str) -> None:
    _MEMORY[session_id].append({
        "role": "user",
        "content": pergunta
    })
    _MEMORY[session_id].append({
        "role": "assistant",
        "content": resposta
    })


def clear_history(session_id: str) -> None:
    _MEMORY[session_id] = []