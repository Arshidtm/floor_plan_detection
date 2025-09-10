import logging
import os

# List of architectural text labels
ARCH_TEXT_LABELS = ["STR", "DOOR", "WINDOW", "ELEVATOR", "ROOM", "EXIT", "LOUNGE", "HALL", "STAIR", "BATHROOM","Dining","Kitchen","Bedroom","Treat","Corridor","Living","Balcony","Garage","Porch"]

def configure_logger():
    """Set up the logger for the application."""
    logger = logging.getLogger('FloorPlanAnalyzer')
    logger.setLevel(logging.DEBUG)
    if not os.path.exists('logs'):
        os.makedirs('logs')
    file_handler = logging.FileHandler('logs/app.log')
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)
    return logger
