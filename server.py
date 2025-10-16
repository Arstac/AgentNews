"""
MCP Server for AgentNews - Publish articles to Azure API
"""
from typing import List, Dict, Any
import httpx
from fastmcp import FastMCP

# Instancia FastMCP
mcp = FastMCP(name="AgentNews MCP Server")

# URL de la API
API_URL = "https://app-aurora-api-dev-weu-01.azurewebsites.net/api/articles"


@mcp.tool
async def publish_articles(articles: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Publica una lista de artículos a la API de Azure.

    Args:
        articles: Lista de diccionarios con los campos:
            - title (str): Título del artículo
            - excerpt (str): Extracto del artículo
            - thumbnailImageUrl (str): URL de la imagen miniatura
            - bodyImageUrl (str): URL de la imagen del cuerpo
            - body (str): Cuerpo del artículo en Markdown
            - publishedAt (str): Fecha de publicación (formato YYYY-MM-DD)
            - keywords (List[str]): Lista de palabras clave

    Returns:
        Dict con {"ok": bool, "data"|"error": ...}
    """
    try:
        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(API_URL, json=articles)
            response.raise_for_status()

            return {
                "ok": True,
                "status_code": response.status_code,
                "data": response.json() if response.text else {"message": "Success"}
            }
    except httpx.HTTPStatusError as e:
        return {
            "ok": False,
            "error": f"HTTP {e.response.status_code}: {e.response.text}"
        }
    except Exception as e:
        return {
            "ok": False,
            "error": str(e)
        }
