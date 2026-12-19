Raw API reference
=================

All 443 methods of layer 135. Call any of them with `await client(Request(...))`.
Parameters named `flags` are computed automatically and are not listed.

```python
from pyeitaa import functions, types

result = await client(functions.users.GetFullUserRequest(id=types.InputUserSelf()))
```

Namespaces: `account` (74), `auth` (22), `bots` (13), `channels` (39), `contacts` (20), `core` (21), `folders` (2), `help` (22), `langpack` (5), `messages` (158), `payments` (7), `phone` (28), `photos` (4), `report` (1), `stats` (5), `stickers` (7), `updates` (3), `upload` (9), `users` (3)

Namespace account
-----------------

| Method | Python class | Parameters | Returns |
|---|---|---|---|
| `account.acceptAuthorization` | `functions.account.AcceptAuthorizationRequest` | `bot_id: long`, `scope: string`, `public_key: string`, `value_hashes: Vector<SecureValueHash>`, `credentials: SecureCredentialsEncrypted` | `Bool` |
| `account.cancelPasswordEmail` | `functions.account.CancelPasswordEmailRequest` | none | `Bool` |
| `account.changePhone` | `functions.account.ChangePhoneRequest` | `phone_number: string`, `phone_code_hash: string`, `phone_code: string` | `User` |
| `account.checkUsername` | `functions.account.CheckUsernameRequest` | `username: string` | `Bool` |
| `account.confirmPasswordEmail` | `functions.account.ConfirmPasswordEmailRequest` | `code: string` | `Bool` |
| `account.confirmPhone` | `functions.account.ConfirmPhoneRequest` | `phone_code_hash: string`, `phone_code: string` | `Bool` |
| `account.createTheme` | `functions.account.CreateThemeRequest` | `slug: string`, `title: string`, `document: InputDocument` (optional), `settings: InputThemeSettings` (optional) | `Theme` |
| `account.declinePasswordReset` | `functions.account.DeclinePasswordResetRequest` | none | `Bool` |
| `account.deleteAccount` | `functions.account.DeleteAccountRequest` | `reason: string` | `Bool` |
| `account.deleteSecureValue` | `functions.account.DeleteSecureValueRequest` | `types: Vector<SecureValueType>` | `Bool` |
| `account.finishTakeoutSession` | `functions.account.FinishTakeoutSessionRequest` | `success: bool` (optional) | `Bool` |
| `account.getAccountTTL` | `functions.account.GetAccountTTLRequest` | none | `AccountDaysTTL` |
| `account.getAllSecureValues` | `functions.account.GetAllSecureValuesRequest` | none | `Vector<SecureValue>` |
| `account.getAuthorizationForm` | `functions.account.GetAuthorizationFormRequest` | `bot_id: long`, `scope: string`, `public_key: string` | `account.AuthorizationForm` |
| `account.getAuthorizations` | `functions.account.GetAuthorizationsRequest` | none | `account.Authorizations` |
| `account.getAutoDownloadSettings` | `functions.account.GetAutoDownloadSettingsRequest` | none | `account.AutoDownloadSettings` |
| `account.getChatThemes` | `functions.account.GetChatThemesRequest` | `hash: int` | `account.ChatThemes` |
| `account.getContactSignUpNotification` | `functions.account.GetContactSignUpNotificationRequest` | none | `Bool` |
| `account.getContentSettings` | `functions.account.GetContentSettingsRequest` | none | `account.ContentSettings` |
| `account.getGlobalPrivacySettings` | `functions.account.GetGlobalPrivacySettingsRequest` | none | `GlobalPrivacySettings` |
| `account.getMultiWallPapers` | `functions.account.GetMultiWallPapersRequest` | `wallpapers: Vector<InputWallPaper>` | `Vector<WallPaper>` |
| `account.getNotifyExceptions` | `functions.account.GetNotifyExceptionsRequest` | `compare_sound: bool` (optional), `peer: InputNotifyPeer` (optional) | `Updates` |
| `account.getNotifySettings` | `functions.account.GetNotifySettingsRequest` | `peer: InputNotifyPeer` | `PeerNotifySettings` |
| `account.getPassword` | `functions.account.GetPasswordRequest` | none | `account.Password` |
| `account.getPasswordLayer68` | `functions.account.GetPasswordLayer68Request` | `phone_code: string` (optional), `phone_number: string` (optional) | `account.Password` |
| `account.getPasswordSettings` | `functions.account.GetPasswordSettingsRequest` | `password: InputCheckPasswordSRP` | `account.PasswordSettings` |
| `account.getPasswordSettings68` | `functions.account.GetPasswordSettings68Request` | `password_hash: bytes` | `account.PasswordSettings` |
| `account.getPrivacy` | `functions.account.GetPrivacyRequest` | `key: InputPrivacyKey` | `account.PrivacyRules` |
| `account.getSecureValue` | `functions.account.GetSecureValueRequest` | `types: Vector<SecureValueType>` | `Vector<SecureValue>` |
| `account.getTheme` | `functions.account.GetThemeRequest` | `format: string`, `theme: InputTheme`, `document_id: long` | `Theme` |
| `account.getThemes` | `functions.account.GetThemesRequest` | `format: string`, `hash: long` | `account.Themes` |
| `account.getTmpPassword` | `functions.account.GetTmpPasswordRequest` | `password: InputCheckPasswordSRP`, `period: int` | `account.TmpPassword` |
| `account.getWallPaper` | `functions.account.GetWallPaperRequest` | `wallpaper: InputWallPaper` | `WallPaper` |
| `account.getWallPapers` | `functions.account.GetWallPapersRequest` | `hash: long` | `account.WallPapers` |
| `account.getWebAuthorizations` | `functions.account.GetWebAuthorizationsRequest` | none | `account.WebAuthorizations` |
| `account.initTakeoutSession` | `functions.account.InitTakeoutSessionRequest` | `contacts: bool` (optional), `message_users: bool` (optional), `message_chats: bool` (optional), `message_megagroups: bool` (optional), `message_channels: bool` (optional), `files: bool` (optional), `file_max_size: int` (optional) | `account.Takeout` |
| `account.installTheme` | `functions.account.InstallThemeRequest` | `dark: bool` (optional), `format: string` (optional), `theme: InputTheme` (optional) | `Bool` |
| `account.installWallPaper` | `functions.account.InstallWallPaperRequest` | `wallpaper: InputWallPaper`, `settings: WallPaperSettings` | `Bool` |
| `account.registerDevice` | `functions.account.RegisterDeviceRequest` | `no_muted: bool` (optional), `token_type: int`, `token: string`, `app_sandbox: Bool`, `secret: bytes`, `other_uids: Vector<long>` | `Bool` |
| `account.reportPeer` | `functions.account.ReportPeerRequest` | `peer: InputPeer`, `reason: ReportReason`, `message: string` | `Bool` |
| `account.reportProfilePhoto` | `functions.account.ReportProfilePhotoRequest` | `peer: InputPeer`, `photo_id: InputPhoto`, `reason: ReportReason`, `message: string` | `Bool` |
| `account.resendPasswordEmail` | `functions.account.ResendPasswordEmailRequest` | none | `Bool` |
| `account.resetAuthorization` | `functions.account.ResetAuthorizationRequest` | `hash: long` | `Bool` |
| `account.resetNotifySettings` | `functions.account.ResetNotifySettingsRequest` | none | `Bool` |
| `account.resetPassword` | `functions.account.ResetPasswordRequest` | none | `account.ResetPasswordResult` |
| `account.resetWallPapers` | `functions.account.ResetWallPapersRequest` | none | `Bool` |
| `account.resetWebAuthorization` | `functions.account.ResetWebAuthorizationRequest` | `hash: long` | `Bool` |
| `account.resetWebAuthorizations` | `functions.account.ResetWebAuthorizationsRequest` | none | `Bool` |
| `account.saveAutoDownloadSettings` | `functions.account.SaveAutoDownloadSettingsRequest` | `low: bool` (optional), `high: bool` (optional), `settings: AutoDownloadSettings` | `Bool` |
| `account.saveSecureValue` | `functions.account.SaveSecureValueRequest` | `value: InputSecureValue`, `secure_secret_id: long` | `SecureValue` |
| `account.saveTheme` | `functions.account.SaveThemeRequest` | `theme: InputTheme`, `unsave: Bool` | `Bool` |
| `account.saveWallPaper` | `functions.account.SaveWallPaperRequest` | `wallpaper: InputWallPaper`, `unsave: Bool`, `settings: WallPaperSettings` | `Bool` |
| `account.sendChangePhoneCode` | `functions.account.SendChangePhoneCodeRequest` | `phone_number: string`, `settings: CodeSettings` | `auth.SentCode` |
| `account.sendConfirmPhoneCode` | `functions.account.SendConfirmPhoneCodeRequest` | `hash: string`, `settings: CodeSettings` | `auth.SentCode` |
| `account.sendVerifyEmailCode` | `functions.account.SendVerifyEmailCodeRequest` | `email: string` | `account.SentEmailCode` |
| `account.sendVerifyPhoneCode` | `functions.account.SendVerifyPhoneCodeRequest` | `phone_number: string`, `settings: CodeSettings` | `auth.SentCode` |
| `account.setAccountTTL` | `functions.account.SetAccountTTLRequest` | `ttl: AccountDaysTTL` | `Bool` |
| `account.setContactSignUpNotification` | `functions.account.SetContactSignUpNotificationRequest` | `silent: Bool` | `Bool` |
| `account.setContentSettings` | `functions.account.SetContentSettingsRequest` | `sensitive_enabled: bool` (optional) | `Bool` |
| `account.setGlobalPrivacySettings` | `functions.account.SetGlobalPrivacySettingsRequest` | `settings: GlobalPrivacySettings` | `GlobalPrivacySettings` |
| `account.setPrivacy` | `functions.account.SetPrivacyRequest` | `key: InputPrivacyKey`, `rules: Vector<InputPrivacyRule>` | `account.PrivacyRules` |
| `account.unregisterDevice` | `functions.account.UnregisterDeviceRequest` | `token_type: int`, `token: string`, `other_uids: Vector<long>` | `Bool` |
| `account.updateDeviceLocked` | `functions.account.UpdateDeviceLockedRequest` | `period: int` | `Bool` |
| `account.updateNotifySettings` | `functions.account.UpdateNotifySettingsRequest` | `peer: InputNotifyPeer`, `settings: InputPeerNotifySettings` | `Bool` |
| `account.updatePasswordSettings` | `functions.account.UpdatePasswordSettingsRequest` | `password: InputCheckPasswordSRP`, `new_settings: account.PasswordInputSettings` | `Bool` |
| `account.updatePasswordSettingsLayer68` | `functions.account.UpdatePasswordSettingsLayer68Request` | `current_password_hash: bytes`, `new_settings: account.PasswordInputSettings` | `Bool` |
| `account.updateProfile` | `functions.account.UpdateProfileRequest` | `first_name: string` (optional), `last_name: string` (optional), `about: string` (optional) | `User` |
| `account.updateStatus` | `functions.account.UpdateStatusRequest` | `offline: Bool` | `Bool` |
| `account.updateTheme` | `functions.account.UpdateThemeRequest` | `format: string`, `theme: InputTheme`, `slug: string` (optional), `title: string` (optional), `document: InputDocument` (optional), `settings: InputThemeSettings` (optional) | `Theme` |
| `account.updateUsername` | `functions.account.UpdateUsernameRequest` | `username: string` | `User` |
| `account.uploadTheme` | `functions.account.UploadThemeRequest` | `file: InputFile`, `thumb: InputFile` (optional), `file_name: string`, `mime_type: string` | `Document` |
| `account.uploadWallPaper` | `functions.account.UploadWallPaperRequest` | `file: InputFile`, `mime_type: string`, `settings: WallPaperSettings` | `WallPaper` |
| `account.verifyEmail` | `functions.account.VerifyEmailRequest` | `email: string`, `code: string` | `Bool` |
| `account.verifyPhone` | `functions.account.VerifyPhoneRequest` | `phone_number: string`, `phone_code_hash: string`, `phone_code: string` | `Bool` |

