from fastapi import APIRouter
from typing import List

from services import ApplicationSelector
from schemas import (
    ApplicationStatistic,
    ApplicationDynamicPeriod,
    ConsentByDirection,
    ContractByDirection,
    ContractConsentRatio,
    QuotaByDirection
)
from enums import (
    FinancingType,
    EducationForm,
    EducationLevel,
    QuotaFinancingMethod
)


router = APIRouter(
    prefix="/application",
    tags=["application"],
)


""" Общая статистика """


@router.get(
    "/",
    response_model=ApplicationStatistic,
    summary="Получение статистики по этапу подачи заявлений"
)
async def get_index(form_bachelor: int = 1, form_master: int = 1, form_postgraduate: int = 1, education_form: int = 1, financing_type: int = 1):
    """ Комплексная статистика по этапу подачи заявлений """
    selector = ApplicationSelector(
        form_bachelor=form_bachelor,
        form_master=form_master,
        form_postgraduate=form_postgraduate,
        education_form=education_form,
        financing_type=financing_type
    )

    return await selector.get_application_stage()


@router.get(
    "/dynamic/{level}/{form}/{financing_type}",
    response_model=ApplicationDynamicPeriod,
    summary="Динамика заявлений по дням"
)
async def get_dynamic(level: EducationLevel, form: EducationForm, financing_type: FinancingType):
    """
    Ежедневная статистика динамики заявлений
    по уровню образования, форме обучения и типу финансирования
    """
    return await ApplicationSelector.dynamic_by_level(
        education_level=level.value,
        education_form=form.value,
        financing_type=financing_type.value
    )


""" Согласия и договоры """


@router.get(
    "/consent/{level}/{form}",
    response_model=List[ConsentByDirection],
    summary="Статистика согласий по направлениям"
)
async def get_consents(level: EducationLevel, form: EducationForm):
    """
    Статистика согласий направлений
    по уровню образования и форме обучения
    """
    return await ApplicationSelector.consent_directions(
        level=level.value,
        education_form=form.value
    )


@router.get(
    "/contract/{level}/{form}",
    response_model=List[ContractByDirection],
    summary="Статистика договоров по направлениям"
)
async def get_contracts(level: EducationLevel, form: EducationForm):
    """
    Статистика договоров направлений
    по уровню образования и форме обучения
    """
    return await ApplicationSelector.consent_directions(
        level=level.value,
        education_form=form.value
    )


@router.get(
    "/consent-contract/{level}/{form}",
    response_model=List[ContractConsentRatio],
    summary="Соотношение согласий и договоров по направлениям"
)
async def get_consent_contract_ration(level: EducationLevel, form: EducationForm):
    """
    Соотношение договор и согласий направления
    по уровню образования и форме обучения
    """
    return await ApplicationSelector.consent_contract_ratio(
        level=level.value,
        education_form=form.value
    )


""" Квоты """


@router.get(
    "/quota/{financing_method}",
    response_model=List[QuotaByDirection],
    summary="Статистика квот по направлениям"
)
async def get_quota(financing_method: QuotaFinancingMethod):
    """
    Статистика квот направлений
    по виду квоту (Доступны: Особая, Отдельная)
    """
    return await ApplicationSelector.quota_direction(
        financing_method=financing_method.value
    )
