import logging

logger = logging.getLogger("hireflow.notifications")


def send_status_update_email(candidate_email: str, job_title: str, new_status: str) -> None:
    """
    Simulates sending an email notification to a candidate when their
    application status changes. In production this would call an email
    service (SendGrid, SES, etc). Runs as a FastAPI BackgroundTask so it
    never blocks the API response.
    """
    logger.info(
        "Email queued -> to=%s subject='Application Update: %s' body='Your application status is now: %s'",
        candidate_email,
        job_title,
        new_status,
    )


def send_new_application_alert(job_title: str, candidate_name: str) -> None:
    """
    Simulates notifying the hiring team when a new application comes in.
    """
    logger.info(
        "Internal notification queued -> New application from %s for job '%s'",
        candidate_name,
        job_title,
    )