Namespace auth
--------------

| Method | Python class | Parameters | Returns |
|---|---|---|---|
| `auth.acceptLoginToken` | `functions.auth.AcceptLoginTokenRequest` | `token: bytes` | `Authorization` |
| `auth.bindTempAuthKey` | `functions.auth.BindTempAuthKeyRequest` | `perm_auth_key_id: long`, `nonce: long`, `expires_at: int`, `encrypted_message: bytes` | `Bool` |
| `auth.cancelCode` | `functions.auth.CancelCodeRequest` | `phone_number: string`, `phone_code_hash: string` | `Bool` |
| `auth.checkPassword` | `functions.auth.CheckPasswordRequest` | `password: InputCheckPasswordSRP` | `auth.Authorization` |
| `auth.checkPassword2` | `functions.auth.CheckPassword2Request` | `password_hash: bytes`, `phone_code: string` (optional), `phone_number: string` (optional) | `auth.Authorization` |
| `auth.checkRecoveryPassword` | `functions.auth.CheckRecoveryPasswordRequest` | `code: string` | `Bool` |
| `auth.dropTempAuthKeys` | `functions.auth.DropTempAuthKeysRequest` | `except_auth_keys: Vector<long>` | `Bool` |
| `auth.exportAuthorization` | `functions.auth.ExportAuthorizationRequest` | `dc_id: int` | `auth.ExportedAuthorization` |
| `auth.exportLoginToken` | `functions.auth.ExportLoginTokenRequest` | `api_id: int`, `api_hash: string`, `except_ids: Vector<long>` | `auth.LoginToken` |
| `auth.importAuthorization` | `functions.auth.ImportAuthorizationRequest` | `id: long`, `bytes: bytes` | `auth.Authorization` |
| `auth.importBotAuthorization` | `functions.auth.ImportBotAuthorizationRequest` | `flags: int`, `api_id: int`, `api_hash: string`, `bot_auth_token: string` | `auth.Authorization` |
| `auth.importLoginToken` | `functions.auth.ImportLoginTokenRequest` | `token: bytes` | `auth.LoginToken` |
| `auth.logOut` | `functions.auth.LogOutRequest` | none | `Bool` |
| `auth.recoverPassword` | `functions.auth.RecoverPasswordRequest` | `code: string`, `new_settings: account.PasswordInputSettings` (optional) | `auth.Authorization` |
| `auth.recoverPasswordLayer84` | `functions.auth.RecoverPasswordLayer84Request` | `code: string`, `phone_code: string` (optional), `phone_number: string` (optional) | `auth.Authorization` |
| `auth.requestPasswordRecovery` | `functions.auth.RequestPasswordRecoveryRequest` | none | `auth.PasswordRecovery` |
| `auth.requestPasswordRecoveryLayer84` | `functions.auth.RequestPasswordRecoveryLayer84Request` | `phone_code: string` (optional), `phone_number: string` (optional) | `auth.PasswordRecovery` |
| `auth.resendCode` | `functions.auth.ResendCodeRequest` | `phone_number: string`, `phone_code_hash: string` | `auth.SentCode` |
| `auth.resetAuthorizations` | `functions.auth.ResetAuthorizationsRequest` | none | `Bool` |
| `auth.sendCode` | `functions.auth.SendCodeRequest` | `phone_number: string`, `api_id: int`, `api_hash: string`, `settings: CodeSettings` | `auth.SentCode` |
| `auth.signIn` | `functions.auth.SignInRequest` | `phone_number: string`, `phone_code_hash: string`, `phone_code: string` | `auth.Authorization` |
| `auth.signUp` | `functions.auth.SignUpRequest` | `phone_number: string`, `phone_code_hash: string`, `phone_code: string`, `first_name: string`, `last_name: string`, `app_info: EitaaAppInfo` | `auth.Authorization` |

Namespace bots
--------------

| Method | Python class | Parameters | Returns |
|---|---|---|---|
| `bots.allowSendMessage` | `functions.bots.AllowSendMessageRequest` | `bot: InputUser` | `Updates` |
| `bots.answerWebhookJSONQuery` | `functions.bots.AnswerWebhookJSONQueryRequest` | `query_id: long`, `data: DataJSON` | `Bool` |
| `bots.canSendMessage` | `functions.bots.CanSendMessageRequest` | `bot: InputUser` | `Bool` |
| `bots.getBotCommands` | `functions.bots.GetBotCommandsRequest` | `scope: BotCommandScope`, `lang_code: string` | `Vector<BotCommand>` |
| `bots.getBotInfo` | `functions.bots.GetBotInfoRequest` | `bot: InputUser` (optional), `lang_code: string` | `bots.BotInfo` |
| `bots.getBotMenuButton` | `functions.bots.GetBotMenuButtonRequest` | `user_id: InputUser` | `BotMenuButton` |
| `bots.getPopularAppBots` | `functions.bots.GetPopularAppBotsRequest` | `offset: string`, `limit: int` | `bots.PopularAppBots` |
| `bots.invokeWebViewCustomMethod` | `functions.bots.InvokeWebViewCustomMethodRequest` | `bot: InputUser`, `custom_method: string`, `params: DataJSON` | `DataJSON` |
| `bots.resetBotCommands` | `functions.bots.ResetBotCommandsRequest` | `scope: BotCommandScope`, `lang_code: string` | `Bool` |
| `bots.sendCustomRequest` | `functions.bots.SendCustomRequestRequest` | `custom_method: string`, `params: DataJSON` | `DataJSON` |
| `bots.setBotCommands` | `functions.bots.SetBotCommandsRequest` | `scope: BotCommandScope`, `lang_code: string`, `commands: Vector<BotCommand>` | `Bool` |
| `bots.setBotInfo` | `functions.bots.SetBotInfoRequest` | `bot: InputUser` (optional), `lang_code: string`, `name: string` (optional), `about: string` (optional), `description: string` (optional) | `Bool` |
| `bots.setBotMenuButton` | `functions.bots.SetBotMenuButtonRequest` | `user_id: InputUser`, `button: BotMenuButton` | `Bool` |

Namespace channels
------------------

