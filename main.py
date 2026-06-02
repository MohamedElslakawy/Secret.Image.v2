# Version 1.0
# This class is responsible for making the connection between all classes
# and managing the flow of the program.

from core.encryption_manager import EncryptionManager
from core.stegoManager import StegoManager
from core.rbac_manager import RBACManager
from core.security_model import SecurityModel
from core.file_manager import FileManager
from ui.interface import Interface

if __name__ == "__main__":
    encryption = EncryptionManager()
    stego = StegoManager()
    rbac = RBACManager()
    security = SecurityModel()
    file_manager = FileManager(rbac, security)

    # Example setup: create admin role and assign to user
    rbac.add_role("admin", ["create", "read", "write", "delete"])
    rbac.add_user("moody", "admin")

    # Launch GUI
    app = Interface(file_manager, encryption, stego)
    app.mainloop()

