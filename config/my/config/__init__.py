from my.core import Paths, PathIsh, get_files

import os

class browser:
    class export:
        export_path: Paths = os.environ.get("BROWSER_HISTORY_PATH")
