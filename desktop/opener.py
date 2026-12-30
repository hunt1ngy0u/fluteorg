"Open folders in the OS file manager."

import os


def open_folder(folder):
    "Show a folder in Windows Explorer."
    os.startfile(str(folder))  # pylint: disable=no-member
