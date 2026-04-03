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
    log.info('Logger %s has been created (%s)', name, tag)
    return log


def init_brotab_logger(tag: str):
    return _init_logger('brotab', tag, in_temp_dir('brotab.log'))


def init_mediator_logger(tag: str):
    log = _init_logger('brotab.mediator', tag, in_temp_dir('brotab_mediator.log'))
    log.propagate = False
    return log


def configure_logging():
    # disables flask request logging to stdout and redirects it to a file
    log = logging.getLogger('werkzeug')
    log.setLevel(logging.INFO)
    log.propagate = False

    # Remove all existing handlers to avoid duplicate logs if configure_logging is called multiple times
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


def disable_logging():
    # disables flask request logging
    log = logging.getLogger('werkzeug')
    log.setLevel(logging.ERROR)
    log.disabled = True


def disable_click_echo():
    """Stupid flask started using click which unconditionally prints stupid
    messages"""

    def numb_echo(*args, **kwargs):
        pass

    try:
        import click
        click.echo = numb_echo
        click.secho = numb_echo
    except ImportError:
        pass


def stack():
    return '\n'.join(format_stack())


mediator_logger = init_mediator_logger('mediator')
brotab_logger = init_brotab_logger('brotab')
