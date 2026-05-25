from typing import List

from repositories import ApplicationRepository
from schemas import (
    ConsentByDirection,
    ConsentContractSummary,
    ContractByDirection,
    ContractConsentRatio,
    ConsentContractGeneral,
    DynamicSummaryStatistic,
    ApplicationDynamicDay,
    ApplicationDynamicByLevel,
    ApplicationDynamicPeriod,
    QuotaSummaryStatistic,
    QuotaByDirection,
    QuotaGeneral,
    ApplicationStatistic
)


class ApplicationSelector:
    """
    Получение и обработка данных для стадии подачи заявлений
    """

    def __init__(
        self,
        form_bachelor: int = 1,
        form_master: int = 1,
        form_postgraduate: int = 1,
        education_form: int = 1,
        financing_type: int = 1
    ):
        self.form_bachelor = form_bachelor
        self.form_master = form_master
        self.form_postgraduate = form_postgraduate
        self.education_form = education_form
        self.financing_type = financing_type
        self.repo = ApplicationRepository()

    @staticmethod
    async def dynamic_by_level(
        education_level: int,
        education_form: int,
        financing_type: int
    ) -> ApplicationDynamicPeriod:
        """ Статистика заявлений по дням для двух последних годов """
        repo = ApplicationRepository()

        default_params = {
            "level": education_level,
            "financing_type": financing_type,
            "education_form": education_form
        }

        current = await repo.get_dynamic_by_peroid(**default_params)

        previous = await repo.get_dynamic_by_peroid(
            **default_params,
            current=False
        )

        return ApplicationDynamicPeriod(
            current=[
                ApplicationDynamicDay(**dict(obj._mapping)) for obj in current  # Преобразуем Row в словарь
            ],
            previous=[
                ApplicationDynamicDay(**dict(obj._mapping)) for obj in previous  # Преобразуем Row в словарь
            ]
        )

    @staticmethod
    async def consent_directions(level: int = 3, education_form: int = 1) -> List[ConsentByDirection]:
        """ Статистика согласий по уровню образования и форме обучения """
        repo = ApplicationRepository()

        return [
            ConsentByDirection(**dict(item._mapping))
            for item in await repo.get_consent_directions(
                level=level,
                education_form=education_form
            )
        ]

    @staticmethod
    async def consent_contract_ratio(level: int = 3, education_form: int = 1) -> List[ContractConsentRatio]:
        """ Соотношение согласий и договоров по уровню образования и форме обучения"""
        repo = ApplicationRepository()

        return [
            ContractConsentRatio.model_validate(item) for item in await repo.get_contract_consent_ratio(
                level=level,
                education_form=education_form
            )
        ]

    @staticmethod
    async def quota_direction(financing_method: int = 2) -> List[QuotaByDirection]:
        """ Статистика квот по направлениям """
        repo = ApplicationRepository()

        return [
            QuotaByDirection.model_validate(dict(item._mapping))
            for item in await repo.get_quota_direction(
                financing_method=financing_method
            )
        ]

    @staticmethod
    async def contract_directions(level: int = 3, education_form: int = 1) -> List[ContractByDirection]:
        """ Статистика договоров по уровню образования и форме обучения """
        repo = ApplicationRepository()

        return [
            ContractByDirection(**dict(item._mapping))
            for item in await repo.get_contract_direcitons(
                level=level,
                education_form=education_form
            )
        ]

    async def get_summary(self):
        """ Обработка базовой статистики """
        return DynamicSummaryStatistic.model_validate(
            await self.repo.get_summary()
        )

    async def _get_level_by_days(self) -> ApplicationDynamicByLevel:
        """ Формирование объекта  для получения всех уровней по дням """
        return ApplicationDynamicByLevel.model_validate({
            "bachelor": await ApplicationSelector.dynamic_by_level(
                education_level=3,
                education_form=self.education_form,
                financing_type=self.financing_type
            ),
            "master": await ApplicationSelector.dynamic_by_level(
                education_level=2,
                education_form=self.education_form,
                financing_type=self.financing_type
            ),
            "postgraduate": await ApplicationSelector.dynamic_by_level(
                education_level=1,
                education_form=self.education_form,
                financing_type=self.financing_type
            ),
        }
        )

    async def get_consent_summary(self) -> ConsentContractSummary:
        """ Обработка резюме статистики по согласиям/договорам """
        return ConsentContractSummary.model_validate(
            await self.repo.get_consents_contracts_summary()
        )

    async def get_consent_contracts(self) -> ConsentContractGeneral:
        """ Комплексные данные для согласий/договоров """
        return ConsentContractGeneral.model_validate({
            "summary_consent_contracts": await self.get_consent_summary(),
            "consent_by_direction": await ApplicationSelector.consent_directions(
                level=3,
                education_form=self.education_form
            ),
            "contract_by_direction": await ApplicationSelector.contract_directions(
                level=3,
                education_form=self.education_form
            ),
            "consent_contracts_ratio_by_direction": await ApplicationSelector.consent_contract_ratio(
                level=3,
                education_form=self.education_form
            )
        })

    async def quota_summary(self) -> QuotaSummaryStatistic:
        """ Обработке резюме по квотам """
        return QuotaSummaryStatistic.model_validate(
            await self.repo.get_quota_summary()
        )

    async def get_quota_stat(self) -> QuotaGeneral:
        return QuotaGeneral.model_validate({
            "quota_statistics": await self.quota_summary(),
            "quota_by_direction": await ApplicationSelector.quota_direction(
                financing_method=2
            )
        })

    async def get_application_stage(self) -> ApplicationStatistic:
        """ Комплексный набор данных """
        return ApplicationStatistic.model_validate({
            "summary_statistics": await self.get_summary(),
            "applications_dynamic_by_period": await self._get_level_by_days(),
            "consent_contracts": await self.get_consent_contracts(),
            "quota": await self.get_quota_stat()
        })
