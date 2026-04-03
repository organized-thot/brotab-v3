import os
import tempfile


def slurp(filename):
    with open(filename) as file_:
        return file_.read()


def slurp_lines(filename):
    with open(filename) as file_:
        return [line.strip() for line in file_.readlines()]


def spit(filename, contents):
    with open(filename, 'w', encoding='utf-8') as file_:
        file_.write(contents)


def get_secure_dir() -> str:
    """
    Returns a secure, user-specific directory for temporary files.
    Follows XDG standards (using $XDG_CACHE_HOME/brotab or ~/.cache/brotab)
    and ensures the directory is created with 0o700 permissions.
    """
    cache_home = os.environ.get('XDG_CACHE_HOME')
    if cache_home:
        secure_dir = os.path.join(cache_home, 'brotab')
    else:
        secure_dir = os.path.expanduser('~/.cache/brotab')

    if not os.path.exists(secure_dir):
        os.makedirs(secure_dir, mode=0o700, exist_ok=True)
    return secure_dir


def in_temp_dir(filename) -> str:
    temp_dir = get_secure_dir()
    return os.path.join(temp_dir, filename)
