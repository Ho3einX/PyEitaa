"""Generated from the TL schema (layer 135). Do not edit by hand."""
from ..tlobject import FLAGS_MARK, TLObject, TLRequest, register
from ...helpers import generate_random_long


@register
class EditPeerFoldersRequest(TLRequest):
    """
    TL: folders.editPeerFolders  (0x6847d0ab)
    Returns: Updates

    folder_peers: Vector<InputFolderPeer>
    """
    CONSTRUCTOR_ID = 0x6847d0ab
    QUALNAME = 'folders.editPeerFolders'
    _PARAMS = (
        ('folder_peers', 'folder_peers', 'Vector<InputFolderPeer>'),
    )
    _RESULT = 'Updates'

    def __init__(self, folder_peers: list):
        self.folder_peers = folder_peers


@register
class DeleteFolderRequest(TLRequest):
    """
    TL: folders.deleteFolder  (0x1c295881)
    Returns: Updates

    folder_id: int
    """
    CONSTRUCTOR_ID = 0x1c295881
    QUALNAME = 'folders.deleteFolder'
    _PARAMS = (
        ('folder_id', 'folder_id', 'int'),
    )
    _RESULT = 'Updates'

    def __init__(self, folder_id: int):
        self.folder_id = folder_id
