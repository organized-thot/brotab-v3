import logging
from logging.handlers import RotatingFileHandler
from traceback import format_stack

from brotab.files import in_temp_dir


LOG_FORMAT = '%(asctime)-15s %(process)-5d %(levelname)-8s %(filename)s:%(lineno)d:%(funcName)s %(message)s'
MAX_LOG_SIZE = 50 * 1024 * 1024
LOG_BACKUP_COUNT = 1


def _init_logger(tag, filename: str):
    log = logging.getLogger('brotab')
    log.setLevel(logging.DEBUG)
    handler = RotatingFileHandler(
        filename=filename,
        maxBytes=MAX_LOG_SIZE,
        backupCount=LOG_BACKUP_COUNT,
    )
    handler.setFormatter(logging.Formatter(LOG_FORMAT))
    log.addHandler(handler)
    log.info('Logger has been created (%s)', tag)
    return log


def init_brotab_logger(tag: str):
    return _init_logger(tag, in_temp_dir('brotab.log'))


def init_mediator_logger(tag: str):
    return _init_logger(tag, in_temp_dir('brotab_mediator.log'))


def configure_logging():
    # Redirect werkzeug (flask) logging to a file instead of disabling it.
    # This allows us to see flask request logs in a separate file.
    log = logging.getLogger('werkzeug')
    log.setLevel(logging.INFO)
    log.disabled = False
    log.propagate = False

    # Remove existing handlers to avoid duplicates and ensure we redirect to file
    for handler in log.handlers[:]:
        log.removeHandler(handler)

    filename = in_temp_dir('brotab_werkzeug.log')
    handler = logging.handlers.RotatingFileHandler(
        filename=filename,
        maxBytes=MAX_LOG_SIZE,
        backupCount=LOG_BACKUP_COUNT,
    )
    handler.setFormatter(logging.Formatter(LOG_FORMAT))
    log.addHandler(handler)
    log.info('Werkzeug logger has been redirected to %s', filename)


def disable_click_echo():
    """Stupid flask started using click which unconditionally prints stupid
    messages"""

    def numb_echo(*args, **kwargs):
        pass

    import click
    click.echo = numb_echo
    click.secho = numb_echo


def stack():
    return '\n'.join(format_stack())


mediator_logger = init_mediator_logger('mediator')
brotab_logger = init_brotab_logger('brotab')
