from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncEngine

from config.database import (
    engine,
    engine_previous
)
from .helper import get_sql_query


class ApplicationRepository:
    """ Репозиторий для этапа подачи заявлений """

    async def _complete_sql_query(self, filename: str, params: dict = None, engine: AsyncEngine = engine):
        """ Выполнение SQL запроса """
        if "general/" not in filename:
            filename = "application/" + filename

        query = get_sql_query(filename)

        async with engine.connect() as conn:
            result = await conn.execute(
                text(query), params
            )

        return result

    async def get_summary(self) -> dict:
        """ Получение общей статистики """
        kcp = (
            await self._complete_sql_query(
                filename="general/count_kcp"
            )
        ).scalar() or 0

        contract_plan = (
            await self._complete_sql_query(
                filename="general/commercial_plan"
            )
        ).scalar() or 0

        epgu_applications = (
            await self._complete_sql_query(
                filename="get_summary_epgu_applications"
            )
        ).scalar() or 0

        total_applications = (
            await self._complete_sql_query(
                filename="get_summary_total_applications"
            )
        ).scalar() or 0

        total_entrants = (
            await self._complete_sql_query(
                filename="get_summary_total_entrants"
            )
        ).scalar() or 0

        univer_applications = (
            await self._complete_sql_query(
                filename="get_summary_univer_applications"
            )
        ).scalar() or 0

        return {
            "kcp": kcp,
            "contract_plan": contract_plan,
            "epgu_applications": epgu_applications,
            "total_applications": total_applications,
            "total_entrants": total_entrants,
            "univer_applications": univer_applications
        }

    async def get_dynamic_by_peroid(
        self,
        level: int,
        education_form: int,
        financing_type: int,
        current: bool = True
    ) -> list:
        """ Получение статистики количества заявлений по дням"""

        application_list = await self._complete_sql_query(
            filename="get_dynamic_by_peroid",
            params={
                "level": level,
                "education_form": education_form,
                "financing_type": financing_type
            },
            engine=engine if current else engine_previous
        )

        return list(application_list) if application_list else []

    async def get_consents_contracts_summary(self) -> dict:
        """ Резюме статистики по согласиям/договорам """
        total_consent = (
            await self._complete_sql_query(
                filename="get_consents_contracts_summary_total_consents"
            )
        ).scalar() or 0

        total_contract = (
            await self._complete_sql_query(
                filename="get_consents_contracts_summary_total_contract"
            )
        ).scalar() or 0

        total_paid_contract = (
            await self._complete_sql_query(
                filename="get_consents_contracts_summary_total_paid_contract"
            )
        ).scalar() or 0

        return {
            "total_consent": total_consent,
            "total_contract": total_contract,
            "total_paid_contract": total_paid_contract
        }

    async def get_consent_directions(self, level: int, education_form: int) -> list:
        """ Получение списка согласий по направлениям """
        result = await self._complete_sql_query(
            filename="get_consent_directions",
            params={
                "education_level": level,
                "education_form": education_form
            }
        )

        return result

    async def get_contract_direcitons(self, level: int, education_form: int) -> list:
        """ Получение списка договоров по направлениям """
        result = await self._complete_sql_query(
            filename="get_contract_directions",
            params={
                "education_level": level,
                "education_form": education_form
            }
        )

        return result

    async def get_contract_consent_ratio(self, level: int, education_form: int) -> list:
        """ Получение соотношения согласий-договор по направлениям """
        consent_list = sorted(
            await self.get_consent_directions(
                level=level,
                education_form=education_form
            ),
            key=lambda d: d._mapping["direction_code"]
        )

        contract_list = sorted(
            await self.get_contract_direcitons(
                level=level,
                education_form=education_form
            ),
            key=lambda d: d._mapping["direction_code"]
        )

        result = []
        for i in range(len(consent_list)):
            if contract_list[i]._mapping["direction_code"] == consent_list[i]._mapping["direction_code"]:
                combined = dict(contract_list[i]._mapping) | dict(consent_list[i]._mapping)
                result.append(combined)

        return result

    async def get_quota_summary(self) -> dict:
        """ Резюме статистики по квотам  """

        quota_kcp = (
            await self._complete_sql_query(
                filename="get_quota_summary_quota_kcp"
            )
        ).scalar() or 0

        applications = (
            await self._complete_sql_query(
                filename="get_quota_summary_applications"
            )
        ).scalar() or 0

        consents = (
            await self._complete_sql_query(
                filename="get_quota_summary_consents"
            )
        ).scalar() or 0

        return {
            "quota_kcp": quota_kcp,
            "applications": applications,
            "consents": consents
        }

    async def get_quota_direction(self, financing_method: int = 2) -> list:
        """ Получение статистики квот по направлениям (особая / отдельная) """

        result = await self._complete_sql_query(
            filename="get_quota_direction",
            params={
                "financing_method_ids": financing_method
            }
        )

        return result
