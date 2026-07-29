import logging
from common_utilities.utilities import data_loading, data_base_connection

#logger setup
logging.basicConfig(
    filename="/applicationlogs/etllogs.log",
    filemode='a',
    format="%(asctime)s-%(levelname)s-%(message)s",
    level=logging.INFO
)

logger = logging.getLogger(__name__)

# file to stage loading
class DataExtraction:
    def sales_data_loading(self,file_path,file_type):
        logger.info("sales data file reading has been started")
        df=data_loading(file_path,file_type)
        df.to_sql("sales_data_stag",data_base_connection("mysql"))
        logger.info("sales data loading has been completed successfully")

    def inventory_data_loading(self,file_path,file_type):
        try:
            logger.info("inventory data reading has been started")
            df = data_loading(file_path,file_type)
            df.to_sql("inventory_data_stag", data_base_connection("mysql"))
            logger.info("inventory data loading has been completed successfully")
        except Exception as e:
            logger.error(f"Error occurred while loading the inventory data {e}")

    def supplier_data_loading(self,file_path,file_type):
        try:
            logger.info(f"supplier data loading has been started")
            df=data_loading(file_path,file_type)
            df.to_sql("supplier_data_stag",data_base_connection("mysql"))
            logger.info("Supplier data loading has been completed successfully")
        except Exception as e:
            logger.error(f"Error occurred while loading supplier data with error :{e}")

    def product_data_loading(self,file_path,file_type):
        try:
            logger.info("Product data loading has been started")
            product_df=data_loading(file_path,file_type)
            product_df.to_sql("product_data_stag",data_base_connection("mysql"))
            logger.info(f"product data loading has been completed successfully")
        except Exception as e:
            logger.error(f"Error occurred while loading product data with error : {e}")

# Calling the functions
if __name__=="__main__":
    de=DataExtraction()
    de.sales_data_loading("/Test_Data/sales_data.csv","csv")
    de.inventory_data_loading("/Test_Data/inventory_data.xml", "xml")
    de.product_data_loading("/Test_Data/product_data_from_linux.csv","csv")
    de.supplier_data_loading("/Test_Data/supplier_data.json","json")




