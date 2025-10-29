from apscheduler.triggers.cron import CronTrigger
from services.yandex_api import check_yandex_calendar
import logging

def start_scheduler(scheduler, bot):
    logging.info("Scheduler started")
    scheduler.add_job(
        check_yandex_calendar,
        CronTrigger(minute="*/30"),
        args=[bot],
    )
    scheduler.start()
