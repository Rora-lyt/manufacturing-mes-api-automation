import allure
import pytest
import time
from common.parameters_util import read_testcase_file
from common.requests_util import RequestUtil
from debug_talk import DubugTalk
import requests
from urllib.parse import urlencode

@allure.epic("CMS2.0")
@allure.feature("产品管理")
class TestCreat():
    @allure.story("接口名称：获取鉴权码")
    @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/2_ProductManagement/get_requesttoken.yml'))
    def test_get_requesttoken(self, caseinfo):
        allure.dynamic.title(caseinfo['name'])
        allure.dynamic.description(caseinfo['name'])
        RequestUtil().analysis_yaml(caseinfo)
        time.sleep(5)

    # @allure.story("接口名称：创建产品")
    # @pytest.mark.parametrize('caseinfo',read_testcase_file('/testcase/2_ProductManagement/creat_product.yml'))
    # def test_creat_product(self,caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)

    # @allure.story("接口名称：编辑产品")
    # @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/2_ProductManagement/edit_product.yml'))
    # def test_edit_product(self, caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)
    #
    # @allure.story("接口名称：获取工序id")
    # @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/2_ProductManagement/get_worksection.yml'))
    # def test_get_worksection(self, caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)

    # @allure.story("接口名称：添加SOP")
    # def test_variable_write(self):
    #     url = DubugTalk().get_config("base",
    #                                  "base_url") +r"/api/v1/productmanagement/product/"+DubugTalk().get_extract_data("product_id")+"/step"
    #     header = {"X-Project": "${get_project_Authorization(x_project)}",
    #               "Authorization": "Bearer" +"DubugTalk().get_extract_data('Authorization')"}
    #     header = {"X-Project": DubugTalk().get_extract_data("X-Project"),"Authorization": DubugTalk().get_extract_data("X-Authorization")} # 使用引用方式动态获取X-Project、Authorization
    #
    #     data = {
    #             'dtojsons': "{processId:"+"DubugTalk().get_extract_data('worksection_id')"+ ",'sopSteps':[{sort:0,name:'SOP名称',description:'test'}]"
    #         }不会填
    #     query_string = urlencode(data, doseq=True)
    #     re = requests.put(url=url, headers=header, data=query_string)
    #     assert re.status_code == 200
    #     print(data)



    # @allure.story("接口名称：添加SOP")
    # @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/2_ProductManagement/addSOP_product.yml'))
    # def test_addSOP_product(self, caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)


    # @allure.story("接口名称：删除产品")
    # @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/2_ProductManagement/delete_product.yml'))
    # def test_delete_product(self, caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)
    #
    # @allure.story("接口名称：导出产品")
    # @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/2_ProductManagement/export_product.yml'))
    # def test_export_product(self, caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)
    #
    # @allure.story("接口名称：查询产品")
    # @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/2_ProductManagement/search_product.yml'))
    # def test_search_product(self, caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)
    #
    # @allure.story("接口名称：导入产品")
    # @pytest.mark.parametrize('caseinfo', read_testcase_file('/testcase/2_ProductManagement/import_product.yml'))
    # def test_import_product(self, caseinfo):
    #     allure.dynamic.title(caseinfo['name'])
    #     allure.dynamic.description(caseinfo['name'])
    #     RequestUtil().analysis_yaml(caseinfo)