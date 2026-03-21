import logging
import logging.handlers
from traceback import format_stack

from brotab.files import in_temp_dir

LOG_FORMAT = '%(asctime)-15s %(process)-5d %(levelname)-8s %(filename)s:%(lineno)d:%(funcName)s %(message)s'
MAX_LOG_SIZE = 50 * 1024 * 1024
LOG_BACKUP_COUNT = 1


def _init_logger(name, tag, filename: str):
    log = logging.getLogger(name)
    log.setLevel(logging.DEBUG)
    handler = logging.handlers.RotatingFileHandler(
        filename=filename,
        maxBytes=MAX_LOG_SIZE,
        backupCount=LOG_BACKUP_COUNT,
    )
    handler.setFormatter(logging.Formatter(LOG_FORMAT))
    log.addHandler(handler)
    log.info('Logger has been created (%s)', tag)
    return log


def init_brotab_logger(tag: str):
    return _init_logger('brotab', tag, in_temp_dir('brotab.log'))


def init_mediator_logger(tag: str):
    return _init_logger('brotab.mediator', tag, in_temp_dir('brotab_mediator.log'))


def configure_logging():
    # redirects flask request logging to a file
    log = logging.getLogger('werkzeug')
    for handler in log.handlers[:]:
        log.removeHandler(handler)
    log.setLevel(logging.INFO)
    log.propagate = False

    handler = logging.handlers.RotatingFileHandler(
        filename=in_temp_dir('brotab_werkzeug.log'),
        maxBytes=MAX_LOG_SIZE,
        backupCount=LOG_BACKUP_COUNT,
    )
    handler.setFormatter(logging.Formatter(LOG_FORMAT))
    log.addHandler(handler)


def disable_logging():
    # Deprecated: use configure_logging instead
    configure_logging()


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
