import logging
import os
from datetime import datetime
LOG_FILENAME = f"{datetime.now().strftime('%m_%d_%Y_%H_%M_%S')}.logs"
#12_02_2026_23_07_15.log - log file
logs_path = os.path.join(os.getcwd(),"log_f")
#ML_Project\logs logs - foldername Current working directory ke andar logs folder ka path banao aur logs_path variable mein store karo
os.makedirs(logs_path,exist_ok=True)
#makedirs()	Folder/folders create karna, logs_path	Jis location par folder banana hai
LOG_FILE_PATH = os.path.join(logs_path,LOG_FILENAME)
#Yahan hum folder path aur file name ko combine kar rahe hain.
#logs_path = "ML_Project/logs"
#LOG_FILE = "12_02_2026.log"
# result - ML_Project/logs/12_02_2026.log
logging.basicConfig(
    filename=LOG_FILE_PATH ,
    format="[%(asctime)s]  %(lineno)d %(name)s - %(levelname)s - %(message)s" ,
    level= logging.INFO,
)

