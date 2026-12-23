"""Big uploads (saveBigFilePart) must use the upload connection as well."""
import unittest

from pyeitaa import functions, types
from pyeitaa.client.baseclient import _carries_upload


class BigUploadRoutingTest(unittest.TestCase):
    def test_big_document(self):
        big = types.InputFileBig(id=2, parts=20, name="video.mp4")
        media = types.InputMediaUploadedDocument(file=big, mime_type="video/mp4", attributes=[])
        request = functions.messages.SendMediaRequest(peer=types.InputPeerSelf(), media=media,
                                                      message="", random_id=2)
        self.assertTrue(_carries_upload(request))

    def test_list_of_requests(self):
        small = types.InputFile(id=3, parts=1, name="a.jpg", md5_checksum="x")
        self.assertTrue(_carries_upload([functions.photos.UploadProfilePhotoRequest(file=small)]))


if __name__ == "__main__":
    unittest.main()
