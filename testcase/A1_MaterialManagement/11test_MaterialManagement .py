import allure
import pytest
from common.parameters_util import read_testcase_file
from common.requests_util import RequestUtil
@allure.epic("cms2.0")
@allure.feature("工程管理")
class TestCreat():
    @allure.story("接口名称：创建物料")
    @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/A1_MaterialManagement/create_Materials.yaml'))
    def test_create_Materials(self, caseinfo):
        allure.dynamic.title(caseinfo['name'])
        allure.dynamic.description(caseinfo['name'])
        RequestUtil().analysis_yaml(caseinfo)
    #
    # @allure.story("接口名称：创建物料编号")
    # @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/A1_MaterialManagement/create_MaterialNumbers.yaml'))
    # def test_create_MaterialNumbers(self, caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)
    #
    # @allure.story("接口名称：查询物料信息")
    # @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/A1_MaterialManagement/get_MaterialInformations.yaml'))
    # def test_get_MaterialInformations(self, caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)
    #
    # @allure.story("接口名称：修改物料")
    # @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/A1_MaterialManagement/put_Material.yaml'))
    # def test_put_Material(self, caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)
    # @allure.story("接口名称：修改物料编号")
    # @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/A1_MaterialManagement/put_MaterialNumber.yaml'))
    # def test_put_MaterialNumber(self, caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)
    #
    # @allure.story("接口名称：删除物料编号")
    # @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/A1_MaterialManagement/delete_MaterialNumbers.yaml'))
    # def test_delete_MaterialNumbers(self, caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)
    #
    # @allure.story("接口名称：删除物料")
    # @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/A1_MaterialManagement/delete_Materials.yaml'))
    # def test_delete_Materials(self, caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)





