| Method | Python class | Parameters | Returns |
|---|---|---|---|
| `channels.checkUsername` | `functions.channels.CheckUsernameRequest` | `channel: InputChannel`, `username: string` | `Bool` |
| `channels.convertToGigagroup` | `functions.channels.ConvertToGigagroupRequest` | `channel: InputChannel` | `Updates` |
| `channels.createChannel` | `functions.channels.CreateChannelRequest` | `broadcast: bool` (optional), `megagroup: bool` (optional), `for_import: bool` (optional), `title: string`, `about: string`, `geo_point: InputGeoPoint` (optional), `address: string` (optional) | `Updates` |
| `channels.deleteChannel` | `functions.channels.DeleteChannelRequest` | `channel: InputChannel` | `Updates` |
| `channels.deleteHistory` | `functions.channels.DeleteHistoryRequest` | `channel: InputChannel`, `max_id: int` | `Bool` |
| `channels.deleteMessages` | `functions.channels.DeleteMessagesRequest` | `channel: InputChannel`, `id: Vector<int>` | `messages.AffectedMessages` |
| `channels.deleteUserHistory` | `functions.channels.DeleteUserHistoryRequest` | `channel: InputChannel`, `user_id: InputUser` | `messages.AffectedHistory` |
| `channels.editAdmin` | `functions.channels.EditAdminRequest` | `channel: InputChannel`, `user_id: InputUser`, `admin_rights: ChatAdminRights`, `rank: string` | `Updates` |
| `channels.editBanned` | `functions.channels.EditBannedRequest` | `channel: InputChannel`, `participant: InputPeer`, `banned_rights: ChatBannedRights` | `Updates` |
| `channels.editCreator` | `functions.channels.EditCreatorRequest` | `channel: InputChannel`, `user_id: InputUser`, `password: InputCheckPasswordSRP` | `Updates` |
| `channels.editLocation` | `functions.channels.EditLocationRequest` | `channel: InputChannel`, `geo_point: InputGeoPoint`, `address: string` | `Bool` |
| `channels.editPhoto` | `functions.channels.EditPhotoRequest` | `channel: InputChannel`, `photo: InputChatPhoto` | `Updates` |
| `channels.editTitle` | `functions.channels.EditTitleRequest` | `channel: InputChannel`, `title: string` | `Updates` |
| `channels.exportMessageLink` | `functions.channels.ExportMessageLinkRequest` | `grouped: bool` (optional), `thread: bool` (optional), `channel: InputChannel`, `id: int` | `ExportedMessageLink` |
| `channels.getAdminLog` | `functions.channels.GetAdminLogRequest` | `channel: InputChannel`, `q: string`, `events_filter: ChannelAdminLogEventsFilter` (optional), `admins: Vector<InputUser>` (optional), `max_id: long`, `min_id: long`, `limit: int` | `channels.AdminLogResults` |
| `channels.getAdminedPublicChannels` | `functions.channels.GetAdminedPublicChannelsRequest` | `by_location: bool` (optional), `check_limit: bool` (optional) | `messages.Chats` |
| `channels.getChannels` | `functions.channels.GetChannelsRequest` | `id: Vector<InputChannel>` | `messages.Chats` |
| `channels.getFullChannel` | `functions.channels.GetFullChannelRequest` | `channel: InputChannel` | `messages.ChatFull` |
| `channels.getGroupsForDiscussion` | `functions.channels.GetGroupsForDiscussionRequest` | none | `messages.Chats` |
| `channels.getInactiveChannels` | `functions.channels.GetInactiveChannelsRequest` | none | `messages.InactiveChats` |
| `channels.getLeftChannels` | `functions.channels.GetLeftChannelsRequest` | `offset: int` | `messages.Chats` |
| `channels.getMessages` | `functions.channels.GetMessagesRequest` | `channel: InputChannel`, `id: Vector<InputMessage>` | `messages.Messages` |
| `channels.getParticipant` | `functions.channels.GetParticipantRequest` | `channel: InputChannel`, `participant: InputPeer` | `channels.ChannelParticipant` |
| `channels.getParticipants` | `functions.channels.GetParticipantsRequest` | `channel: InputChannel`, `filter: ChannelParticipantsFilter`, `offset: int`, `limit: int`, `hash: long` | `channels.ChannelParticipants` |
| `channels.getSponsoredMessages` | `functions.channels.GetSponsoredMessagesRequest` | `channel: InputChannel` | `messages.SponsoredMessages` |
| `channels.inviteToChannel` | `functions.channels.InviteToChannelRequest` | `channel: InputChannel`, `users: Vector<InputUser>` | `Updates` |
| `channels.inviteToChannelLayer84` | `functions.channels.InviteToChannelLayer84Request` | `channel: InputChannel` | `Updates` |
| `channels.joinChannel` | `functions.channels.JoinChannelRequest` | `channel: InputChannel` | `Updates` |
| `channels.leaveChannel` | `functions.channels.LeaveChannelRequest` | `channel: InputChannel` | `Updates` |
| `channels.readHistory` | `functions.channels.ReadHistoryRequest` | `channel: InputChannel`, `max_id: int` | `Bool` |
| `channels.readMessageContents` | `functions.channels.ReadMessageContentsRequest` | `channel: InputChannel`, `id: Vector<int>` | `Bool` |
| `channels.reportSpam` | `functions.channels.ReportSpamRequest` | `channel: InputChannel`, `user_id: InputUser`, `id: Vector<int>` | `Bool` |
| `channels.setDiscussionGroup` | `functions.channels.SetDiscussionGroupRequest` | `broadcast: InputChannel`, `group: InputChannel` | `Bool` |
| `channels.setStickers` | `functions.channels.SetStickersRequest` | `channel: InputChannel`, `stickerset: InputStickerSet` | `Bool` |
| `channels.togglePreHistoryHidden` | `functions.channels.TogglePreHistoryHiddenRequest` | `channel: InputChannel`, `enabled: Bool` | `Updates` |
| `channels.toggleSignatures` | `functions.channels.ToggleSignaturesRequest` | `channel: InputChannel`, `enabled: Bool` | `Updates` |
| `channels.toggleSlowMode` | `functions.channels.ToggleSlowModeRequest` | `channel: InputChannel`, `seconds: int` | `Updates` |
| `channels.updateUsername` | `functions.channels.UpdateUsernameRequest` | `channel: InputChannel`, `username: string` | `Bool` |
| `channels.viewSponsoredMessage` | `functions.channels.ViewSponsoredMessageRequest` | `channel: InputChannel`, `random_id: bytes` | `Bool` |

Namespace contacts
------------------

| Method | Python class | Parameters | Returns |
|---|---|---|---|
| `contacts.acceptContact` | `functions.contacts.AcceptContactRequest` | `id: InputUser` | `Updates` |
| `contacts.addContact` | `functions.contacts.AddContactRequest` | `add_phone_privacy_exception: bool` (optional), `id: InputUser`, `first_name: string`, `last_name: string`, `phone: string` | `Updates` |
| `contacts.block` | `functions.contacts.BlockRequest` | `id: InputPeer` | `Bool` |
| `contacts.blockFromReplies` | `functions.contacts.BlockFromRepliesRequest` | `delete_message: bool` (optional), `delete_history: bool` (optional), `report_spam: bool` (optional), `msg_id: int` | `Updates` |
| `contacts.deleteByPhones` | `functions.contacts.DeleteByPhonesRequest` | `phones: Vector<string>` | `Bool` |
| `contacts.deleteContacts` | `functions.contacts.DeleteContactsRequest` | `id: Vector<InputUser>` | `Updates` |
| `contacts.getBlocked` | `functions.contacts.GetBlockedRequest` | `offset: int`, `limit: int` | `contacts.Blocked` |
| `contacts.getContactIDs` | `functions.contacts.GetContactIDsRequest` | `hash: long` | `Vector<int>` |
| `contacts.getContacts` | `functions.contacts.GetContactsRequest` | `hash: long` | `contacts.Contacts` |
| `contacts.getLocated` | `functions.contacts.GetLocatedRequest` | `background: bool` (optional), `geo_point: InputGeoPoint`, `self_expires: int` (optional) | `Updates` |
| `contacts.getSaved` | `functions.contacts.GetSavedRequest` | none | `Vector<SavedContact>` |
| `contacts.getStatuses` | `functions.contacts.GetStatusesRequest` | none | `Vector<ContactStatus>` |
| `contacts.getTopPeers` | `functions.contacts.GetTopPeersRequest` | `correspondents: bool` (optional), `bots_pm: bool` (optional), `bots_inline: bool` (optional), `phone_calls: bool` (optional), `forward_users: bool` (optional), `forward_chats: bool` (optional), `groups: bool` (optional), `channels: bool` (optional), `offset: int`, `limit: int`, `hash: long` | `contacts.TopPeers` |
| `contacts.importContacts` | `functions.contacts.ImportContactsRequest` | `contacts: Vector<InputContact>`, `replace: Bool` | `contacts.ImportedContacts` |
| `contacts.resetSaved` | `functions.contacts.ResetSavedRequest` | none | `Bool` |
| `contacts.resetTopPeerRating` | `functions.contacts.ResetTopPeerRatingRequest` | `category: TopPeerCategory`, `peer: InputPeer` | `Bool` |
| `contacts.resolveUsername` | `functions.contacts.ResolveUsernameRequest` | `username: string` | `contacts.ResolvedPeer` |
| `contacts.search` | `functions.contacts.SearchRequest` | `q: string`, `limit: int` | `contacts.Found` |
| `contacts.toggleTopPeers` | `functions.contacts.ToggleTopPeersRequest` | `enabled: Bool` | `Bool` |
| `contacts.unblock` | `functions.contacts.UnblockRequest` | `id: InputPeer` | `Bool` |

Namespace core
--------------

| Method | Python class | Parameters | Returns |
|---|---|---|---|
| `adsGetAdsPack` | `functions.AdsGetAdsPackRequest` | `flags: int`, `location: AdsLocation` | `AdsAdPack` |
| `adsGetAdsPack` | `functions.AdsGetAdsPackRequest` | `flags: int`, `location: AdsLocation` | `AdsAdPack` |
| `crashReport` | `functions.CrashReportRequest` | `flags: int`, `body: bytes`, `uri: string`, `queryParams: string` | `Bool` |
| `eitaaIosObject` | `functions.EitaaIosObjectRequest` | `token: string`, `imei: string`, `packed_data: bytes`, `layer: int`, `build_version: int` | `EitaaIosObject` |
| `eitaaObject` | `functions.EitaaObjectRequest` | `token: string`, `imei: string`, `packed_data: bytes`, `layer: int`, `flags: int` | `EitaaObject` |
| `eitaaRefreshToken` | `functions.EitaaRefreshTokenRequest` | `app_info: EitaaAppInfo` | `EitaaRefreshToken` |
| `getAuthHash` | `functions.GetAuthHashRequest` | `location: InputAuthHash`, `app_info: EitaaAppInfo` (optional) | `UserPayHash` |
| `getLatestBuildVersion` | `functions.GetLatestBuildVersionRequest` | `flags: int` | `LatestBuildVersion` |
| `getPayHash` | `functions.GetPayHashRequest` | `flag: int`, `msg_id: int`, `peer: Peer` | `UserPayHash` |
| `initConnection` | `functions.InitConnectionRequest` | `api_id: int`, `device_model: string`, `system_version: string`, `app_version: string`, `system_lang_code: string`, `lang_pack: string`, `lang_code: string`, `proxy: InputClientProxy` (optional), `params: JSONValue` (optional), `query: !X` | `X` |
| `invokeAfterMsg` | `functions.InvokeAfterMsgRequest` | `msg_id: long`, `query: !X` | `X` |
| `invokeAfterMsgs` | `functions.InvokeAfterMsgsRequest` | `msg_ids: Vector<long>`, `query: !X` | `X` |
| `invokeWithLayer` | `functions.InvokeWithLayerRequest` | `layer: int`, `query: !X` | `X` |
| `invokeWithMessagesRange` | `functions.InvokeWithMessagesRangeRequest` | `range: MessageRange`, `query: !X` | `X` |
| `invokeWithTakeout` | `functions.InvokeWithTakeoutRequest` | `takeout_id: long`, `query: !X` | `X` |
| `invokeWithoutUpdates` | `functions.InvokeWithoutUpdatesRequest` | `query: !X` | `X` |
| `liveGetMedia` | `functions.LiveGetMediaRequest` | `id: long`, `access_hash: long` | `LiveGetMedia` |
| `sendTwoStepVerificationCode` | `functions.SendTwoStepVerificationCodeRequest` | none | `auth.SentCode` |
| `statAd` | `functions.StatAdRequest` | `id: int`, `adsLocation: AdsLocation` | `StatAd` |
| `statReportAdActionPerformed` | `functions.StatReportAdActionPerformedRequest` | `statAd: StatAd` | `StatReportAdActionPerformed` |
| `verifyTwoStepVerificationCode` | `functions.VerifyTwoStepVerificationCodeRequest` | `phone_code_hash: string`, `phone_code: string` | `Bool` |

