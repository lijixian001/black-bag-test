from django.db import models
from utils.base import BaseModel
from apps.interfaces.models import Api
from selenium.webdriver.common.by import By
from appium.webdriver.common.appiumby import AppiumBy
from selenium import webdriver


class Element(BaseModel):

    class ByChoice(models.TextChoices):
        ID = By.ID, 'id'
        XPATH = By.XPATH, "xpath"
        LINK_TEXT = By.LINK_TEXT, "link text"
        PARTIAL_LINK_TEXT = By.PARTIAL_LINK_TEXT, "partial link text"
        NAME = By.NAME, "name"
        TAG_NAME = By.TAG_NAME, "tag name"
        CLASS_NAME = By.CLASS_NAME, "class name"
        CSS_SELECTOR = By.CSS_SELECTOR, "css selector"
        IOS_PREDICATE = AppiumBy.IOS_PREDICATE, '-ios predicate string'
        IOS_CLASS_CHAIN = AppiumBy.IOS_CLASS_CHAIN, '-ios class chain'
        ANDROID_UIAUTOMATOR = AppiumBy.ANDROID_UIAUTOMATOR, '-android uiautomator'
        ANDROID_VIEWTAG = AppiumBy.ANDROID_VIEWTAG, '-android viewtag'
        ANDROID_DATA_MATCHER = AppiumBy.ANDROID_DATA_MATCHER, '-android datamatcher'
        ANDROID_VIEW_MATCHER = AppiumBy.ANDROID_VIEW_MATCHER, '-android viewmatcher'
        ACCESSIBILITY_ID = AppiumBy.ACCESSIBILITY_ID, 'accessibility id'
        IMAGE = AppiumBy.IMAGE, '-image'
        CUSTOM = AppiumBy.CUSTOM, '-custom'
        FLUTTER_INTEGRATION_SEMANTICS_LABEL = AppiumBy.FLUTTER_INTEGRATION_SEMANTICS_LABEL, '-flutter semantics label'
        FLUTTER_INTEGRATION_TYPE = AppiumBy.FLUTTER_INTEGRATION_TYPE, '-flutter type'
        FLUTTER_INTEGRATION_KEY = AppiumBy.FLUTTER_INTEGRATION_KEY, '-flutter key'
        FLUTTER_INTEGRATION_TEXT = AppiumBy.FLUTTER_INTEGRATION_TEXT, '-flutter text'
        FLUTTER_INTEGRATION_TEXT_CONTAINING = AppiumBy.FLUTTER_INTEGRATION_TEXT_CONTAINING, '-flutter text containing'

    project = models.ForeignKey('projects.Project', on_delete=models.CASCADE)
    page = models.ForeignKey('envs.Page', on_delete=models.PROTECT)
    name = models.CharField(verbose_name='元素名称', max_length=20, unique=True, error_messages={'unique': '元素名称已存在'})
    type = models.CharField(verbose_name='元素类型', default='web', max_length=20)
    by = models.CharField(verbose_name='元素定位方式', choices=ByChoice.choices, default=ByChoice.XPATH, max_length=50)
    value = models.CharField(verbose_name='元素定位值', max_length=200)
    ios_by = models.CharField(verbose_name='IOS元素定位方式', choices=ByChoice.choices, default=ByChoice.XPATH,
                              max_length=50, null=True, blank=True)
    ios_value = models.CharField(verbose_name='IOS元素定位值', max_length=200, null=True, blank=True)

    class Meta:
        db_table = 'tb_element'
        verbose_name = '元素表'
        verbose_name_plural = verbose_name
