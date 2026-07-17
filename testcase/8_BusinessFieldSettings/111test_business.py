import allure
import pytest
from common.parameters_util import read_testcase_file
from common.requests_util import RequestUtil
@allure.epic("cms2.0")
@allure.feature("工程管理")
class TestCreat():
    @allure.story("接口名称：配置系统字段")
    @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/8_BusinessFieldSettings/set_BusinessFields.yaml'))
    def test_set_BusinessFields(self, caseinfo):
        allure.dynamic.title(caseinfo['name'])
        allure.dynamic.description(caseinfo['name'])
        RequestUtil().analysis_yaml(caseinfo)


    @allure.story("接口名称：获取系统字段配置")
    @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/8_BusinessFieldSettings/get_BusinessFields.yaml'))
    def test_get_BusinessFields(self, caseinfo):
        allure.dynamic.title(caseinfo['name'])
        allure.dynamic.description(caseinfo['name'])
        RequestUtil().analysis_yaml(caseinfo)