Namespace folders
-----------------

| Method | Python class | Parameters | Returns |
|---|---|---|---|
| `folders.deleteFolder` | `functions.folders.DeleteFolderRequest` | `folder_id: int` | `Updates` |
| `folders.editPeerFolders` | `functions.folders.EditPeerFoldersRequest` | `folder_peers: Vector<InputFolderPeer>` | `Updates` |

Namespace help
--------------

| Method | Python class | Parameters | Returns |
|---|---|---|---|
| `help.acceptTermsOfService` | `functions.help.AcceptTermsOfServiceRequest` | `id: DataJSON` | `Bool` |
| `help.dismissSuggestion` | `functions.help.DismissSuggestionRequest` | `peer: InputPeer`, `suggestion: string` | `Bool` |
| `help.editUserInfo` | `functions.help.EditUserInfoRequest` | `user_id: InputUser`, `message: string`, `entities: Vector<MessageEntity>` | `help.UserInfo` |
| `help.getAppChangelog` | `functions.help.GetAppChangelogRequest` | `prev_app_version: string` | `Updates` |
| `help.getAppConfig` | `functions.help.GetAppConfigRequest` | none | `JSONValue` |
| `help.getAppUpdate` | `functions.help.GetAppUpdateRequest` | `source: string` | `help.AppUpdate` |
| `help.getCdnConfig` | `functions.help.GetCdnConfigRequest` | none | `CdnConfig` |
| `help.getConfig` | `functions.help.GetConfigRequest` | none | `Config` |
| `help.getCountriesList` | `functions.help.GetCountriesListRequest` | `lang_code: string`, `hash: int` | `help.CountriesList` |
| `help.getDeepLinkInfo` | `functions.help.GetDeepLinkInfoRequest` | `path: string` | `help.DeepLinkInfo` |
| `help.getInviteText` | `functions.help.GetInviteTextRequest` | none | `help.InviteText` |
| `help.getNearestDc` | `functions.help.GetNearestDcRequest` | none | `NearestDc` |
| `help.getPassportConfig` | `functions.help.GetPassportConfigRequest` | `hash: int` | `help.PassportConfig` |
| `help.getPromoData` | `functions.help.GetPromoDataRequest` | none | `help.PromoData` |
| `help.getRecentMeUrls` | `functions.help.GetRecentMeUrlsRequest` | `referer: string` | `help.RecentMeUrls` |
| `help.getSupport` | `functions.help.GetSupportRequest` | none | `help.Support` |
| `help.getSupportName` | `functions.help.GetSupportNameRequest` | none | `help.SupportName` |
| `help.getTermsOfServiceUpdate` | `functions.help.GetTermsOfServiceUpdateRequest` | none | `help.TermsOfServiceUpdate` |
| `help.getUserInfo` | `functions.help.GetUserInfoRequest` | `user_id: InputUser` | `help.UserInfo` |
| `help.hidePromoData` | `functions.help.HidePromoDataRequest` | `peer: InputPeer` | `Bool` |
| `help.saveAppLog` | `functions.help.SaveAppLogRequest` | `events: Vector<InputAppEvent>` | `Bool` |
| `help.setBotUpdatesStatus` | `functions.help.SetBotUpdatesStatusRequest` | `pending_updates_count: int`, `message: string` | `Bool` |

Namespace langpack
------------------

| Method | Python class | Parameters | Returns |
|---|---|---|---|
| `langpack.getDifference` | `functions.langpack.GetDifferenceRequest` | `lang_pack: string`, `lang_code: string`, `from_version: int` | `LangPackDifference` |
| `langpack.getLangPack` | `functions.langpack.GetLangPackRequest` | `lang_pack: string`, `lang_code: string` | `LangPackDifference` |
| `langpack.getLanguage` | `functions.langpack.GetLanguageRequest` | `lang_pack: string`, `lang_code: string` | `LangPackLanguage` |
| `langpack.getLanguages` | `functions.langpack.GetLanguagesRequest` | `lang_pack: string` | `Vector<LangPackLanguage>` |
| `langpack.getStrings` | `functions.langpack.GetStringsRequest` | `lang_pack: string`, `lang_code: string`, `keys: Vector<string>` | `Vector<LangPackString>` |

Namespace messages
------------------

