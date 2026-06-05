import requests
import json

from app.config import OPENROUTER_API_KEY


def generate_recipe(ingredients):

    prompt = f"""
Genera una receta usando estos ingredientes:

{ingredients}

Responde únicamente con JSON válido.

Formato:

{{
    "nombre": "",
    "ingredientes": [],
    "instrucciones": [],
    "tiempo_preparacion": "",
    "tiempo_coccion": "",
    "porciones": 0
}}

No uses markdown.
No uses ```json.
No agregues explicaciones.
"""

    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {OPENROUTER_API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "openai/gpt-4o-mini",
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        }
    )

    print("STATUS:", response.status_code)
    print("RESPUESTA:", response.text)

    result = response.json()

    if "choices" not in result:
        return {
            "error": result
        }

    content = result["choices"][0]["message"]["content"]

    content = content.replace("```json", "")
    content = content.replace("```", "")
    content = content.strip()

    try:
        return json.loads(content)

    except Exception as e:
        return {
            "error": str(e),
            "raw_response": content
        }