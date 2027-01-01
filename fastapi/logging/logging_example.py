import logging

logging.basicConfig(
    filename= "app.log", 
    level=logging.DEBUG)

logging.debug("This is a debug message")
logging.info("Application started")
logging.warning("something unexpected happend")
logging.error("Failed to retrive records")
logging.critical("application cannot continue")