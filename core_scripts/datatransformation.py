import pandas as pd
import logging
from sqlalchemy import create_engine

from common_utilities.utilities import data_transfer_layer, database_connection
from etlconfig import *


#logger setup
logging.basicConfig(
    filename="application_logs/etljob.log",
    filemode='a',
    format='%(asctime)s-%(levelname)s-%(message)s',
    level=logging.INFO

)
logger=logging.getLogger(__name__)

#database connection
mysql_conn=database_connection("mysql")
oracle_conn=database_connection("oracle")


class DataTransformation:
    def sales_filter_transformation(self,source_query,source_db):
        try:
            logger.info(f"filter transformation has been started on sales data")
            df=data_transfer_layer(query,source_db)
            df.to_sql("filtered_sales_data",mysql_conn,index=False)
            logger.info(f"filter transformation is completed successfully")
        except Exception as e:
            logger.error(f"Error occurred while performing filter transformation on sales data :{e}")

    def sales_router_transformation_high_region(self,source_query,source_db):
        try:
            logger.info(f"Router transformation has been started on sales data")
            df = data_transfer_layer(query, source_db)
            df.to_sql("sales_data_high",mysql_conn,index=False)
            logger.info(f"Router transformation is completed successfully")
        except Exception as e:
            logger.error(f"Error occurred while performing router transformation on sales data :{e}")

    def sales_router_transformation_low_region(self,source_query,source_db):
        try:
            logger.info(f"Router transformation has been started on sales data")
            df=data_transfer_layer(query,source_db)
            df.to_sql("sales_data_low",mysql_conn,index=False)
            logger.info(f"Router transformation is completed successfully")
        except Exception as e:
            logger.error(f"Error occurred while performing router transformation on sales data :{e}")

    def sales_aggregator_transformation(self,source_query,source_db):
        try:
            logger.info(f"aggregator transformation has been started")
            df=data_transfer_layer(query,source_db)
            df.to_sql("monthly_sales_summary_source",mysql_conn,index=False)
            logger.info(f"aggregator transformation is completed successfully")
        except Exception as e:
            logger.error(f"Error occurred while performing aggregator transformation on sales data :{e}")

    def sales_joiner_transformation(self,source_query,source_db):
        try:
            logger.info(f"Joiner transformation has been started")
            df=data_transfer_layer(query,source_db)
            df.to_sql("sales_with_details",mysql_conn,index=False)
            logger.info(f"Joiner transformation is completed successfully")
        except Exception as e:
            logger.error(f"Error occurred while performing joiner transformation on sales data :{e}")

    def inventory_aggregator_transformation(self,source_query,source_db):
        try:
            logger.info(f"Inventory aggregator transformation has been started")
            df=data_transfer_layer(query,source_db)
            df.to_sql("aggregated_inventory_level",mysql_conn,index=False)
            logger.info(f"Inventory aggregator transformation is completed successfully")
        except Exception as e:
            logger.error(f"Error occurred while performing joiner transformation on sales data :{e}")




if __name__=="__main__":
    dt=DataTransformation()

    #Source Queries
    filter_transformation_query=query="""select * from sales_data_stage where sale_date >= '2024-09-10'"""
    router_transformation_high_query="""select * from filtered_sales_data where lower(region)='high'"""
    router_transformation_low_query="""select * from filtered_sales_data where lower(region)='low'"""
    aggregator_transformation_query="""select product_id,year(sale_date) as year, month(sale_date) as month ,sum(quantity*price) as total_sales from filtered_sales_data
                    group by product_id,year(sale_date),month(sale_date)"""
    joiner_transformation_query="""select fs.sales_id,fs.quantity,fs.price,fs.quantity*fs.price as sales_amount,fs.sale_date,p.product_id,p.product_name,s.store_id,s.store_name
                    from filtered_sales_data as fs inner join product_data_stage as p on fs.product_id = p.product_id
                    inner join stag_stores as s on fs.store_id = s.store_id"""
    inventory_agg_transformation_query="""select store_id,sum(quantity_on_hand) as total_inventory from inventory_data_stage group by store_id"""

    #Calling functions
    dt.sales_filter_transformation(filter_transformation_query,mysql_conn)
    dt.sales_router_transformation_high_region(router_transformation_high_query,mysql_conn)
    dt.sales_router_transformation_low_region(router_transformation_low_query,mysql_conn)
    dt.sales_aggregator_transformation(aggregator_transformation_query,mysql_conn)
    dt.sales_joiner_transformation(joiner_transformation_query,mysql_conn)
    dt.inventory_aggregator_transformation(inventory_agg_transformation_query,mysql_conn)




