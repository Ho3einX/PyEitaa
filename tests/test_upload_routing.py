"""Requests that use an uploaded file must travel over the upload connection."""
import unittest

from pyeitaa import functions, types
from pyeitaa.client.baseclient import _carries_upload


class UploadRoutingTest(unittest.TestCase):
    def setUp(self):
        self.file = types.InputFile(id=1, parts=1, name="a.jpg", md5_checksum="x")

    def test_profile_photo(self):
        self.assertTrue(_carries_upload(functions.photos.UploadProfilePhotoRequest(file=self.file)))

    def test_send_media(self):
        media = types.InputMediaUploadedPhoto(file=self.file)
        request = functions.messages.SendMediaRequest(peer=types.InputPeerSelf(), media=media,
                                                      message="", random_id=1)
        self.assertTrue(_carries_upload(request))

    def test_plain_requests(self):
        self.assertFalse(_carries_upload(functions.account.UpdateProfileRequest(about="x")))
        self.assertFalse(_carries_upload(functions.upload.SaveFilePartRequest(file_id=1, file_part=0, bytes=b"x")))


if __name__ == "__main__":
    unittest.main()