| Method | Python class | Parameters | Returns |
|---|---|---|---|
| `messages.acceptEncryption` | `functions.messages.AcceptEncryptionRequest` | `peer: InputEncryptedChat`, `g_b: bytes`, `key_fingerprint: long` | `EncryptedChat` |
| `messages.acceptUrlAuth` | `functions.messages.AcceptUrlAuthRequest` | `write_allowed: bool` (optional), `peer: InputPeer` (optional), `msg_id: int` (optional), `button_id: int` (optional), `url: string` (optional) | `UrlAuthResult` |
| `messages.addChatUser` | `functions.messages.AddChatUserRequest` | `chat_id: long`, `user_id: InputUser`, `fwd_limit: int` | `Updates` |
| `messages.checkChatInvite` | `functions.messages.CheckChatInviteRequest` | `hash: string` | `ChatInvite` |
| `messages.checkHistoryImport` | `functions.messages.CheckHistoryImportRequest` | `import_head: string` | `messages.HistoryImportParsed` |
| `messages.checkHistoryImportPeer` | `functions.messages.CheckHistoryImportPeerRequest` | `peer: InputPeer` | `messages.CheckedHistoryImportPeer` |
| `messages.clearAllDrafts` | `functions.messages.ClearAllDraftsRequest` | none | `Bool` |
| `messages.clearRecentStickers` | `functions.messages.ClearRecentStickersRequest` | `attached: bool` (optional) | `Bool` |
| `messages.createChat` | `functions.messages.CreateChatRequest` | `users: Vector<InputUser>`, `title: string` | `Updates` |
| `messages.deleteChat` | `functions.messages.DeleteChatRequest` | `chat_id: long` | `Bool` |
| `messages.deleteChatUser` | `functions.messages.DeleteChatUserRequest` | `revoke_history: bool` (optional), `chat_id: long`, `user_id: InputUser` | `Updates` |
| `messages.deleteExportedChatInvite` | `functions.messages.DeleteExportedChatInviteRequest` | `peer: InputPeer`, `link: string` | `Bool` |
| `messages.deleteHistory` | `functions.messages.DeleteHistoryRequest` | `just_clear: bool` (optional), `revoke: bool` (optional), `peer: InputPeer`, `max_id: int` | `messages.AffectedHistory` |
| `messages.deleteMessages` | `functions.messages.DeleteMessagesRequest` | `revoke: bool` (optional), `id: Vector<int>` | `messages.AffectedMessages` |
| `messages.deletePhoneCallHistory` | `functions.messages.DeletePhoneCallHistoryRequest` | `revoke: bool` (optional) | `messages.AffectedFoundMessages` |
| `messages.deleteRevokedExportedChatInvites` | `functions.messages.DeleteRevokedExportedChatInvitesRequest` | `peer: InputPeer`, `admin_id: InputUser` | `Bool` |
| `messages.deleteScheduledMessages` | `functions.messages.DeleteScheduledMessagesRequest` | `peer: InputPeer`, `id: Vector<int>` | `Updates` |
| `messages.discardEncryption` | `functions.messages.DiscardEncryptionRequest` | `delete_history: bool` (optional), `chat_id: int` | `Bool` |
| `messages.editChatAbout` | `functions.messages.EditChatAboutRequest` | `peer: InputPeer`, `about: string` | `Bool` |
| `messages.editChatAdmin` | `functions.messages.EditChatAdminRequest` | `chat_id: long`, `user_id: InputUser`, `is_admin: Bool` | `Bool` |
| `messages.editChatDefaultBannedRights` | `functions.messages.EditChatDefaultBannedRightsRequest` | `peer: InputPeer`, `banned_rights: ChatBannedRights` | `Updates` |
| `messages.editChatPhoto` | `functions.messages.EditChatPhotoRequest` | `chat_id: long`, `photo: InputChatPhoto` | `Updates` |
| `messages.editChatTitle` | `functions.messages.EditChatTitleRequest` | `chat_id: long`, `title: string` | `Updates` |
| `messages.editExportedChatInvite` | `functions.messages.EditExportedChatInviteRequest` | `revoked: bool` (optional), `peer: InputPeer`, `link: string`, `expire_date: int` (optional), `usage_limit: int` (optional) | `messages.ExportedChatInvite` |
| `messages.editInlineBotMessage` | `functions.messages.EditInlineBotMessageRequest` | `no_webpage: bool` (optional), `id: InputBotInlineMessageID`, `message: string` (optional), `media: InputMedia` (optional), `reply_markup: ReplyMarkup` (optional), `entities: Vector<MessageEntity>` (optional) | `Bool` |
| `messages.editMessage` | `functions.messages.EditMessageRequest` | `no_webpage: bool` (optional), `peer: InputPeer`, `id: int`, `message: string` (optional), `media: InputMedia` (optional), `reply_markup: ReplyMarkup` (optional), `entities: Vector<MessageEntity>` (optional), `schedule_date: int` (optional) | `Updates` |
| `messages.exportChatInvite` | `functions.messages.ExportChatInviteRequest` | `legacy_revoke_permanent: bool` (optional), `peer: InputPeer`, `expire_date: int` (optional), `usage_limit: int` (optional) | `ExportedChatInvite` |
| `messages.exportChatInviteLayer84` | `functions.messages.ExportChatInviteLayer84Request` | `chat_id: int` | `ExportedChatInvite` |
| `messages.faveSticker` | `functions.messages.FaveStickerRequest` | `id: InputDocument`, `unfave: Bool` | `Bool` |
| `messages.forwardMessages` | `functions.messages.ForwardMessagesRequest` | `silent: bool` (optional), `background: bool` (optional), `with_my_score: bool` (optional), `drop_author: bool` (optional), `drop_media_captions: bool` (optional), `from_peer: InputPeer`, `id: Vector<int>`, `random_id: Vector<long>`, `to_peer: InputPeer`, `schedule_date: int` (optional), `noforwards: bool` (optional) | `Updates` |
| `messages.getAdminsWithInvites` | `functions.messages.GetAdminsWithInvitesRequest` | `peer: InputPeer` | `messages.ChatAdminsWithInvites` |
| `messages.getAllChats` | `functions.messages.GetAllChatsRequest` | `except_ids: Vector<long>` | `messages.Chats` |
| `messages.getAllDrafts` | `functions.messages.GetAllDraftsRequest` | none | `Updates` |
| `messages.getAllStickers` | `functions.messages.GetAllStickersRequest` | `hash: long` | `messages.AllStickers` |
| `messages.getArchivedStickers` | `functions.messages.GetArchivedStickersRequest` | `masks: bool` (optional), `offset_id: long`, `limit: int` | `messages.ArchivedStickers` |
| `messages.getAttachedStickers` | `functions.messages.GetAttachedStickersRequest` | `media: InputStickeredMedia` | `Vector<StickerSetCovered>` |
| `messages.getBotApp` | `functions.messages.GetBotAppRequest` | `app: InputBotApp`, `hash: long` | `messages.BotApp` |
| `messages.getBotCallbackAnswer` | `functions.messages.GetBotCallbackAnswerRequest` | `game: bool` (optional), `peer: InputPeer`, `msg_id: int`, `data: bytes` (optional), `password: InputCheckPasswordSRP` (optional) | `messages.BotCallbackAnswer` |
| `messages.getChatInviteImporters` | `functions.messages.GetChatInviteImportersRequest` | `peer: InputPeer`, `link: string`, `offset_date: int`, `offset_user: InputUser`, `limit: int` | `messages.ChatInviteImporters` |
| `messages.getChats` | `functions.messages.GetChatsRequest` | `id: Vector<long>` | `messages.Chats` |
| `messages.getCommonChats` | `functions.messages.GetCommonChatsRequest` | `user_id: InputUser`, `max_id: long`, `limit: int` | `messages.Chats` |
| `messages.getDefaultTagReactions` | `functions.messages.GetDefaultTagReactionsRequest` | `hash: long` | `messages.Reactions` |
| `messages.getDhConfig` | `functions.messages.GetDhConfigRequest` | `version: int`, `random_length: int` | `messages.DhConfig` |
| `messages.getDialogFilters` | `functions.messages.GetDialogFiltersRequest` | none | `Vector<DialogFilter>` |
| `messages.getDialogUnreadMarks` | `functions.messages.GetDialogUnreadMarksRequest` | none | `Vector<DialogPeer>` |
| `messages.getDialogs` | `functions.messages.GetDialogsRequest` | `exclude_pinned: bool` (optional), `folder_id: int` (optional), `offset_date: int`, `offset_id: int`, `offset_peer: InputPeer`, `limit: int`, `hash: long` | `messages.Dialogs` |
| `messages.getDiscussionMessage` | `functions.messages.GetDiscussionMessageRequest` | `peer: InputPeer`, `msg_id: int` | `messages.DiscussionMessage` |
| `messages.getDocumentByHash` | `functions.messages.GetDocumentByHashRequest` | `sha256: bytes`, `size: int`, `mime_type: string` | `Document` |
| `messages.getEmojiKeywords` | `functions.messages.GetEmojiKeywordsRequest` | `lang_code: string` | `EmojiKeywordsDifference` |
| `messages.getEmojiKeywordsDifference` | `functions.messages.GetEmojiKeywordsDifferenceRequest` | `lang_code: string`, `from_version: int` | `EmojiKeywordsDifference` |
| `messages.getEmojiKeywordsLanguages` | `functions.messages.GetEmojiKeywordsLanguagesRequest` | `lang_codes: Vector<string>` | `Vector<EmojiLanguage>` |
| `messages.getEmojiURL` | `functions.messages.GetEmojiURLRequest` | `lang_code: string` | `EmojiURL` |
| `messages.getExportedChatInvite` | `functions.messages.GetExportedChatInviteRequest` | `peer: InputPeer`, `link: string` | `messages.ExportedChatInvite` |
| `messages.getExportedChatInvites` | `functions.messages.GetExportedChatInvitesRequest` | `revoked: bool` (optional), `peer: InputPeer`, `admin_id: InputUser`, `offset_date: int` (optional), `offset_link: string` (optional), `limit: int` | `messages.ExportedChatInvites` |
| `messages.getFavedStickers` | `functions.messages.GetFavedStickersRequest` | `hash: long` | `messages.FavedStickers` |
| `messages.getFeaturedStickers` | `functions.messages.GetFeaturedStickersRequest` | `hash: long` | `messages.FeaturedStickers` |
| `messages.getFullChat` | `functions.messages.GetFullChatRequest` | `chat_id: long` | `messages.ChatFull` |
| `messages.getGameHighScores` | `functions.messages.GetGameHighScoresRequest` | `peer: InputPeer`, `id: int`, `user_id: InputUser` | `messages.HighScores` |
| `messages.getHistory` | `functions.messages.GetHistoryRequest` | `peer: InputPeer`, `offset_id: int`, `offset_date: int`, `add_offset: int`, `limit: int`, `max_id: int`, `min_id: int`, `hash: long` | `messages.Messages` |
| `messages.getInlineBotResults` | `functions.messages.GetInlineBotResultsRequest` | `bot: InputUser`, `peer: InputPeer`, `geo_point: InputGeoPoint` (optional), `query: string`, `offset: string` | `messages.BotResults` |
| `messages.getInlineGameHighScores` | `functions.messages.GetInlineGameHighScoresRequest` | `id: InputBotInlineMessageID`, `user_id: InputUser` | `messages.HighScores` |
| `messages.getMaskStickers` | `functions.messages.GetMaskStickersRequest` | `hash: long` | `messages.AllStickers` |
| `messages.getMessageEditData` | `functions.messages.GetMessageEditDataRequest` | `peer: InputPeer`, `id: int` | `messages.MessageEditData` |
| `messages.getMessageReadParticipants` | `functions.messages.GetMessageReadParticipantsRequest` | `peer: InputPeer`, `msg_id: int` | `Vector<long>` |
| `messages.getMessages` | `functions.messages.GetMessagesRequest` | `id: Vector<InputMessage>` | `messages.Messages` |
| `messages.getMessagesViews` | `functions.messages.GetMessagesViewsRequest` | `peer: InputPeer`, `id: Vector<int>`, `increment: Bool` | `messages.MessageViews` |
| `messages.getOldFeaturedStickers` | `functions.messages.GetOldFeaturedStickersRequest` | `offset: int`, `limit: int`, `hash: long` | `messages.FeaturedStickers` |
| `messages.getOnlines` | `functions.messages.GetOnlinesRequest` | `peer: InputPeer` | `ChatOnlines` |
| `messages.getPeerDialogs` | `functions.messages.GetPeerDialogsRequest` | `peers: Vector<InputPeer>` | `messages.PeerDialogs` |
| `messages.getPeerSettings` | `functions.messages.GetPeerSettingsRequest` | `peer: InputPeer` | `PeerSettings` |
| `messages.getPinnedDialogs` | `functions.messages.GetPinnedDialogsRequest` | `folder_id: int` | `messages.PeerDialogs` |
| `messages.getPollResults` | `functions.messages.GetPollResultsRequest` | `peer: InputPeer`, `msg_id: int` | `Updates` |
| `messages.getPollVotes` | `functions.messages.GetPollVotesRequest` | `peer: InputPeer`, `id: int`, `option: bytes` (optional), `offset: string` (optional), `limit: int` | `messages.VotesList` |
| `messages.getRecentLocations` | `functions.messages.GetRecentLocationsRequest` | `peer: InputPeer`, `limit: int`, `hash: long` | `messages.Messages` |
| `messages.getRecentReactions` | `functions.messages.GetRecentReactionsRequest` | `limit: int`, `hash: long` | `messages.Reactions` |
| `messages.getRecentStickers` | `functions.messages.GetRecentStickersRequest` | `attached: bool` (optional), `hash: long` | `messages.RecentStickers` |
| `messages.getReplies` | `functions.messages.GetRepliesRequest` | `peer: InputPeer`, `msg_id: int`, `offset_id: int`, `offset_date: int`, `add_offset: int`, `limit: int`, `max_id: int`, `min_id: int`, `hash: long` | `messages.Messages` |
| `messages.getSavedGifs` | `functions.messages.GetSavedGifsRequest` | `hash: long` | `messages.SavedGifs` |
| `messages.getScheduledHistory` | `functions.messages.GetScheduledHistoryRequest` | `peer: InputPeer`, `hash: long` | `messages.Messages` |
| `messages.getScheduledMessages` | `functions.messages.GetScheduledMessagesRequest` | `peer: InputPeer`, `id: Vector<int>` | `messages.Messages` |
| `messages.getSearchCounters` | `functions.messages.GetSearchCountersRequest` | `peer: InputPeer`, `filters: Vector<MessagesFilter>` | `Vector<messages.SearchCounter>` |
| `messages.getSplitRanges` | `functions.messages.GetSplitRangesRequest` | none | `Vector<MessageRange>` |
| `messages.getStatsURL` | `functions.messages.GetStatsURLRequest` | `dark: bool` (optional), `peer: InputPeer`, `params: string` | `StatsURL` |
| `messages.getStickerSet` | `functions.messages.GetStickerSetRequest` | `stickerset: InputStickerSet`, `hash: int` | `messages.StickerSet` |
| `messages.getStickers` | `functions.messages.GetStickersRequest` | `emoticon: string`, `hash: long` | `messages.Stickers` |
| `messages.getSuggestedDialogFilters` | `functions.messages.GetSuggestedDialogFiltersRequest` | none | `Vector<DialogFilterSuggested>` |
| `messages.getTopReactions` | `functions.messages.GetTopReactionsRequest` | `limit: int`, `hash: long` | `messages.Reactions` |
| `messages.getUnreadMentions` | `functions.messages.GetUnreadMentionsRequest` | `peer: InputPeer`, `offset_id: int`, `add_offset: int`, `limit: int`, `max_id: int`, `min_id: int` | `messages.Messages` |
| `messages.getWebPage` | `functions.messages.GetWebPageRequest` | `url: string`, `hash: int` | `WebPage` |
| `messages.getWebPagePreview` | `functions.messages.GetWebPagePreviewRequest` | `message: string`, `entities: Vector<MessageEntity>` (optional) | `MessageMedia` |
| `messages.hidePeerSettingsBar` | `functions.messages.HidePeerSettingsBarRequest` | `peer: InputPeer` | `Bool` |
| `messages.importChatInvite` | `functions.messages.ImportChatInviteRequest` | `hash: string` | `Updates` |
| `messages.initHistoryImport` | `functions.messages.InitHistoryImportRequest` | `peer: InputPeer`, `file: InputFile`, `media_count: int` | `messages.HistoryImport` |
| `messages.installStickerSet` | `functions.messages.InstallStickerSetRequest` | `stickerset: InputStickerSet`, `archived: Bool` | `messages.StickerSetInstallResult` |
| `messages.markDialogUnread` | `functions.messages.MarkDialogUnreadRequest` | `unread: bool` (optional), `peer: InputDialogPeer` | `Bool` |
| `messages.migrateChat` | `functions.messages.MigrateChatRequest` | `chat_id: long` | `Updates` |
| `messages.prolongWebView` | `functions.messages.ProlongWebViewRequest` | `silent: bool` (optional), `peer: InputPeer`, `bot: InputUser`, `query_id: long`, `reply_to: InputReplyTo` (optional), `send_as: InputPeer` (optional) | `Bool` |
| `messages.readDiscussion` | `functions.messages.ReadDiscussionRequest` | `peer: InputPeer`, `msg_id: int`, `read_max_id: int` | `Bool` |
| `messages.readEncryptedHistory` | `functions.messages.ReadEncryptedHistoryRequest` | `peer: InputEncryptedChat`, `max_date: int` | `Bool` |
| `messages.readFeaturedStickers` | `functions.messages.ReadFeaturedStickersRequest` | `id: Vector<long>` | `Bool` |
| `messages.readHistory` | `functions.messages.ReadHistoryRequest` | `peer: InputPeer`, `max_id: int` | `messages.AffectedMessages` |
| `messages.readMentions` | `functions.messages.ReadMentionsRequest` | `peer: InputPeer` | `messages.AffectedHistory` |
| `messages.readMessageContents` | `functions.messages.ReadMessageContentsRequest` | `id: Vector<int>` | `messages.AffectedMessages` |
| `messages.receivedMessages` | `functions.messages.ReceivedMessagesRequest` | `max_id: int` | `Vector<ReceivedNotifyMessage>` |
| `messages.receivedQueue` | `functions.messages.ReceivedQueueRequest` | `max_qts: int` | `Vector<long>` |
| `messages.reorderPinnedDialogs` | `functions.messages.ReorderPinnedDialogsRequest` | `force: bool` (optional), `folder_id: int`, `order: Vector<InputDialogPeer>` | `Bool` |
| `messages.reorderStickerSets` | `functions.messages.ReorderStickerSetsRequest` | `masks: bool` (optional), `order: Vector<long>` | `Bool` |
| `messages.report` | `functions.messages.ReportRequest` | `peer: InputPeer`, `id: Vector<int>`, `reason: ReportReason`, `message: string` | `Bool` |
| `messages.reportEncryptedSpam` | `functions.messages.ReportEncryptedSpamRequest` | `peer: InputEncryptedChat` | `Bool` |
| `messages.reportSpam` | `functions.messages.ReportSpamRequest` | `peer: InputPeer` | `Bool` |
| `messages.requestAppWebView` | `functions.messages.RequestAppWebViewRequest` | `write_allowed: bool` (optional), `peer: InputPeer`, `app: InputBotApp`, `start_param: string` (optional), `theme_params: DataJSON` (optional), `platform: string` | `AppWebViewResult` |
| `messages.requestEncryption` | `functions.messages.RequestEncryptionRequest` | `user_id: InputUser`, `random_id: int`, `g_a: bytes` | `EncryptedChat` |
| `messages.requestMainWebView` | `functions.messages.RequestMainWebViewRequest` | `compact: bool` (optional), `fullscreen: bool` (optional), `peer: InputPeer`, `bot: InputUser`, `start_param: string` (optional), `theme_params: DataJSON` (optional), `platform: string` | `WebViewResult` |
| `messages.requestSimpleWebView` | `functions.messages.RequestSimpleWebViewRequest` | `from_switch_webview: bool` (optional), `from_side_menu: bool` (optional), `compact: bool` (optional), `fullscreen: bool` (optional), `bot: InputUser`, `url: string` (optional), `start_param: string` (optional), `theme_params: DataJSON` (optional), `platform: string` | `WebViewResult` |
| `messages.requestUrlAuth` | `functions.messages.RequestUrlAuthRequest` | `peer: InputPeer` (optional), `msg_id: int` (optional), `button_id: int` (optional), `url: string` (optional) | `UrlAuthResult` |
| `messages.requestWebView` | `functions.messages.RequestWebViewRequest` | `from_bot_menu: bool` (optional), `silent: bool` (optional), `peer: InputPeer`, `bot: InputUser`, `url: string` (optional), `start_param: string` (optional), `theme_params: DataJSON` (optional), `platform: string`, `reply_to: InputReplyTo` (optional), `send_as: InputPeer` (optional) | `WebViewResult` |
| `messages.saveDraft` | `functions.messages.SaveDraftRequest` | `no_webpage: bool` (optional), `reply_to_msg_id: int` (optional), `peer: InputPeer`, `message: string`, `entities: Vector<MessageEntity>` (optional) | `Bool` |
| `messages.saveGif` | `functions.messages.SaveGifRequest` | `id: InputDocument`, `unsave: Bool` | `Bool` |
| `messages.saveRecentSticker` | `functions.messages.SaveRecentStickerRequest` | `attached: bool` (optional), `id: InputDocument`, `unsave: Bool` | `Bool` |
| `messages.search` | `functions.messages.SearchRequest` | `peer: InputPeer`, `q: string`, `from_id: InputPeer` (optional), `top_msg_id: int` (optional), `filter: MessagesFilter`, `min_date: int`, `max_date: int`, `offset_id: int`, `add_offset: int`, `limit: int`, `max_id: int`, `min_id: int`, `hash: long` | `messages.Messages` |
| `messages.searchGlobal` | `functions.messages.SearchGlobalRequest` | `folder_id: int` (optional), `q: string`, `filter: MessagesFilter`, `min_date: int`, `max_date: int`, `offset_rate: int`, `offset_peer: InputPeer`, `offset_id: int`, `limit: int` | `messages.Messages` |
| `messages.searchGlobalExt` | `functions.messages.SearchGlobalExtRequest` | `flags: int`, `q: string`, `offset_date: int`, `offset_peer: InputPeer`, `offset_id: int`, `limit: int` | `messages.Messages` |
| `messages.searchStickerSets` | `functions.messages.SearchStickerSetsRequest` | `exclude_featured: bool` (optional), `q: string`, `hash: long` | `messages.FoundStickerSets` |
| `messages.sendEncrypted` | `functions.messages.SendEncryptedRequest` | `silent: bool` (optional), `peer: InputEncryptedChat`, `random_id: long`, `data: bytes` | `messages.SentEncryptedMessage` |
| `messages.sendEncryptedFile` | `functions.messages.SendEncryptedFileRequest` | `silent: bool` (optional), `peer: InputEncryptedChat`, `random_id: long`, `data: bytes`, `file: InputEncryptedFile` | `messages.SentEncryptedMessage` |
| `messages.sendEncryptedService` | `functions.messages.SendEncryptedServiceRequest` | `peer: InputEncryptedChat`, `random_id: long`, `data: bytes` | `messages.SentEncryptedMessage` |
| `messages.sendInlineBotResult` | `functions.messages.SendInlineBotResultRequest` | `silent: bool` (optional), `background: bool` (optional), `clear_draft: bool` (optional), `hide_via: bool` (optional), `peer: InputPeer`, `reply_to_msg_id: int` (optional), `random_id: long`, `query_id: long`, `id: string`, `schedule_date: int` (optional) | `Updates` |
| `messages.sendMedia` | `functions.messages.SendMediaRequest` | `silent: bool` (optional), `background: bool` (optional), `clear_draft: bool` (optional), `peer: InputPeer`, `reply_to_msg_id: int` (optional), `media: InputMedia`, `message: string`, `random_id: long`, `reply_markup: ReplyMarkup` (optional), `entities: Vector<MessageEntity>` (optional), `schedule_date: int` (optional), `noforwards: bool` (optional) | `Updates` |
| `messages.sendMessage` | `functions.messages.SendMessageRequest` | `no_webpage: bool` (optional), `silent: bool` (optional), `background: bool` (optional), `clear_draft: bool` (optional), `peer: InputPeer`, `reply_to_msg_id: int` (optional), `message: string`, `random_id: long`, `reply_markup: ReplyMarkup` (optional), `entities: Vector<MessageEntity>` (optional), `schedule_date: int` (optional), `noforwards: bool` (optional) | `Updates` |
| `messages.sendMultiMedia` | `functions.messages.SendMultiMediaRequest` | `silent: bool` (optional), `background: bool` (optional), `clear_draft: bool` (optional), `peer: InputPeer`, `reply_to_msg_id: int` (optional), `multi_media: Vector<InputSingleMedia>`, `schedule_date: int` (optional), `noforwards: bool` (optional) | `Updates` |
| `messages.sendScheduledMessages` | `functions.messages.SendScheduledMessagesRequest` | `peer: InputPeer`, `id: Vector<int>` | `Updates` |
| `messages.sendScreenshotNotification` | `functions.messages.SendScreenshotNotificationRequest` | `peer: InputPeer`, `reply_to_msg_id: int`, `random_id: long` | `Updates` |
| `messages.sendVote` | `functions.messages.SendVoteRequest` | `peer: InputPeer`, `msg_id: int`, `options: Vector<bytes>` | `Updates` |
| `messages.sendWebViewData` | `functions.messages.SendWebViewDataRequest` | `bot: InputUser`, `random_id: long`, `button_text: string`, `data: string` | `Updates` |
| `messages.sendWebViewResultMessage` | `functions.messages.SendWebViewResultMessageRequest` | `bot_query_id: string`, `result: InputBotInlineResult` | `WebViewMessageSent` |
| `messages.setBotCallbackAnswer` | `functions.messages.SetBotCallbackAnswerRequest` | `alert: bool` (optional), `query_id: long`, `message: string` (optional), `url: string` (optional), `cache_time: int` | `Bool` |
| `messages.setBotPrecheckoutResults` | `functions.messages.SetBotPrecheckoutResultsRequest` | `success: bool` (optional), `query_id: long`, `error: string` (optional) | `Bool` |
| `messages.setBotShippingResults` | `functions.messages.SetBotShippingResultsRequest` | `query_id: long`, `error: string` (optional), `shipping_options: Vector<ShippingOption>` (optional) | `Bool` |
| `messages.setChatTheme` | `functions.messages.SetChatThemeRequest` | `peer: InputPeer`, `emoticon: string` | `Updates` |
| `messages.setEncryptedTyping` | `functions.messages.SetEncryptedTypingRequest` | `peer: InputEncryptedChat`, `typing: Bool` | `Bool` |
| `messages.setGameScore` | `functions.messages.SetGameScoreRequest` | `edit_message: bool` (optional), `force: bool` (optional), `peer: InputPeer`, `id: int`, `user_id: InputUser`, `score: int` | `Updates` |
| `messages.setHistoryTTL` | `functions.messages.SetHistoryTTLRequest` | `peer: InputPeer`, `period: int` | `Updates` |
| `messages.setInlineBotResults` | `functions.messages.SetInlineBotResultsRequest` | `gallery: bool` (optional), `private: bool` (optional), `query_id: long`, `results: Vector<InputBotInlineResult>`, `cache_time: int`, `next_offset: string` (optional), `switch_pm: InlineBotSwitchPM` (optional) | `Bool` |
| `messages.setInlineGameScore` | `functions.messages.SetInlineGameScoreRequest` | `edit_message: bool` (optional), `force: bool` (optional), `id: InputBotInlineMessageID`, `user_id: InputUser`, `score: int` | `Bool` |
| `messages.setTyping` | `functions.messages.SetTypingRequest` | `peer: InputPeer`, `top_msg_id: int` (optional), `action: SendMessageAction` | `Bool` |
| `messages.startBot` | `functions.messages.StartBotRequest` | `bot: InputUser`, `peer: InputPeer`, `random_id: long`, `start_param: string` | `Updates` |
| `messages.startHistoryImport` | `functions.messages.StartHistoryImportRequest` | `peer: InputPeer`, `import_id: long` | `Bool` |
| `messages.toggleDialogPin` | `functions.messages.ToggleDialogPinRequest` | `pinned: bool` (optional), `peer: InputDialogPeer` | `Bool` |
| `messages.toggleNoForwards` | `functions.messages.ToggleNoForwardsRequest` | `peer: InputPeer`, `enabled: Bool` | `Updates` |
| `messages.toggleStickerSets` | `functions.messages.ToggleStickerSetsRequest` | `uninstall: bool` (optional), `archive: bool` (optional), `unarchive: bool` (optional), `stickersets: Vector<InputStickerSet>` | `Bool` |
| `messages.uninstallStickerSet` | `functions.messages.UninstallStickerSetRequest` | `stickerset: InputStickerSet` | `Bool` |
| `messages.unpinAllMessages` | `functions.messages.UnpinAllMessagesRequest` | `peer: InputPeer` | `messages.AffectedHistory` |
| `messages.updateDialogFilter` | `functions.messages.UpdateDialogFilterRequest` | `id: int`, `filter: DialogFilter` (optional) | `Bool` |
| `messages.updateDialogFiltersOrder` | `functions.messages.UpdateDialogFiltersOrderRequest` | `order: Vector<int>` | `Bool` |
| `messages.updatePinnedMessage` | `functions.messages.UpdatePinnedMessageRequest` | `silent: bool` (optional), `unpin: bool` (optional), `pm_oneside: bool` (optional), `peer: InputPeer`, `id: int` | `Updates` |
| `messages.uploadEncryptedFile` | `functions.messages.UploadEncryptedFileRequest` | `peer: InputEncryptedChat`, `file: InputEncryptedFile` | `EncryptedFile` |
| `messages.uploadImportedMedia` | `functions.messages.UploadImportedMediaRequest` | `peer: InputPeer`, `import_id: long`, `file_name: string`, `media: InputMedia` | `MessageMedia` |
| `messages.uploadMedia` | `functions.messages.UploadMediaRequest` | `peer: InputPeer`, `media: InputMedia` | `MessageMedia` |

