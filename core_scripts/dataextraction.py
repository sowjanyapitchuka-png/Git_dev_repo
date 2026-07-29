import logging

from pandas import read_sql
from sqlalchemy import create_engine
import oracledb

from common_utilities.utilities import reading_data_loading_to_stage, database_connection
from etlconfig import *

oracledb.init_oracle_client(lib_dir=r"D:\ETL Automation\instantclient-basic-windows.x64-23.26.2.0.0\instantclient_23_0")


#logger setup
logging.basicConfig(
    filename="application_logs/etljob.log",
    filemode='a',
    format='%(asctime)s-%(levelname)s-%(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

#database connection
mysql_conn=database_connection("mysql")
oracle_conn=database_connection("oracle")



class DataExtraction:
    def load_inventory_data(self,file_path,file_type):
        try:
            logger.info(f"Inventory data loading has been started")
            df=reading_data_loading_to_stage(file_path,file_type)
            df.to_sql("inventory_data_stage",mysql_conn,index=False)
            logger.info(f"Inventory data loading has been completed successfully")
        except Exception as e:
            logger.error(f"Data loading as been failed with error :{e}")

    def load_product_data(self,file_path,file_type):
        try:
            logger.info(f"Product data loading has been started")
            df=reading_data_loading_to_stage(file_path,file_type)
            df.to_sql("product_data_stage",mysql_conn,index=False)
            logger.info(f"Product data loading has been completed successfully")
        except Exception as e:
            logger.error(f"Data loading as been failed with error :{e}")

    def load_sales_data(self,file_path,file_type):
        try:
            logger.info(f"Sales data loading has been started")
            df=reading_data_loading_to_stage(file_path,file_type)
            df.to_sql("sales_data_stage",mysql_conn,index=False)
            logger.info(f"Sales data loading has been completed successfully")
        except Exception as e:
            logger.error(f"Data loading as been failed with error :{e}")

    def load_supplier_data(self,file_path,file_type):
        try:
            logger.info(f"Inventory data loading has been started")
            df=reading_data_loading_to_stage(file_path,file_type)
            df.to_sql("supplier_data_stage",mysql_conn,index=False)
            logger.info(f"Supplier data loading has been completed successfully")
        except Exception as e:
            logger.error(f"Data loading as been failed with error :{e}")

    def load_stores_data(self):
        try:
            logger.info(f"Stores data loading has been started")
            df=read_sql("""select * from stores""", oracle_conn)
            print(df)
            df.to_sql("stag_stores",mysql_conn,index=False)
            logger.info(f"stores data loading has been completed successfully")
        except Exception as e:
            logger.error(f"stores loading as been failed with error :{e}")


if __name__=="__main__":
    de=DataExtraction()
    de.load_sales_data("Test_data/sales_data.csv","csv")
    de.load_supplier_data("Test_data/supplier_data.json","json")
    de.load_product_data("Test_data/product_data_from_linux.csv","csv")
    de.load_inventory_data("Test_data/inventory_data.xml","xml")
    de.load_stores_data()




