import logging

import pandas as pd
from sqlalchemy import create_engine

from etlconfig import *

#logger setup
logging.basicConfig(
    filename="../applicationlogs/etllogs.log",
    filemode='w',
    format="%(asctime)s-%(levelname)s-%(message)s",
    level=logging.INFO
)

logger = logging.getLogger(__name__)

#database connection
mysql_connection=create_engine(f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DATABASE}")


# file to stage loading
def sales_data_loading():
    logger.info("sales data file reading has been started")
    df = pd.read_csv("../Test_Data/sales_data.csv")
    logger.info(f"sales data:\n{df}")
    print (df)
    df.to_sql("sales_data_stag",mysql_connection)
    logger.info("sales data loading has been completed successfully")

def inventory_data_loading():
    try:
        logger.info("inventory data reading has been started")
        df = pd.read_xml("../Test_Data/inventory_data.xml", xpath=".//item")
        logger.info(f"sales data:\n{df}")
        print(df)
        df.to_sql("inventory_data_stag", mysql_connection)
        logger.info("inventory data loading has been completed successfully")
    except Exception as e:
        logger.error(f"Error occurred while loading the inventory data {e}")

def supplier_data_loading():
    try:
        logger.info(f"supplier data loading has been started")
        df=pd.read_json("../Test_Data/supplier_data.json")
        df.to_sql("supplier_data_stag",mysql_connection)
        logger.info("Supplier data loading has been completed successfully")
    except Exception as e:
        logger.error(f"Error occurred while loading supplier data with error :{e}")

def product_data_loading():
    try:
        logger.info("Product data loading has been started")
        product_df=pd.read_csv("../Test_Data/product_data_from_linux.csv")
        product_df.to_sql("product_data_stag",mysql_connection)
        logger.info(f"product data loading has been completed successfully")
    except Exception as e:
        logger.error(f"Error occurred while loading product data with error : {e}")

# Calling the functions
sales_data_loading()
inventory_data_loading()
product_data_loading()
supplier_data_loading()




