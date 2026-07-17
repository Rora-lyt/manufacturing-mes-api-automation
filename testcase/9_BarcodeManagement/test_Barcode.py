import allure
import pytest
from common.parameters_util import read_testcase_file
from common.requests_util import RequestUtil
@allure.epic("cms2.0")
@allure.feature("工程管理")
class TestCreat():
    # @allure.story("接口名称：条码解析")
    # @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/9_BarcodeManagement/analyze_Barcode.yaml'))
    # def test_analyze_Barcode(self, caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)
    #
    # @allure.story("接口名称：创建条码解析规则")
    # @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/9_BarcodeManagement/create_BarcodeRule.yaml'))
    # def test_create_BarcodeRule(self, caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)
    #
    # @allure.story("接口名称：删除条码解析规则")
    # @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/9_BarcodeManagement/delete_BarcodeRule.yaml'))
    # def test_delete_BarcodeRule(self, caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)

    # @allure.story("接口名称：查询条码解析规则")
    # @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/9_BarcodeManagement/get_BarcodeRule.yaml'))
    # def test_get_BarcodeRule(self, caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)

    # @allure.story("接口名称：创建条码生成规则")
    # @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/9_BarcodeManagement/create_BarcodeGenerationRule.yaml'))
    # def test_create_BarcodeGenerationRule(self, caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)
    #
    # @allure.story("接口名称：查询条码生成规则")
    # @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/9_BarcodeManagement/get_BarcodeGenerationRule.yaml'))
    # def test_get_BarcodeGenerationRule(self, caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)
    #
    # @allure.story("接口名称：修改条码生成规则")
    # @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/9_BarcodeManagement/put_BarcodeGenerationRule.yaml'))
    # def test_put_BarcodeGenerationRule(self, caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)
    #
    # @allure.story("接口名称：删除条码生成规则")
    # @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/9_BarcodeManagement/delete_BarcodeGenerationRule.yaml'))
    # def test_delete_BarcodeGenerationRule(self, caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)

    # @allure.story("接口名称：创建条码校验规则")
    # @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/9_BarcodeManagement/create_BarcodeVerificationRule.yaml'))
    # def test_create_BarcodeVerificationRule(self, caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)

    @allure.story("接口名称：查询条码校验规则")
    @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/9_BarcodeManagement/get_BarcodeVerificationRule.yaml'))
    def test_get_BarcodeVerificationRule(self, caseinfo):
        allure.dynamic.title(caseinfo['name'])
        allure.dynamic.description(caseinfo['name'])
        RequestUtil().analysis_yaml(caseinfo)

    # @allure.story("接口名称：修改条码校验规则")
    # @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/9_BarcodeManagement/put_BarcodeVerificationRule.yaml'))
    # def test_put_BarcodeVerificationRule(self, caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)

    # @allure.story("接口名称：删除条码校验规则")
    # @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/9_BarcodeManagement/delete_BarcodeVerificationRule.yaml'))
    # def test_delete_BarcodeVerificationRule(self, caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)



























