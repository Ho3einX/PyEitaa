"""Generated from the TL schema (layer 135). Do not edit by hand."""
from ..tlobject import FLAGS_MARK, TLObject, TLRequest, register
from ...helpers import generate_random_long


@register
class GetPaymentFormRequest(TLRequest):
    """
    TL: payments.getPaymentForm  (0x8a333c8d)
    Returns: payments.PaymentForm

    peer: InputPeer
    msg_id: int
    theme_params: flags.0?DataJSON
    """
    CONSTRUCTOR_ID = 0x8a333c8d
    QUALNAME = 'payments.getPaymentForm'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('peer', 'peer', 'InputPeer'),
        ('msg_id', 'msg_id', 'int'),
        ('theme_params', 'theme_params', 'flags.0?DataJSON'),
    )
    _RESULT = 'payments.PaymentForm'

    def __init__(self, peer: 'TLObject', msg_id: int, theme_params: 'TLObject' = None):
        self.peer = peer
        self.msg_id = msg_id
        self.theme_params = theme_params


@register
class GetPaymentReceiptRequest(TLRequest):
    """
    TL: payments.getPaymentReceipt  (0x2478d1cc)
    Returns: payments.PaymentReceipt

    peer: InputPeer
    msg_id: int
    """
    CONSTRUCTOR_ID = 0x2478d1cc
    QUALNAME = 'payments.getPaymentReceipt'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('msg_id', 'msg_id', 'int'),
    )
    _RESULT = 'payments.PaymentReceipt'

    def __init__(self, peer: 'TLObject', msg_id: int):
        self.peer = peer
        self.msg_id = msg_id


@register
class ValidateRequestedInfoRequest(TLRequest):
    """
    TL: payments.validateRequestedInfo  (0xdb103170)
    Returns: payments.ValidatedRequestedInfo

    save: flags.0?true
    peer: InputPeer
    msg_id: int
    info: PaymentRequestedInfo
    """
    CONSTRUCTOR_ID = 0xdb103170
    QUALNAME = 'payments.validateRequestedInfo'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('save', 'save', 'flags.0?true'),
        ('peer', 'peer', 'InputPeer'),
        ('msg_id', 'msg_id', 'int'),
        ('info', 'info', 'PaymentRequestedInfo'),
    )
    _RESULT = 'payments.ValidatedRequestedInfo'

    def __init__(self, peer: 'TLObject', msg_id: int, info: 'TLObject', save: bool = None):
        self.save = save
        self.peer = peer
        self.msg_id = msg_id
        self.info = info


@register
class SendPaymentFormRequest(TLRequest):
    """
    TL: payments.sendPaymentForm  (0x30c3bc9d)
    Returns: payments.PaymentResult

    form_id: long
    peer: InputPeer
    msg_id: int
    requested_info_id: flags.0?string
    shipping_option_id: flags.1?string
    credentials: InputPaymentCredentials
    tip_amount: flags.2?long
    """
    CONSTRUCTOR_ID = 0x30c3bc9d
    QUALNAME = 'payments.sendPaymentForm'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('form_id', 'form_id', 'long'),
        ('peer', 'peer', 'InputPeer'),
        ('msg_id', 'msg_id', 'int'),
        ('requested_info_id', 'requested_info_id', 'flags.0?string'),
        ('shipping_option_id', 'shipping_option_id', 'flags.1?string'),
        ('credentials', 'credentials', 'InputPaymentCredentials'),
        ('tip_amount', 'tip_amount', 'flags.2?long'),
    )
    _RESULT = 'payments.PaymentResult'

    def __init__(self, form_id: int, peer: 'TLObject', msg_id: int, credentials: 'TLObject', requested_info_id: str = None, shipping_option_id: str = None, tip_amount: int = None):
        self.form_id = form_id
        self.peer = peer
        self.msg_id = msg_id
        self.requested_info_id = requested_info_id
        self.shipping_option_id = shipping_option_id
        self.credentials = credentials
        self.tip_amount = tip_amount


@register
class GetSavedInfoRequest(TLRequest):
    """
    TL: payments.getSavedInfo  (0x227d824b)
    Returns: payments.SavedInfo
    """
    CONSTRUCTOR_ID = 0x227d824b
    QUALNAME = 'payments.getSavedInfo'
    _PARAMS = (
    )
    _RESULT = 'payments.SavedInfo'

    def __init__(self):
        pass


@register
class ClearSavedInfoRequest(TLRequest):
    """
    TL: payments.clearSavedInfo  (0xd83d70c1)
    Returns: Bool

    credentials: flags.0?true
    info: flags.1?true
    """
    CONSTRUCTOR_ID = 0xd83d70c1
    QUALNAME = 'payments.clearSavedInfo'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('credentials', 'credentials', 'flags.0?true'),
        ('info', 'info', 'flags.1?true'),
    )
    _RESULT = 'Bool'

    def __init__(self, credentials: bool = None, info: bool = None):
        self.credentials = credentials
        self.info = info


@register
class GetBankCardDataRequest(TLRequest):
    """
    TL: payments.getBankCardData  (0x2e79d779)
    Returns: payments.BankCardData

    number: string
    """
    CONSTRUCTOR_ID = 0x2e79d779
    QUALNAME = 'payments.getBankCardData'
    _PARAMS = (
        ('number', 'number', 'string'),
    )
    _RESULT = 'payments.BankCardData'

    def __init__(self, number: str):
        self.number = number
