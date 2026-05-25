""" Схемы динамики ПК на этапе подаче заявлений """
from datetime import date as submission_date
from typing import List
from fastapi_camelcase import CamelModel
from pydantic import (
    Field,
    PositiveInt
)


class SummaryStatistic(CamelModel):
    """ Общая статистика """

    kcp: PositiveInt = Field(
        ...,
        description="Контрольные цифры приема"
    )

    contract_plan: PositiveInt = Field(
        ...,
        description="План набора (коммерция)"
    )

    total_applications: int = Field(
        ...,
        description="Всего заявлений"
    )

    total_entrants: int = Field(
        ...,
        description="Всего абитуриентов"
    )

    epgu_applications: int = Field(
        ...,
        description="Заявлений из ЕПГУ"
    )

    univer_applications: int = Field(
        ...,
        description="Заявлений очно"
    )


class ApplicationDynamicDay(CamelModel):
    """ Динамика заявлений (по дням)"""
    date: submission_date = Field(
        ...,
        description="Дата ПК"
    )

    count: int = Field(
        ...,
        description="Количество заявлений"
    )


class ApplicationDynamicPeriod(CamelModel):
    """ Динамика по периодам (прошлая + текущая ПК) """
    current: List[ApplicationDynamicDay] = Field(
        ...,
        description="Текущая кампания"
    )

    previous: List[ApplicationDynamicDay] = Field(
        ...,
        description="Прошлогодняя кампания"
    )


class ApplicationDynamicByLevel(CamelModel):
    """ Динамика заявлений по уровню образования """
    bachelor: ApplicationDynamicPeriod = Field(
        ...,
        description="Динамика по бакалавриату"
    )

    postgraduate: ApplicationDynamicPeriod = Field(
        ...,
        description="Динамика по аспирантуре"
    )

    master: ApplicationDynamicPeriod = Field(
        ...,
        description="Динамика по магистратуре"
    )
