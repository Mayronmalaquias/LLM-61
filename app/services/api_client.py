import httpx
from app.core.config import settings


async def analisar_imovel_venda(
    tipoImovel: str,
    bairro: str,
    nrCluster: int,
    quartos: int,
    vagas: int | None = None,
    metragem: int | None = None,
) -> dict:
    params = {
        "tipoImovel": tipoImovel,
        "bairro": bairro,
        "nrCluster": nrCluster,
        "quartos": quartos,
    }

    if vagas is not None:
        params["vagas"] = vagas

    if metragem is not None:
        params["metragem"] = metragem

    async with httpx.AsyncClient(timeout=20) as client:
        response = await client.get(
            f"{settings.API_BASE_URL}/analise/imovel/venda",
            params=params,
            headers={"Authorization": f"Bearer {settings.API_KEY}"}
        )
        response.raise_for_status()
        return response.json()


async def analisar_imovel_aluguel(
    tipoImovel: str,
    bairro: str,
    nrCluster: int,
    quartos: int,
    vagas: int | None = None,
    metragem: int | None = None,
) -> dict:
    params = {
        "tipoImovel": tipoImovel,
        "bairro": bairro,
        "nrCluster": nrCluster,
        "quartos": quartos,
    }

    if vagas is not None:
        params["vagas"] = vagas

    if metragem is not None:
        params["metragem"] = metragem

    async with httpx.AsyncClient(timeout=20) as client:
        response = await client.get(
            f"{settings.API_BASE_URL}/analise/imovel/aluguel",
            params=params,
            headers={"Authorization": f"Bearer {settings.API_KEY}"}
        )
        response.raise_for_status()
        return response.json()