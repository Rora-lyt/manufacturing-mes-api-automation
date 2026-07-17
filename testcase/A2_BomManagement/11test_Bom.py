import allure
import pytest
from common.parameters_util import read_testcase_file
from common.requests_util import RequestUtil
@allure.epic("cms2.0")
@allure.feature("工程管理")
class TestCreat:

    # @allure.story("接口名称：导入工序列表")
    # @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/A2_BomManagement/import_WorkSections.yaml'))
    # def test_import_WorkSections(self, caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)

    # @allure.story("接口名称：创建产品")
    # @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/A2_BomManagement/create_Products.yaml'))
    # def test_create_Products(self, caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)
    #
    # @allure.story("接口名称：导入配方")
    # @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/A2_BomManagement/import_Formulars.yaml'))
    # def test_import_Formulars(self, caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)
    #
    # @allure.story("接口名称：查询工艺路线")
    # @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/A2_BomManagement/get_ProcessRoutes.yaml'))
    # def test_get_ProcessRoutes(self, caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)
    #
    @allure.story("接口名称：查询物料信息")
    @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/A2_BomManagement/get_Materials.yaml'))
    def test_get_Materials(self, caseinfo):
        allure.dynamic.title(caseinfo['name'])
        allure.dynamic.description(caseinfo['name'])
        RequestUtil().analysis_yaml(caseinfo)
    #
    # @allure.story("接口名称：创建BOM")
    # @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/A2_BomManagement/create_Bom.yaml'))
    # def test_create_Bom(self, caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)
    #
    # @allure.story("接口名称：查询BOM")
    # @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/A2_BomManagement/get_Bom.yaml'))
    # def test_get_Bom(self, caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)
    #
    # @allure.story("接口名称：编辑BOM工序物料")
    # @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/A2_BomManagement/put_Bom.yaml'))
    # def test_put_Bom(self, caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)
    #
    # @allure.story("接口名称：删除BOM")
    # @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/A2_BomManagement/delete_Bom.yaml'))
    # def test_delete_Bom(self, caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)
    #
    # @allure.story("接口名称：编辑BOM名称")
    # @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/A2_BomManagement/put_BomName.yaml'))
    # def test_put_BomName(self, caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)
    #
    # @allure.story("接口名称：导出BOM")
    # @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/A2_BomManagement/export_Bom.yaml'))
    # def test_export_Bom(self, caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)
    #
    # @allure.story("接口名称：导入BOM")
    # @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/A2_BomManagement/import_Bom.yaml'))
    # def test_import_Bom(self, caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)
