import logging
import pandas as pd
from pandas import read_xml, read_json
from sqlalchemy import create_engine, false
from etlconfig import *


#logger setup
logging.basicConfig(
    filename="application_logs/etljob.log",
    filemode='a',
    format='%(asctime)s-%(levelname)s-%(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

#database connection

def database_connection(dbname):
    if dbname=="mysql":
        connection = create_engine(f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DATABASE}")
    elif dbname=="oracle":
        connection=create_engine(f"oracle+oracledb://{ORACLE_USER}:{ORACLE_PASSWORD}@{ORACLE_HOST}:{ORACLE_PORT}/{ORACLE_SERVICE}")
    else:
        logger.info(f"Provided unsupported database name")
    return connection


def reading_data_loading_to_stage(file_path,file_type):
    if file_type=="csv":
        df=pd.read_csv(file_path)
    elif file_type=="xml":
        df=read_xml(file_path,xpath=".//item")
    elif file_type=="json":
        df=read_json(file_path)
    else:
        raise ValueError(f"Invalid file type has been passed :{file_type}")
    logger.info(f"Data:{df}")

    return df


def data_transfer_layer(query,source_db):
    df=pd.read_sql(query,source_db)
    logger.info(f"Query :\n {query}")
    logger.info(f"Final data :\n {df}")
    return df

def data_loading_layer(query,target_db):
    with target_db.connect() as conn:
        logger.info(query)
        conn.execute(query)
        conn.commit()