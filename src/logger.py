import logging #records the msgs
import os #handles files
from datetime import datetime #give date and time

#says where the log file goes
LOG_DIR = os.path.join(os.getcwd(), "logs") #makes log directory
os.makedirs(LOG_DIR, exist_ok=True) #creates log folder if does not exist the makes it
#names the file current time 
LOG_FILE = os.path.join(LOG_DIR, f"{datetime.now():%Y-%m-%d_%H-%M-%S}.log")

#settings
logging.basicConfig(
    #record the informations like error critical warning
    level=logging.INFO,
    
    format="%(asctime)s | %(levelname)s | %(module)s:%(lineno)d | %(message)s",
    #decides where the log msg must be
    handlers=[logging.FileHandler(LOG_FILE),#msg in .log file
     logging.StreamHandler()],#msg in terminal

)

logger = logging.getLogger("world_economy_regression")