Namespace payments
------------------

| Method | Python class | Parameters | Returns |
|---|---|---|---|
| `payments.clearSavedInfo` | `functions.payments.ClearSavedInfoRequest` | `credentials: bool` (optional), `info: bool` (optional) | `Bool` |
| `payments.getBankCardData` | `functions.payments.GetBankCardDataRequest` | `number: string` | `payments.BankCardData` |
| `payments.getPaymentForm` | `functions.payments.GetPaymentFormRequest` | `peer: InputPeer`, `msg_id: int`, `theme_params: DataJSON` (optional) | `payments.PaymentForm` |
| `payments.getPaymentReceipt` | `functions.payments.GetPaymentReceiptRequest` | `peer: InputPeer`, `msg_id: int` | `payments.PaymentReceipt` |
| `payments.getSavedInfo` | `functions.payments.GetSavedInfoRequest` | none | `payments.SavedInfo` |
| `payments.sendPaymentForm` | `functions.payments.SendPaymentFormRequest` | `form_id: long`, `peer: InputPeer`, `msg_id: int`, `requested_info_id: string` (optional), `shipping_option_id: string` (optional), `credentials: InputPaymentCredentials`, `tip_amount: long` (optional) | `payments.PaymentResult` |
| `payments.validateRequestedInfo` | `functions.payments.ValidateRequestedInfoRequest` | `save: bool` (optional), `peer: InputPeer`, `msg_id: int`, `info: PaymentRequestedInfo` | `payments.ValidatedRequestedInfo` |

