import os 
import sys
from dataclasses import dataclass
import pandas as pd 
from sklearn .model_selection import train_test_split
from src.logger import logging
from src.exception import CustomException
@dataclass
class DataIngestionConfig:
    train_data_path :str = os.path.join('artifacts','train.csv')
    test_data_path :str = os.path.join('artifacts','test.csv')
    raw_data_path :str=os.path.join('artifacts','data.csv')
class DataIngestion:
    def __init__(self):
        self.ingestion_config = DataIngestionConfig()
    def initiate_dataingestion(self):
        logging.info("Data INGESTION STARTED")
        try:
            df = pd.read_csv('notebook/data/stud.csv')
            logging.info("read dataset from dataframe")
            os.makedirs('artifacts',exist_ok=True)
            df.to_csv(
                self.ingestion_config.raw_data_path,
                index=False
            )
            logging.info('train test split initiated')
            train_set,test_set = train_test_split(
                df,test_size=0.2,
                random_state=42
            )
            test_set.to_csv(
                self.ingestion_config.test_data_path,
                index=False
                
            )
            train_set.to_csv(
                self.ingestion_config.train_data_path,
                index=False
                
            )
            logging.info("Data Ingestion Completed")
            return(
               self.ingestion_config.train_data_path,
               self.ingestion_config.test_data_path
            )
        except Exception as e:
            raise CustomException(e,sys)
if __name__ == "__main__":
    obj = DataIngestion()
    #train_data,test_data = obj.initiate_dataingestion()
    #print(train_data)
    #print(test_data)
    obj.initiate_dataingestion()