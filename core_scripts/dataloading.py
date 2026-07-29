import pandas as pd
import logging
from sqlalchemy import create_engine, text

from common_utilities.utilities import database_connection, data_loading_layer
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

class DataLoading:
    def data_load_fact_sales_table(self,source_query,target_db):
        logger.info(f"sales data loading has been started")
        data_loading_layer(source_query,target_db)
        logger.info(f"sales data loading has been completed")

    def data_load_fact_inventory_table(self,source_query,target_db):
        logger.info(f"inventory data loading has been started")
        data_loading_layer(source_query, target_db)
        logger.info(f"inventory data loading has been completed")

    def data_load_monthly_sales_summary_table(self,source_query,target_db):
        logger.info(f"monthly sales data loading has been started")
        data_loading_layer(source_query, target_db)
        logger.info(f"monthly sales data loading has been completed")

    def data_load_inventory_level_by_store_table(self,source_query,target_db):
        try:
            logger.info(f"inventory level data loading has been started")
            data_loading_layer(source_query,target_db)
            logger.info(f"inventory level data loading has been completed")
        except Exception as e:
            logger.error(f"Error occurred while loading the data into inventory_level_by_stores table with : {e}")

if __name__=="__main__":

    #Source queries
    fact_sales_query = text("""insert into fact_sales (sales_id,product_id,store_id,quantity,total_sales,sale_date) 
                            select sales_id,product_id,store_id,quantity,sales_amount,sale_date from sales_with_details""")
    fact_inventory_query = text("""insert into fact_inventory(product_id,store_id,quantity_on_hand,last_updated) 
                           select product_id,store_id,quantity_on_hand,last_updated from inventory_data_stage""")
    monthly_sales_summary_query = text("""insert into monthly_sales_summary(product_id,year,month,total_sales ) 
                            select product_id,year,month,total_sales from monthly_sales_summary_source""")
    inventory_level_by_stores_query = text("""insert into inventory_levels_by_store(store_id,total_inventory) 
                            select store_id,total_inventory from  aggregated_inventory_level""")
    dl=DataLoading()
    dl.data_load_inventory_level_by_store_table(inventory_level_by_stores_query,mysql_conn)
    dl.data_load_monthly_sales_summary_table(monthly_sales_summary_query,mysql_conn)
    dl.data_load_fact_sales_table(fact_sales_query,mysql_conn)
    dl.data_load_fact_inventory_table(fact_inventory_query,mysql_conn)





