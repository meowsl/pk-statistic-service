from typing import List

from repositories import EnrolledRepository
from schemas import (
    EnrolledStatistic,
    BasicStats,
    LocationStat,
    EgeStatByDirection,
    SummaryStat,
    DirectionByEducationlevel,
    GeolocationByEducationLevel
)


class EnrolledSelector:
    """
    Получение и обработка данных для стадии зачисления
    """

    def __init__(
        self,
        form_bachelor: int = 1,
        form_master: int = 1,
        form_postgraduate: int = 1,
        education_form: int = 1
    ):
        self.form_bachelor = form_bachelor
        self.form_master = form_master
        self.form_postgraduate = form_postgraduate
        self.education_form = education_form
        self.repo = EnrolledRepository()

    @staticmethod
    async def get_basic_level(level: int = 1, education_form: int = 1) -> List[DirectionByEducationlevel]:
        """
        Получение базовой статистики по направлениям
        для указанных уровня и формы образования
        """
        repo = EnrolledRepository()

        return [
            DirectionByEducationlevel.model_validate(stat)
            for stat in await repo.get_level_stats(level_type=level, education_form=education_form)
        ]

    @staticmethod
    async def get_location_level(level: int = 1, education_form: int = 1) -> GeolocationByEducationLevel:
        """
        Получение ГЕО статистики по направлениям
        для указанных уровня и формы образования
        """
        repo = EnrolledRepository()

        return GeolocationByEducationLevel.model_validate(
            await repo.get_geo_by_level(
                level=level, education_form=education_form
            )
        )

    async def get_basic_stats(self) -> BasicStats:
        """ Получение базовой статистики (BasicStats) """
        return BasicStats(
            summary=SummaryStat.model_validate(
                await self.repo.get_basic_stats()
            ),
            bachelor=await EnrolledSelector.get_basic_level(
                level=3,
                education_form=self.form_bachelor
            ),
            master=await EnrolledSelector.get_basic_level(
                level=2,
                education_form=self.form_master
            ),
            postgraduate=await EnrolledSelector.get_basic_level(
                level=1,
                education_form=self.form_postgraduate
            )
        )

    async def get_location_stats(self) -> LocationStat:
        """ Получение ГЕО статистики (LocationStat) """
        return LocationStat.model_validate(await self.repo.get_location_geo())

    async def get_ege_stats(self) -> List[EgeStatByDirection]:
        """ Получение списка статистики ЕГЭ """

        ege_list = await self.repo.get_ege_stat(education_form=self.education_form)
        ege_list = [EgeStatByDirection.model_validate(ege_obj) for ege_obj in ege_list]

        return ege_list

    async def get_enrolled_stage(self) -> EnrolledStatistic:
        """ Получение полной статистики этапа зачисления (EnrolledStatistic) """

        return EnrolledStatistic(
            basic_stats=await self.get_basic_stats(),
            location_stats=await self.get_location_stats(),
            ege_score=await self.get_ege_stats()
        )
