import sys
from pathlib import Path
PROJECT_ROOT= Path(__file__).parent.parent.parent
sys.path.insert(0, str(PROJECT_ROOT))
sys.path.insert(0, str(PROJECT_ROOT /"external_lib"/"uie_pytorch"))
from uie_predictor import UIEPredictor # type:ignore
from pprint import pprint
from src.schema.config import get_config

# 1、默认下载模型
# schema = ['时间', '选手', '赛事名称', '国家', '得分'] # Define the schema for entity extraction
# ie = UIEPredictor(model='uie-base', schema=schema)
# pprint(ie("2月8日上午北京冬奥会自由式滑雪女子大跳台决赛中中国选手谷爱凌以188.25分获得金牌！"))

# 2、指定模型位置进行实体抽取
# schema = ['时间', '选手', '赛事名称', '国家', '得分'] # Define the schema for entity extraction
# ie = UIEPredictor(
#     model='uie-base',
#     schema=schema,
#     task_path=get_config().pre_trained_dir /"uie_base_pytorch" #设置模型位置
# )
# pprint(ie("2月8日上午北京冬奥会自由式滑雪女子大跳台决赛中中国选手谷爱凌以188.25分获得金牌！"))
"""
[{'国家': [{'end': 26,
          'probability': np.float32(0.9736818),
          'start': 24,
          'text': '中国'}],
  '得分': [{'end': 39,
          'probability': np.float32(0.9880465),
          'start': 32,
          'text': '188.25分'}],
  '时间': [{'end': 6,
          'probability': np.float32(0.985738),
          'start': 0,
          'text': '2月8日上午'}],
  '赛事名称': [{'end': 23,
            'probability': np.float32(0.85030854),
            'start': 6,
            'text': '北京冬奥会自由式滑雪女子大跳台决赛'}],
  '选手': [{'end': 31,
          'probability': np.float32(0.89815384),
          'start': 28,
          'text': '谷爱凌'}]}]
"""

# schema = {'竞赛名称': ['主办方', '承办方', '已举办次数']} # Define the schema for relation extraction
# ie.set_schema(schema) # Reset schema
# pprint(ie('2022语言与智能技术竞赛由中国中文信息学会和中国计算机学会联合主办，百度公司、中国中文信息学会评测工作委员会和中国计算机学会自然语言处理专委会承办，已连续举办4届，成为全球最热门的中文NLP赛事之一。'))
"""
[{'竞赛名称': [{'end': 13,
            'probability': np.float32(0.7825388),
            'relations': {'主办方': [{'end': 22,
                                   'probability': np.float32(0.8421713),
                                   'start': 14,
                                   'text': '中国中文信息学会'},
                                  {'end': 30,
                                   'probability': np.float32(0.7580802),
                                   'start': 23,
                                   'text': '中国计算机学会'}],
                          '已举办次数': [{'end': 82,
                                     'probability': np.float32(0.46712977),
                                     'start': 80,
                                     'text': '4届'}],
                          '承办方': [{'end': 55,
                                   'probability': np.float32(0.70004934),
                                   'start': 40,
                                   'text': '中国中文信息学会评测工作委员会'},
                                  {'end': 39,
                                   'probability': np.float32(0.82927024),
                                   'start': 35,
                                   'text': '百度公司'},
                                  {'end': 72,
                                   'probability': np.float32(0.61934745),
                                   'start': 56,
                                   'text': '中国计算机学会自然语言处理专委会'}]},
            'start': 0,
            'text': '2022语言与智能技术竞赛'}]}]
"""

# 3、使用UIE的基座模型
# schema = ["商品", "颜色","版本", "分辨率"]
# ie = UIEPredictor(
#     model="uie-base",
#     schema=schema,
#     task_path=get_config().pre_trained_dir/"uie_base_pytorch"
# )
# pprint(ie( "小米12S Ultra 骁龙8+旗舰处理器 徕卡光学镜头 2K超视感屏 120Hz高刷 67W快充8GB+128GB 冷杉绿 5G手机"))
# # """
# [{'颜色': [{'end': 62,
#           'probability': np.float32(0.5169821),
#           'start': 59,
#           'text': '冷杉绿'}]}]
# """

# 4、使用UIE的微调模型
schema = ["商品", "颜色", "版本", "运行内存"]
ie = UIEPredictor(
    model="uie-base",
    schema=schema,
    task_path=get_config().checkpoint_dir /"uie"/"model_best"
)
pprint(ie( "小米12S Ultra 骁龙8+旗舰处理器 徕卡光学镜头 2K超视感屏 120Hz高刷 67W快充8GB+128GB 冷杉绿 5G手机"))
"""
[{'商品': [{'end': 11,
          'probability': np.float32(0.9996733),
          'start': 0,
          'text': '小米12S Ultra'}],
  '版本': [{'end': 58,
          'probability': np.float32(0.9995178),
          'start': 49,
          'text': '8GB+128GB'}],
  '运行内存': [{'end': 52,
            'probability': np.float32(0.99658835),
            'start': 49,
            'text': '8GB'}],
  '颜色': [{'end': 62,
          'probability': np.float32(0.999913),
          'start': 59,
          'text': '冷杉绿'}]}]
"""