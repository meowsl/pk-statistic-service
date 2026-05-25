from fastapi import APIRouter
from typing import List

from services import EnrolledSelector
from schemas import (
    EnrolledStatistic,
    DirectionByEducationlevel,
    EgeStatByDirection,
    GeolocationByEducationLevel
)
from enums import (
    EducationForm,
    EducationLevel
)


router = APIRouter(
    prefix="/enrolled",
)


@router.get(
    "/",
    tags=["enrolled"],
    response_model=EnrolledStatistic,
    summary="Получение статистики по этапу зачисления",
)
async def get_index(form_bachelor: int = 1, form_master: int = 1, form_postgraduate: int = 1, education_form: int = 1):
    """ Комплексная статистика по этапу зачисления """

    selector = EnrolledSelector(
        form_bachelor=form_bachelor,
        form_master=form_master,
        form_postgraduate=form_postgraduate,
        education_form=education_form
    )

    response = await selector.get_enrolled_stage()

    return response


@router.get(
    "/basic/directions/{level}/{form}",
    tags=["enrolled"],
    response_model=List[DirectionByEducationlevel],
    summary="Статистика зачисленных по уровню образования и форме обучения"
)
async def get_basic_stats_by_form(level: EducationLevel, form: EducationForm):
    """ Получение статистики по направлениям для уровня образования по форме """
    return await EnrolledSelector.get_basic_level(
        level=level.value,
        education_form=form.value
    )


@router.get(
    "/basic/ege/{form}",
    tags=["enrolled"],
    response_model=List[EgeStatByDirection],
    summary="Средний балл ЕГЭ зачисленных по форме обучения"
)
async def get_ege_by_direction(form: EducationForm):
    """ Средний балл ЕГЭ зачисленных по форме обучения """
    selector = EnrolledSelector(education_form=form.value)

    return await selector.get_ege_stats()


@router.get(
    "/basic/geo/{level}/{form}",
    tags=["enrolled"],
    response_model=GeolocationByEducationLevel,
    summary="Статистика географии зачисленных по форме обучения и уровню образования"
)
async def get_location_stat(level: EducationLevel, form: EducationForm):
    """
    Статистика географии зачисленных по форме обучения и уровню образования
    """
    return await EnrolledSelector.get_location_level(
        level=level.value,
        education_form=form.value
    )
