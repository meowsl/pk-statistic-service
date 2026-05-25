""" Схемы базовой статистики по зачисленным """
from fastapi_camelcase import CamelModel
from pydantic import Field
from typing import List


class SummaryStat(CamelModel):
    """
    Общая статистика
     перенести поля в BasicStats
    """
    kcp: int = Field(
        ...,
        description="Контрольные цифры приема"
    )

    enrolled_students_budget: int = Field(
        ...,
        description="Зачислено на бюджет"
    )

    commercial_plan: int = Field(
        ...,
        description="План зачисления (коммерция)"
    )

    enrolled_students_commercial: int = Field(
        ...,
        description="Зачислено на коммерцию"
    )


class DirectionByEducationlevel(CamelModel):
    """ Статистика направления по уровню образования """
    direction_code: str = Field(
        ...,
        description="Код направления"
    )

    direction_name: str = Field(
        ...,
        description="Наименование направления"
    )

    seats_amount: int = Field(
        ...,
        description="Количество мест"
    )

    enrolled_amount_budget: int = Field(
        ...,
        description="Зачислено на бюджет"
    )

    enrolled_amount_commercial: int = Field(
        ...,
        description="Зачислено на коммерцию"
    )


class BasicStats(CamelModel):
    """ Базовая статистика """
    summary: SummaryStat = Field(
        ...,
        description="Общая статистика"
    )

    bachelor: List[DirectionByEducationlevel] = Field(
        ...,
        description="Статиска по направлениям бакалавриата"
    )

    master: List[DirectionByEducationlevel] = Field(
        ...,
        description="Статиска по направлениям магистратуры"
    )

    postgraduate: List[DirectionByEducationlevel] = Field(
        ...,
        description="Статиска по направлениям аспирантуры"
    )
