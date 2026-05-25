""" Схемы статистики договоров/согласий на этапе подачи заявлений """
from fastapi_camelcase import CamelModel
from pydantic import (
    Field,
    PositiveInt
)
from typing import List


class ConsentContractSummary(CamelModel):
    """ Общая статистика согласий/договоров """
    total_consent: int = Field(
        ...,
        description="Количество согласий"
    )

    total_contract: int = Field(
        ...,
        description="Количество договоров"
    )

    total_paid_contract: int = Field(
        ...,
        description="Количество оплаченных договоров"
    )


class StatisticByDirection(CamelModel):
    """ Статистика по направлениям (Родитель) """
    direction_code: str = Field(
        ...,
        description="Код направления"
    )

    direction_name: str = Field(
        ...,
        description="Наименование направления"
    )

    applications: int = Field(
        ...,
        description="Количество заявлений"
    )


class ConsentByDirection(StatisticByDirection):
    """ Статистика согласий по направлению """
    consent_count: int = Field(
        ...,
        description="Количество согласий"
    )

    kcp: int = Field(
        ...,
        description="Контрольные цифры приема"
    )


class ContractByDirection(StatisticByDirection):
    """ Статистика договоров по направлению  """
    contract_count: int = Field(
        ...,
        description="Количество договоров"
    )

    paid_contract_count: int = Field(
        ...,
        description="Оплаченных договоров"
    )

    contract_plan: PositiveInt = Field(
        ...,
        description="План набора"
    )


class ContractConsentRatio(
    ConsentByDirection,
    ContractByDirection
):
    pass


class ConsentContractGeneral(CamelModel):
    """ Статистика по согласиям/договорам """
    summary_consent_contracts: ConsentContractSummary
    consent_by_direction: List[ConsentByDirection]
    contract_by_direction: List[ContractByDirection]
    consent_contracts_ratio_by_direction: List[ContractConsentRatio]
