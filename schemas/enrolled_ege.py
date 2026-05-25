""" Схемы статистики ЕГЭ """
from fastapi_camelcase import CamelModel
from pydantic import Field


class EgeStatByDirection(CamelModel):
    """ Статистика по направлениям """

    direction_id: int = Field(
        ...,
        description="Внутренний идентификатор направления"
    )

    direction_code: str = Field(
        ...,
        description="Код направления"
    )

    direction_name: str = Field(
        ...,
        description="Наименования направления"
    )

    avg_budget_score: int = Field(
        ...,
        description="Средний балл ЕГЭ на бюджет"
    )

    avg_contract_score: int = Field(
        ...,
        description="Средний балл ЕГЭ на коммерцию"
    )
