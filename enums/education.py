from enum import IntEnum


class EducationForm(IntEnum):
    """ Форма обучения """
    FULLTIME = 1  # Очная
    PARTTIME = 2  # Заочная
    MIXED = 3  # Очно-заочная


class EducationLevel(IntEnum):
    """ Уровень образования """
    POSTGRADUATE = 1  # Аспирантура
    MASTER = 2  # Магистратура
    BACHELOR = 3  # Бак./спец.


class FinancingType(IntEnum):
    """ Тип финансирования """
    BUDGET = 1
    COMMERCIAL = 2


class FinancingMethod(IntEnum):
    """ Метод финансирования """
    BUDGET = 1
    QUOTA_SPECIAL = 2
    QUOTA_UNDETALIZED = 3
    COMMERCIAL = 4
    QUOTA_SEPARATE = 5
    QUOTA_DETALIZED = 6


class QuotaFinancingMethod(IntEnum):
    """ Урезанный метод финансировния по квотам """
    QUOTA_SPECIAL = 2
    QUOTA_SEPARATE = 5