Namespace phone
---------------

| Method | Python class | Parameters | Returns |
|---|---|---|---|
| `phone.acceptCall` | `functions.phone.AcceptCallRequest` | `peer: InputPhoneCall`, `g_b: bytes`, `protocol: PhoneCallProtocol` | `phone.PhoneCall` |
| `phone.checkGroupCall` | `functions.phone.CheckGroupCallRequest` | `call: InputGroupCall`, `sources: Vector<int>` | `Vector<int>` |
| `phone.confirmCall` | `functions.phone.ConfirmCallRequest` | `peer: InputPhoneCall`, `g_a: bytes`, `key_fingerprint: long`, `protocol: PhoneCallProtocol` | `phone.PhoneCall` |
| `phone.createGroupCall` | `functions.phone.CreateGroupCallRequest` | `peer: InputPeer`, `random_id: int`, `title: string` (optional), `schedule_date: int` (optional) | `Updates` |
| `phone.discardCall` | `functions.phone.DiscardCallRequest` | `video: bool` (optional), `peer: InputPhoneCall`, `duration: int`, `reason: PhoneCallDiscardReason`, `connection_id: long` | `Updates` |
| `phone.discardGroupCall` | `functions.phone.DiscardGroupCallRequest` | `call: InputGroupCall` | `Updates` |
| `phone.editGroupCallParticipant` | `functions.phone.EditGroupCallParticipantRequest` | `call: InputGroupCall`, `participant: InputPeer`, `muted: Bool` (optional), `volume: int` (optional), `raise_hand: Bool` (optional), `video_stopped: Bool` (optional), `video_paused: Bool` (optional), `presentation_paused: Bool` (optional) | `Updates` |
| `phone.editGroupCallTitle` | `functions.phone.EditGroupCallTitleRequest` | `call: InputGroupCall`, `title: string` | `Updates` |
| `phone.exportGroupCallInvite` | `functions.phone.ExportGroupCallInviteRequest` | `can_self_unmute: bool` (optional), `call: InputGroupCall` | `phone.ExportedGroupCallInvite` |
| `phone.getCallConfig` | `functions.phone.GetCallConfigRequest` | none | `DataJSON` |
| `phone.getGroupCall` | `functions.phone.GetGroupCallRequest` | `call: InputGroupCall`, `limit: int` | `phone.GroupCall` |
| `phone.getGroupCallJoinAs` | `functions.phone.GetGroupCallJoinAsRequest` | `peer: InputPeer` | `phone.JoinAsPeers` |
| `phone.getGroupParticipants` | `functions.phone.GetGroupParticipantsRequest` | `call: InputGroupCall`, `ids: Vector<InputPeer>`, `sources: Vector<int>`, `offset: string`, `limit: int` | `phone.GroupParticipants` |
| `phone.inviteToGroupCall` | `functions.phone.InviteToGroupCallRequest` | `call: InputGroupCall`, `users: Vector<InputUser>` | `Updates` |
| `phone.joinGroupCall` | `functions.phone.JoinGroupCallRequest` | `muted: bool` (optional), `video_stopped: bool` (optional), `call: InputGroupCall`, `join_as: InputPeer`, `invite_hash: string` (optional), `params: DataJSON` | `Updates` |
| `phone.joinGroupCallPresentation` | `functions.phone.JoinGroupCallPresentationRequest` | `call: InputGroupCall`, `params: DataJSON` | `Updates` |
| `phone.leaveGroupCall` | `functions.phone.LeaveGroupCallRequest` | `call: InputGroupCall`, `source: int` | `Updates` |
| `phone.leaveGroupCallPresentation` | `functions.phone.LeaveGroupCallPresentationRequest` | `call: InputGroupCall` | `Updates` |
| `phone.receivedCall` | `functions.phone.ReceivedCallRequest` | `peer: InputPhoneCall` | `Bool` |
| `phone.requestCall` | `functions.phone.RequestCallRequest` | `video: bool` (optional), `user_id: InputUser`, `random_id: int`, `g_a_hash: bytes`, `protocol: PhoneCallProtocol` | `phone.PhoneCall` |
| `phone.saveCallDebug` | `functions.phone.SaveCallDebugRequest` | `peer: InputPhoneCall`, `debug: DataJSON` | `Bool` |
| `phone.saveDefaultGroupCallJoinAs` | `functions.phone.SaveDefaultGroupCallJoinAsRequest` | `peer: InputPeer`, `join_as: InputPeer` | `Bool` |
| `phone.sendSignalingData` | `functions.phone.SendSignalingDataRequest` | `peer: InputPhoneCall`, `data: bytes` | `Bool` |
| `phone.setCallRating` | `functions.phone.SetCallRatingRequest` | `user_initiative: bool` (optional), `peer: InputPhoneCall`, `rating: int`, `comment: string` | `Updates` |
| `phone.startScheduledGroupCall` | `functions.phone.StartScheduledGroupCallRequest` | `call: InputGroupCall` | `Updates` |
| `phone.toggleGroupCallRecord` | `functions.phone.ToggleGroupCallRecordRequest` | `start: bool` (optional), `video: bool` (optional), `call: InputGroupCall`, `title: string` (optional), `video_portrait: Bool` (optional) | `Updates` |
| `phone.toggleGroupCallSettings` | `functions.phone.ToggleGroupCallSettingsRequest` | `reset_invite_hash: bool` (optional), `call: InputGroupCall`, `join_muted: Bool` (optional) | `Updates` |
| `phone.toggleGroupCallStartSubscription` | `functions.phone.ToggleGroupCallStartSubscriptionRequest` | `call: InputGroupCall`, `subscribed: Bool` | `Updates` |

