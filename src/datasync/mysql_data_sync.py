"""
将mall业务库中数据迁移到Neo4j中
1、产品数据：
select ski.id sku_id,
           ski.sku_name,
           spi.spu_name,
           bc3.name   category3_name,
           bc2.name   category2_name,
           bc1.name   category1_name,
           bt.tm_name trademark_name
    from sku_info ski
             left join spu_info spi on ski.spu_id = spi.id
             left join base_category3 bc3 on spi.category3_id = bc3.id
             left join base_category2 bc2 on bc3.category2_id = bc2.id
             left join base_category1 bc1 on bc2.category1_id = bc1.id
             left join base_trademark bt on spi.tm_id = bt.id

2、商品属性数据：
select sku_id, attr_name, value_name attr_value
        from sku_attr_value
        union all
select sku_id,
       sale_attr_name,
       sale_attr_value_name
from sku_sale_attr_value
"""