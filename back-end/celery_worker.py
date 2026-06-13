from celery import Celery, Task
from celery.schedules import crontab
from app import app

celery_app = Celery('tasks',
                    broker="redis://localhost:6379/1", 
                    backend="redis://localhost:6379/2",
                    include=["tasks"])


class FlaskTask(Task):
    def __call__(self, *args, **kwargs):
        with app.app_context():
            return self.run(*args, **kwargs)


celery_app.Task = FlaskTask

celery_app.conf.timezone = "Asia/Kolkata"

celery_app.conf.beat_schedule = {
    "monthly-report-to-admin":{
        "task":"tasks.send_monthly_report",
        "schedule":crontab(hour=13,minute=45,day_of_month=13)
    },
    "daily-remider-to-trekker":{
        "task":"tasks.send_daily_reminder",
        "schedule":crontab(hour=14,minute=8)
    }
}