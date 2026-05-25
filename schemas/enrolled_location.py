""" Схемы ГЕО статистики по зачисленным """

from fastapi_camelcase import CamelModel
from pydantic import Field
from typing import List


class EnrolledGeo(CamelModel):
    """ Общие сведения по зачисленным """

    involved_regions: int = Field(
        ...,
        description="Количество регионов"
    )

    enrolled_from_rostov: int = Field(
        ...,
        description="Зачислено абитуриентов из Ростовской области"
    )

    other_regions: int = Field(
        ...,
        description="Зачислено абитуриентов из других областей"
    )

    involved_countries: int = Field(
        ...,
        description="Количество стран"
    )

    enrolled_from_russia: int = Field(
        ...,
        description="Зачислено из РФ"
    )

    enrolled_other_citizensip: int = Field(
        ...,
        description="Зачислено иностранцев"
    )


class RegionEnrolledStat(CamelModel):
    """ Статистика по регионам """
    region_id: int = Field(
        ...,
        description="Внутренний идентификатор региона"
    )

    region: str = Field(
        ...,
        description="Наименование региона"
    )

    region_enrolled: int = Field(
        ...,
        description="Количество зачисленных по региону"
    )


class CountryEnrolledStat(CamelModel):
    """ Статистика по странам """
    country_id: int = Field(
        ...,
        description="Внутренний идентификатор страны"
    )

    country_name: str = Field(
        ...,
        description="Название страны"
    )

    count_enroll_country: int = Field(
        ...,
        description="Количество зачисленных из страны"
    )


class GeolocationByEducationLevel(CamelModel):
    """ Данные для уровней образования по геолокации """
    enrolled_by_region: List[RegionEnrolledStat] = Field(
        ...,
        description="Статистика по регионам"
    )

    enrolled_by_country: List[CountryEnrolledStat] = Field(
        ...,
        description="Статистика по странам"
    )


class LocationStat(CamelModel):
    """ Общая статистика по геолокации """

    enrolled_geo: EnrolledGeo = Field(
        ...,
        description="Общая информация"
    )

    bachelor: GeolocationByEducationLevel = Field(
        ...,
        description="Статистика по бакалавриату"
    )

    master: GeolocationByEducationLevel = Field(
        ...,
        description="Статистика по магистратуре"
    )

    postgraduate: GeolocationByEducationLevel = Field(
        ...,
        description="Статистика по аспирантуре"
    )
