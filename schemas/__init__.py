from fastapi_camelcase import CamelModel
from typing import List

from .enrolled_basic import (
    SummaryStat,
    DirectionByEducationlevel,
    BasicStats
)
from .enrolled_location import (
    EnrolledGeo,
    RegionEnrolledStat,
    CountryEnrolledStat,
    GeolocationByEducationLevel,
    LocationStat
)
from .enrolled_ege import EgeStatByDirection

from .application_consent import (
    ConsentByDirection,
    ConsentContractSummary,
    ContractConsentRatio,
    ContractByDirection,
    StatisticByDirection,
    ConsentContractGeneral
)
from .application_dynamic import (
    SummaryStatistic as DynamicSummaryStatistic,
    ApplicationDynamicDay,
    ApplicationDynamicByLevel,
    ApplicationDynamicPeriod,
)
from .application_quota import (
    SummaryStatistic as QuotaSummaryStatistic,
    QuotaByDirection,
    QuotaGeneral
)


class EnrolledStatistic(CamelModel):
    """ Статистика по зачисленным """
    basic_stats: BasicStats
    location_stats: LocationStat
    ege_score: List[EgeStatByDirection]


class ApplicationStatistic(CamelModel):
    """ Статистика на этапе подачи заявлений """
    summary_statistics: DynamicSummaryStatistic
    applications_dynamic_by_period: ApplicationDynamicByLevel
    consent_contracts: ConsentContractGeneral
    quota: QuotaGeneral


""" Объекты, не используемые в рамках __init__ модуля """
__all__ = [
    "SummaryStat",
    "DirectionByEducationlevel",
    "EnrolledGeo",
    "RegionEnrolledStat",
    "CountryEnrolledStat",
    "GeolocationByEducationLevel",
    "ConsentByDirection",
    "ConsentContractSummary",
    "ContractConsentRatio",
    "StatisticByDirection",
    "ApplicationDynamicDay",
    "ApplicationDynamicByLevel",
    "QuotaSummaryStatistic",
    "QuotaByDirection",
]
