""" Схемы по квотам на этапе подачи заявлений """
from fastapi_camelcase import CamelModel
from pydantic import Field
from typing import List


class SummaryStatistic(CamelModel):
    """ Общая статистика по квотам """
    quota_kcp: int = Field(
        ...,
        description="План набора"
    )

    applications: int = Field(
        ...,
        description="Количество заявлений"
    )

    consents: int = Field(
        ...,
        description="Количество согласий"
    )


class QuotaByDirection(CamelModel):
    """ Статистика квот по направлению """
    direction_code: str = Field(
        ...,
        description="Код направления"
    )

    direction_name: str = Field(
        ...,
        description="Наименование направления"
    )

    kcp: int = Field(
        ...,
        description="Контрольные цифры приема"
    )

    applications_count: int = Field(
        ...,
        description="Количество заявлений"
    )

    consent_count: int = Field(
        ...,
        description="Количество согласий"
    )


class QuotaGeneral(CamelModel):
    """ Статистика по квотам """
    quota_statistics: SummaryStatistic
    quota_by_direction: List[QuotaByDirection]
