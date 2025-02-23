import logging
logger = logging.getLogger(__name__)

OVERVIEW_QUERY_KEY = "#$&100"

def trigger_overview_query():
    logger.info(OVERVIEW_QUERY_KEY)