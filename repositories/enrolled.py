from sqlalchemy import text

from config import engine
from .helper import get_sql_query


class EnrolledRepository:
    """ Репозиторий для этапа зачисления """

    async def _complete_sql_query(self, filename: str, params: dict = None):
        """ Выполнение SQL запроса """
        if "general/" not in filename:
            filename = "enrolled/" + filename

        query = get_sql_query(filename)

        async with engine.connect() as conn:
            result = await conn.execute(
                text(query), params
            )

        return result

    async def get_basic_stats(self) -> dict:
        """ Получение общей статистики """
        kcp = (
            await self._complete_sql_query(
                filename="general/count_kcp"
            )
        ).scalar() or 0

        commercial_plan = (
            await self._complete_sql_query(
                filename="general/commercial_plan"
            )
        ).scalar() or 0

        enrolled_students_budget = (
            await self._complete_sql_query(
                filename="get_basic_stats_enrolled_students_budget"
            )
        ).scalar() or 0

        enrolled_students_commercial = (
            await self._complete_sql_query(
                filename="get_basic_stats_enrolled_students_commercial"
            )
        ).scalar() or 0

        return {
            "kcp": kcp,
            "enrolled_students_budget": enrolled_students_budget,
            "commercial_plan": commercial_plan,
            "enrolled_students_commercial": enrolled_students_commercial,
        }

    async def get_level_stats(self, level_type: int, education_form: int = None) -> list:
        """ Получение статистики по направлениям для конкретного уровня """

        result = await self._complete_sql_query(
            filename="get_level_stats",
            params={
                "education_form": education_form,
                "level_type": level_type
            }
        )

        result_list = []

        for row in result:
            result_list.append({
                "direction_code": row[0],
                "direction_name": row[1],
                "seats_amount": int(row[2]) if row[2] else 0,
                "enrolled_amount_budget": int(row[3]) if row[3] else 0,
                "enrolled_amount_commercial": int(row[4]) if row[4] else 0,
            })

        return result_list

    async def get_enrolled_geo(self) -> dict:
        """ Получение общих данных по геолокации """

        involved_regions = (
            await self._complete_sql_query(
                filename="get_enrolled_geo_involved_regions"
            )
        ).scalar() or 0

        enrolled_from_rostov = (
            await self._complete_sql_query(
                filename="get_enrolled_geo_enrolled_from_rostov"
            )
        ).scalar() or 0

        enrolled_other_regions = (
            await self._complete_sql_query(
                filename="get_enrolled_geo_enrolled_other_regions"
            )
        ).scalar() or 0

        involved_countries = (
            await self._complete_sql_query(
                filename="get_enrolled_geo_involved_countries"
            )
        ).scalar() or 0

        enrolled_from_russia = (
            await self._complete_sql_query(
                filename="get_enrolled_geo_enrolled_from_russia"
            )
        ).scalar() or 0

        enrolled_other_citizenship = (
            await self._complete_sql_query(
                filename="get_enrolled_geo_enrolled_other_citizenship"
            )
        ).scalar() or 0

        return {
            "involved_regions": involved_regions,
            "enrolled_from_rostov": enrolled_from_rostov,
            "other_regions": enrolled_other_regions,
            "involved_countries": involved_countries,
            "enrolled_from_russia": enrolled_from_russia,
            "enrolled_other_citizensip": enrolled_other_citizenship
        }

    async def get_geo_by_level(self, level: int, education_form: int = None) -> dict:
        """ Получение данных ГЕО по уровню образования """

        # Запрос статистики по регионам
        enrolled_by_region = await self._complete_sql_query(
            filename="get_geo_by_level_region",
            params={
                "education_form": education_form,
                "level": level
            }
        )

        # Запрос для статистики по странам
        enrolled_by_country = await self._complete_sql_query(
            filename="get_geo_by_level_country",
            params={
                "education_form": education_form,
                "level": level
            }
        )

        enrolled_by_region_list = [
            {"region_id": row[0], "region": row[1], "region_enrolled": row[2]}
            for row in enrolled_by_region
        ]

        enrolled_by_country_list = [
            {"country_id": row[0], "country_name": row[1], "count_enroll_country": row[2]}
            for row in enrolled_by_country
        ]

        return {
            "enrolled_by_region": enrolled_by_region_list,
            "enrolled_by_country": enrolled_by_country_list
        }

    async def get_location_geo(
        self,
        form_bachelor: int = 1,
        form_master: int = 1,
        form_postgraduate: int = 1
    ) -> dict:
        """ Объединение данных по ГЕО """
        return {
            "enrolled_geo": await self.get_enrolled_geo(),
            "bachelor": await self.get_geo_by_level(level=3, education_form=form_bachelor),
            "master": await self.get_geo_by_level(level=2, education_form=form_master),
            "postgraduate": await self.get_geo_by_level(level=1, education_form=form_postgraduate)
        }

    async def get_ege_stat(self, education_form: int = None) -> list:
        """ Получение средних баллов ЕГЭ по направлению """

        result = await self._complete_sql_query(
            filename="get_ege_stat",
            params={
                "education_form": education_form
            }
        )

        result_list = []
        for row in result:
            item = {
                "direction_id": row[0],
                "direction_code": row[1],
                "direction_name": row[2],
                "avg_budget_score": int(row[3]) if row[3] is not None else 0,
                "avg_contract_score": int(row[4]) if row[4] is not None else 0,
            }
            result_list.append(item)

        return result_list
