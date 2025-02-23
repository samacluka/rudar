import logging
logger = logging.getLogger(__name__)

OVERVIEW_QUERY_KEY = "#$&100"

# This is used to tell the frontend to query the database
def trigger_overview_query():
    logger.info(OVERVIEW_QUERY_KEY)