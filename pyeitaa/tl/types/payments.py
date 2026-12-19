"""Generated from the TL schema (layer 135). Do not edit by hand."""
from ..tlobject import FLAGS_MARK, TLObject, register


@register
class PaymentForm(TLObject):
    """
    TL: payments.paymentForm  (0x1694761b)
    Type: payments.PaymentForm

    can_save_credentials: flags.2?true
    password_missing: flags.3?true
    form_id: long
    bot_id: long
    invoice: Invoice
    provider_id: long
    url: string
    native_provider: flags.4?string
    native_params: flags.4?DataJSON
    saved_info: flags.0?PaymentRequestedInfo
    saved_credentials: flags.1?PaymentSavedCredentials
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0x1694761b
    QUALNAME = 'payments.paymentForm'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('can_save_credentials', 'can_save_credentials', 'flags.2?true'),
        ('password_missing', 'password_missing', 'flags.3?true'),
        ('form_id', 'form_id', 'long'),
        ('bot_id', 'bot_id', 'long'),
        ('invoice', 'invoice', 'Invoice'),
        ('provider_id', 'provider_id', 'long'),
        ('url', 'url', 'string'),
        ('native_provider', 'native_provider', 'flags.4?string'),
        ('native_params', 'native_params', 'flags.4?DataJSON'),
        ('saved_info', 'saved_info', 'flags.0?PaymentRequestedInfo'),
        ('saved_credentials', 'saved_credentials', 'flags.1?PaymentSavedCredentials'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, form_id: int, bot_id: int, invoice: 'TLObject', provider_id: int, url: str, users: list, can_save_credentials: bool = None, password_missing: bool = None, native_provider: str = None, native_params: 'TLObject' = None, saved_info: 'TLObject' = None, saved_credentials: 'TLObject' = None):
        self.can_save_credentials = can_save_credentials
        self.password_missing = password_missing
        self.form_id = form_id
        self.bot_id = bot_id
        self.invoice = invoice
        self.provider_id = provider_id
        self.url = url
        self.native_provider = native_provider
        self.native_params = native_params
        self.saved_info = saved_info
        self.saved_credentials = saved_credentials
        self.users = users


@register
class ValidatedRequestedInfo(TLObject):
    """
    TL: payments.validatedRequestedInfo  (0xd1451883)
    Type: payments.ValidatedRequestedInfo

    id: flags.0?string
    shipping_options: flags.1?Vector<ShippingOption>
    """
    CONSTRUCTOR_ID = 0xd1451883
    QUALNAME = 'payments.validatedRequestedInfo'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('id', 'id', 'flags.0?string'),
        ('shipping_options', 'shipping_options', 'flags.1?Vector<ShippingOption>'),
    )

    def __init__(self, id: str = None, shipping_options: list = None):
        self.id = id
        self.shipping_options = shipping_options


@register
class PaymentResult(TLObject):
    """
    TL: payments.paymentResult  (0x4e5f810d)
    Type: payments.PaymentResult

    updates: Updates
    """
    CONSTRUCTOR_ID = 0x4e5f810d
    QUALNAME = 'payments.paymentResult'
    _PARAMS = (
        ('updates', 'updates', 'Updates'),
    )

    def __init__(self, updates: 'TLObject'):
        self.updates = updates


@register
class PaymentVerificationNeeded(TLObject):
    """
    TL: payments.paymentVerificationNeeded  (0xd8411139)
    Type: payments.PaymentResult

    url: string
    """
    CONSTRUCTOR_ID = 0xd8411139
    QUALNAME = 'payments.paymentVerificationNeeded'
    _PARAMS = (
        ('url', 'url', 'string'),
    )

    def __init__(self, url: str):
        self.url = url


@register
class PaymentReceipt(TLObject):
    """
    TL: payments.paymentReceipt  (0x70c4fe03)
    Type: payments.PaymentReceipt

    date: int
    bot_id: long
    provider_id: long
    title: string
    description: string
    photo: flags.2?WebDocument
    invoice: Invoice
    info: flags.0?PaymentRequestedInfo
    shipping: flags.1?ShippingOption
    tip_amount: flags.3?long
    currency: string
    total_amount: long
    credentials_title: string
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0x70c4fe03
    QUALNAME = 'payments.paymentReceipt'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('date', 'date', 'int'),
        ('bot_id', 'bot_id', 'long'),
        ('provider_id', 'provider_id', 'long'),
        ('title', 'title', 'string'),
        ('description', 'description', 'string'),
        ('photo', 'photo', 'flags.2?WebDocument'),
        ('invoice', 'invoice', 'Invoice'),
        ('info', 'info', 'flags.0?PaymentRequestedInfo'),
        ('shipping', 'shipping', 'flags.1?ShippingOption'),
        ('tip_amount', 'tip_amount', 'flags.3?long'),
        ('currency', 'currency', 'string'),
        ('total_amount', 'total_amount', 'long'),
        ('credentials_title', 'credentials_title', 'string'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, date: int, bot_id: int, provider_id: int, title: str, description: str, invoice: 'TLObject', currency: str, total_amount: int, credentials_title: str, users: list, photo: 'TLObject' = None, info: 'TLObject' = None, shipping: 'TLObject' = None, tip_amount: int = None):
        self.date = date
        self.bot_id = bot_id
        self.provider_id = provider_id
        self.title = title
        self.description = description
        self.photo = photo
        self.invoice = invoice
        self.info = info
        self.shipping = shipping
        self.tip_amount = tip_amount
        self.currency = currency
        self.total_amount = total_amount
        self.credentials_title = credentials_title
        self.users = users


@register
class SavedInfo(TLObject):
    """
    TL: payments.savedInfo  (0xfb8fe43c)
    Type: payments.SavedInfo

    has_saved_credentials: flags.1?true
    saved_info: flags.0?PaymentRequestedInfo
    """
    CONSTRUCTOR_ID = 0xfb8fe43c
    QUALNAME = 'payments.savedInfo'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('has_saved_credentials', 'has_saved_credentials', 'flags.1?true'),
        ('saved_info', 'saved_info', 'flags.0?PaymentRequestedInfo'),
    )

    def __init__(self, has_saved_credentials: bool = None, saved_info: 'TLObject' = None):
        self.has_saved_credentials = has_saved_credentials
        self.saved_info = saved_info


@register
class BankCardData(TLObject):
    """
    TL: payments.bankCardData  (0x3e24e573)
    Type: payments.BankCardData

    title: string
    open_urls: Vector<BankCardOpenUrl>
    """
    CONSTRUCTOR_ID = 0x3e24e573
    QUALNAME = 'payments.bankCardData'
    _PARAMS = (
        ('title', 'title', 'string'),
        ('open_urls', 'open_urls', 'Vector<BankCardOpenUrl>'),
    )

    def __init__(self, title: str, open_urls: list):
        self.title = title
        self.open_urls = open_urls