Namespace photos
----------------

| Method | Python class | Parameters | Returns |
|---|---|---|---|
| `photos.deletePhotos` | `functions.photos.DeletePhotosRequest` | `id: Vector<InputPhoto>` | `Vector<long>` |
| `photos.getUserPhotos` | `functions.photos.GetUserPhotosRequest` | `user_id: InputUser`, `offset: int`, `max_id: long`, `limit: int` | `photos.Photos` |
| `photos.updateProfilePhoto` | `functions.photos.UpdateProfilePhotoRequest` | `id: InputPhoto` | `photos.Photo` |
| `photos.uploadProfilePhoto` | `functions.photos.UploadProfilePhotoRequest` | `file: InputFile` (optional), `video: InputFile` (optional), `video_start_ts: double` (optional) | `photos.Photo` |

Namespace report
----------------

| Method | Python class | Parameters | Returns |
|---|---|---|---|
| `report.getReasons` | `functions.report.GetReasonsRequest` | `lang: string` | `Vector<report.Reason>` |

Namespace stats
---------------

| Method | Python class | Parameters | Returns |
|---|---|---|---|
| `stats.getBroadcastStats` | `functions.stats.GetBroadcastStatsRequest` | `dark: bool` (optional), `channel: InputChannel` | `stats.BroadcastStats` |
| `stats.getMegagroupStats` | `functions.stats.GetMegagroupStatsRequest` | `dark: bool` (optional), `channel: InputChannel` | `stats.MegagroupStats` |
| `stats.getMessagePublicForwards` | `functions.stats.GetMessagePublicForwardsRequest` | `channel: InputChannel`, `msg_id: int`, `offset_rate: int`, `offset_peer: InputPeer`, `offset_id: int`, `limit: int` | `messages.Messages` |
| `stats.getMessageStats` | `functions.stats.GetMessageStatsRequest` | `dark: bool` (optional), `channel: InputChannel`, `msg_id: int` | `stats.MessageStats` |
| `stats.loadAsyncGraph` | `functions.stats.LoadAsyncGraphRequest` | `token: string`, `x: long` (optional) | `StatsGraph` |

Namespace stickers
------------------

| Method | Python class | Parameters | Returns |
|---|---|---|---|
| `stickers.addStickerToSet` | `functions.stickers.AddStickerToSetRequest` | `stickerset: InputStickerSet`, `sticker: InputStickerSetItem` | `messages.StickerSet` |
| `stickers.changeStickerPosition` | `functions.stickers.ChangeStickerPositionRequest` | `sticker: InputDocument`, `position: int` | `messages.StickerSet` |
| `stickers.checkShortName` | `functions.stickers.CheckShortNameRequest` | `short_name: string` | `Bool` |
| `stickers.createStickerSet` | `functions.stickers.CreateStickerSetRequest` | `masks: bool` (optional), `animated: bool` (optional), `user_id: InputUser`, `title: string`, `short_name: string`, `thumb: InputDocument` (optional), `stickers: Vector<InputStickerSetItem>`, `software: string` (optional) | `messages.StickerSet` |
| `stickers.removeStickerFromSet` | `functions.stickers.RemoveStickerFromSetRequest` | `sticker: InputDocument` | `messages.StickerSet` |
| `stickers.setStickerSetThumb` | `functions.stickers.SetStickerSetThumbRequest` | `stickerset: InputStickerSet`, `thumb: InputDocument` | `messages.StickerSet` |
| `stickers.suggestShortName` | `functions.stickers.SuggestShortNameRequest` | `title: string` | `stickers.SuggestedShortName` |

Namespace updates
-----------------

| Method | Python class | Parameters | Returns |
|---|---|---|---|
| `updates.getChannelDifference` | `functions.updates.GetChannelDifferenceRequest` | `force: bool` (optional), `channel: InputChannel`, `filter: ChannelMessagesFilter`, `pts: int`, `limit: int` | `updates.ChannelDifference` |
| `updates.getDifference` | `functions.updates.GetDifferenceRequest` | `pts: int`, `pts_total_limit: int` (optional), `date: int`, `qts: int` | `updates.Difference` |
| `updates.getState` | `functions.updates.GetStateRequest` | none | `updates.State` |

Namespace upload
----------------

| Method | Python class | Parameters | Returns |
|---|---|---|---|
| `upload.getCdnFile` | `functions.upload.GetCdnFileRequest` | `file_token: bytes`, `offset: int`, `limit: int` | `upload.CdnFile` |
| `upload.getCdnFileHashes` | `functions.upload.GetCdnFileHashesRequest` | `file_token: bytes`, `offset: int` | `Vector<FileHash>` |
| `upload.getFile` | `functions.upload.GetFileRequest` | `precise: bool` (optional), `cdn_supported: bool` (optional), `location: InputFileLocation`, `offset: int`, `limit: int` | `upload.File` |
| `upload.getFile2` | `functions.upload.GetFile2Request` | `location: InputFileLocation`, `offset: int`, `limit: int` | `upload.File` |
| `upload.getFileHashes` | `functions.upload.GetFileHashesRequest` | `location: InputFileLocation`, `offset: int` | `Vector<FileHash>` |
| `upload.getWebFile` | `functions.upload.GetWebFileRequest` | `location: InputWebFileLocation`, `offset: int`, `limit: int` | `upload.WebFile` |
| `upload.reuploadCdnFile` | `functions.upload.ReuploadCdnFileRequest` | `file_token: bytes`, `request_token: bytes` | `Vector<FileHash>` |
| `upload.saveBigFilePart` | `functions.upload.SaveBigFilePartRequest` | `file_id: long`, `file_part: int`, `file_total_parts: int`, `bytes: bytes`, `peer: Peer` (optional), `totalFileSize: long` (optional) | `Bool` |
| `upload.saveFilePart` | `functions.upload.SaveFilePartRequest` | `file_id: long`, `file_part: int`, `bytes: bytes`, `peer: Peer` (optional), `totalFileSize: long` (optional) | `Bool` |

Namespace users
---------------

| Method | Python class | Parameters | Returns |
|---|---|---|---|
| `users.getFullUser` | `functions.users.GetFullUserRequest` | `id: InputUser` | `UserFull` |
| `users.getUsers` | `functions.users.GetUsersRequest` | `id: Vector<InputUser>` | `Vector<User>` |
| `users.setSecureValueErrors` | `functions.users.SetSecureValueErrorsRequest` | `id: InputUser`, `errors: Vector<SecureValueError>` | `Bool` |
