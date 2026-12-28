import os
import sys
import re
import io
import ast
import json
import time
import math
import html as html_lib
import base64
import ctypes
import struct
import hashlib
import hmac
import codecs
import socket
import shutil
import winreg
import msvcrt
import secrets
import operator
import platform
import winsound
import datetime
import webbrowser
import subprocess
import urllib.request
from pathlib import Path
from fractions import Fraction
from decimal import Decimal, InvalidOperation
from email.utils import parsedate_to_datetime

import psutil
import requests
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, Confirm
from rich.align import Align
from rich.text import Text
from rich.live import Live
from rich import box

APP_NAME = "WinFictio"
DATA_DIR = Path.cwd() / "WinFictioData"
DATA_DIR.mkdir(exist_ok=True)
LOGS_DIR = DATA_DIR / "logs"
LOGS_DIR.mkdir(exist_ok=True)

CONFIG_FILE = DATA_DIR / "config.json"
BLOCKED_SITES_FILE = DATA_DIR / "blocked_sites.json"
BLOCKED_APPS_FILE = DATA_DIR / "blocked_apps.json"
RATES_CACHE_FILE = DATA_DIR / "rates_cache.json"
GUARD_LOG_FILE = DATA_DIR / "guard.log"

HOSTS_PATH = Path(r"C:\Windows\System32\drivers\etc\hosts")
HOSTS_START = "# === WINFICTIO BLOCK START ==="
HOSTS_END = "# === WINFICTIO BLOCK END ==="

C_PRIMARY = "#FF1E42"
C_CRIMSON = "#DC143C"
C_DEEP = "#8B0020"
C_SOFT = "#FF8FA3"
C_TEXT = "#FFF0F3"
C_DIM = "#8E5A65"

DNS_PRESETS = [
    ("XBOX DNS (France) [RECOMMENDED]", "87.228.47.200", "87.228.47.201"),
    ("GOOGLE DNS (USA)", "8.8.8.8", "8.8.4.4"),
    ("CLOUDFLARE DNS (Europe)", "1.1.1.1", "1.0.0.1"),
    ("YANDEX DNS (Russia)", "77.88.8.8", "77.88.8.1"),
    ("QUAD9 DNS (Global)", "9.9.9.9", "149.112.112.112"),
    ("ROBLOX ICONS FIX (GeoHide)", "95.182.120.241", "9.9.9.9"),
    ("COMSS.ONE DNS (Bypass)", "83.220.169.155", "212.109.195.93"),
    ("COMSS.ONE DNS (Alt)", "195.133.25.16", "195.133.25.99"),
    ("GEOHIDE DNS (Smart)", "45.155.204.190", "193.233.112.67"),
    ("CONTROLD DNS (Free)", "76.76.2.11", "76.76.2.3"),
    ("ADGUARD DNS (NoFilter)", "94.140.14.14", "94.140.15.15"),
    ("OPENDNS (Roblox)", "208.67.222.123", "208.67.220.123"),
    ("QUAD9 DNS (Roblox)", "9.9.9.9", "149.112.112.112"),
    ("ADGUARD DNS (Roblox)", "94.140.14.14", "94.140.15.15"),
]

LANG_NAMES = {
    "en": "English",
    "ru": "Русский",
    "zh": "中文 (Chinese)",
    "uk": "Українська",
    "kk": "Қазақша",
}

TRANSLATIONS = {
    "en": {
        "loading_data": "Loading data",
        "press_space": "[ Press SPACE to continue ]",
        "subtitle": "Crimson Windows Multi-Tool Suite  |  By Colabichas",
        "rights": "Privileges",
        "admin": "ADMIN",
        "user": "USER (limited)",
        "col_tools": "Tools & Media",
        "col_sys": "System & Utilities",
        "m1": "Fake Error Windows",
        "m2": "Shutdown PC",
        "m3": "Download HTML File",
        "m4": "Process Logger (New CMD)",
        "m5": "Pin Photo / Video Overlay",
        "m6": "Website Blocker (GUI)",
        "m7": "Cursor Changer (GUI)",
        "m8": "Change System Date",
        "m9": "Reset System Date",
        "m10": "App Blocker / Password (GUI)",
        "m11": "Full System Specs (HTML)",
        "m12": "Encrypt Text",
        "m13": "Decrypt Text",
        "m14": "Remove OneDrive Completely",
        "m15": "Windows Version",
        "m16": "Change DNS (List + Custom)",
        "m17": "Process Controller (Freeze / Behavior)",
        "m18": "EXE Inspector (PE / Strings)",
        "m19": "Language Settings",
        "m20": "Restart as Administrator",
        "m21": "Photo Converter (GUI)",
        "m22": "Audio Converter + Tags (GUI)",
        "m23": "Photo Quality Changer (GUI)",
        "m24": "Background Remover / Eyedropper (GUI)",
        "m25": "Currency Converter (Live Rates)",
        "m26": "Calculator (Fractions & Column) [\\]",
        "exit_hint": "[0] Exit",
        "prompt_action": "WinFictio > Select action",
        "press_enter": "Press Enter to return to menu...",
        "need_admin": "Administrator privileges are required for this action!",
        "invalid_choice": "Invalid menu option.",
        "bye": "Shutting down WinFictio. Background Guard stays active if enabled.",
        "cancelled": "Operation cancelled.",
        "done": "Completed successfully!",
        "error": "Error",
        "lang_title": "Language Selection (Saved Automatically)",
        "lang_saved": "Language updated and saved!",
        "proc_title": "Process Controller — Zombify & Behavior",
        "proc_ask": "Enter process name (e.g. notepad.exe)",
        "proc_not_found": "Process not found or inaccessible!",
        "proc_ops": (
            "[1] Zombify / Freeze process (Suspend threads)\n"
            "[2] Revive / Unfreeze process (Resume threads)\n"
            "[3] Change CPU Priority\n"
            "[4] Change CPU Core Affinity\n"
            "[5] Window Behavior (Title / Opacity / Lock Input / Hide / Topmost)\n"
            "[6] Terminate Process Tree\n"
            "[0] Back"
        ),
        "exe_title": "EXE Static Inspector (PE Headers, Entropy & Strings)",
        "exe_note": (
            "Note: Compiled .exe files contain machine code, not encrypted source code. "
            "This tool safely inspects PE headers, architecture, compiler/packer markers, hashes, and extracts readable strings."
        ),
        "exe_pick": "Opening Explorer to select an .exe file...",
        "exe_saved": "EXE inspection report saved & opened:",
        "pwd_title": "WinFictio — App Protection",
        "pwd_prompt": "App «{name}» is protected.\nEnter password to unlock:",
        "pwd_wrong": "Wrong password! Try again.",
    },
    "ru": {
        "loading_data": "Загрузка данных",
        "press_space": "[ Нажмите ПРОБЕЛ чтобы продолжить ]",
        "subtitle": "Алый системный комбайн для Windows  |  By Colabichas",
        "rights": "Права",
        "admin": "АДМИН",
        "user": "ПОЛЬЗОВАТЕЛЬ (ограничено)",
        "col_tools": "Инструменты и Медиа",
        "col_sys": "Система и Утилиты",
        "m1": "Фейковые окна ошибок",
        "m2": "Выключить ПК",
        "m3": "Скачать HTML файл",
        "m4": "Логгер процесса (новое CMD)",
        "m5": "Закрепить фото / видео",
        "m6": "Блокировка сайтов (GUI)",
        "m7": "Изменить курсор (GUI)",
        "m8": "Изменить дату на ПК",
        "m9": "Сбросить дату на текущую",
        "m10": "Блокировка приложений / Пароль",
        "m11": "Все системные характеристики (HTML)",
        "m12": "Зашифровать текст",
        "m13": "Расшифровать текст",
        "m14": "Удалить OneDrive полностью",
        "m15": "Версия Windows",
        "m16": "Сменить DNS (список + вручную)",
        "m17": "Изменение процесса (зомби / поведение)",
        "m18": "EXE-инспектор (PE / строки)",
        "m19": "Язык программы (Language)",
        "m20": "Перезапуск от имени администратора",
        "m21": "Конвертер фото (GUI)",
        "m22": "Конвертер звука + Теги (GUI)",
        "m23": "Изменить качество фото (GUI)",
        "m24": "Убрать фон / Пипетка (GUI)",
        "m25": "Конвертер валют (по курсу)",
        "m26": "Калькулятор (дроби / столбик) [\\]",
        "exit_hint": "[0] Выход",
        "prompt_action": "WinFictio > Выбери действие",
        "press_enter": "Нажми Enter для возврата в меню...",
        "need_admin": "Для этого действия нужны права администратора!",
        "invalid_choice": "Неверный пункт меню.",
        "bye": "Выход из WinFictio. Фоновый страж приложений продолжает работу!",
        "cancelled": "Операция отменена.",
        "done": "Успешно выполнено!",
        "error": "Ошибка",
        "lang_title": "Выбор языка (сохраняется автоматически)",
        "lang_saved": "Язык изменён и сохранён!",
        "proc_title": "Управление процессом — Зомбирование и поведение",
        "proc_ask": "Введи имя процесса (например, notepad.exe)",
        "proc_not_found": "Процесс не найден или недоступен!",
        "proc_ops": (
            "[1] Зомбировать / Заморозить процесс (Suspend)\n"
            "[2] Оживить / Разморозить процесс (Resume)\n"
            "[3] Изменить приоритет CPU\n"
            "[4] Изменить привязку к ядрам CPU (Affinity)\n"
            "[5] Поведение окна (Заголовок / Прозрачность / Блок ввода / Скрыть / Поверх)\n"
            "[6] Завершить дерево процессов\n"
            "[0] Назад"
        ),
        "exe_title": "EXE-инспектор (PE-заголовки, энтропия и строки)",
        "exe_note": (
            "Примечание: .exe содержит машинный код, а не зашифрованный исходник. "
            "Инструмент разбирает PE-заголовки, архитектуру, метки компиляторов, хэши и извлекает читаемые строки."
        ),
        "exe_pick": "Открывается проводник для выбора .exe файла...",
        "exe_saved": "Отчёт анализа EXE сохранён и открыт:",
        "pwd_title": "WinFictio — Защита приложения",
        "pwd_prompt": "Приложение «{name}» защищено паролем.\nВведите пароль для разблокировки:",
        "pwd_wrong": "Неверный пароль! Попробуйте снова.",
    },
    "zh": {
        "loading_data": "正在加载数据",
        "press_space": "[ 按 空格键 继续 ]",
        "subtitle": "猩红 Windows 多功能控制台  |  By Colabichas",
        "rights": "权限",
        "admin": "管理员",
        "user": "普通用户 (受限)",
        "col_tools": "工具与媒体",
        "col_sys": "系统与实用程序",
        "m1": "伪造错误弹窗",
        "m2": "关闭电脑",
        "m3": "下载 HTML 文件",
        "m4": "进程日志监控 (独立窗口)",
        "m5": "屏幕置顶图片 / 视频",
        "m6": "网站屏蔽器 (GUI)",
        "m7": "更改鼠标指针 (GUI)",
        "m8": "修改系统日期",
        "m9": "恢复当前日期",
        "m10": "应用锁定 / 密码保护 (GUI)",
        "m11": "完整硬件配置报告 (HTML)",
        "m12": "加密文本",
        "m13": "解密文本",
        "m14": "彻底卸载 OneDrive",
        "m15": "Windows 版本信息",
        "m16": "切换 DNS (列表 + 自定义)",
        "m17": "进程控制 (冻结 / 行为修改)",
        "m18": "EXE 静态分析器 (PE / 字符串)",
        "m19": "语言设置 (Language)",
        "m20": "以管理员身份重启",
        "m21": "图片格式转换器 (GUI)",
        "m22": "音频转换器 + 标签封面 (GUI)",
        "m23": "调整图片质量 (GUI)",
        "m24": "吸管去背景工具 (GUI)",
        "m25": "实时汇率换算器 (GUI)",
        "m26": "多功能计算器 (分数 / 竖式) [\\]",
        "exit_hint": "[0] 退出",
        "prompt_action": "WinFictio > 请选择操作",
        "press_enter": "按 Enter 返回主菜单...",
        "need_admin": "此功能需要管理员权限！",
        "invalid_choice": "无效的菜单选项。",
        "bye": "正在退出 WinFictio，后台应用守护保持运行。",
        "cancelled": "操作已取消。",
        "done": "操作成功完成！",
        "error": "错误",
        "lang_title": "选择语言 (自动保存)",
        "lang_saved": "语言已更改并保存！",
        "proc_title": "进程控制 — 冻结与行为调整",
        "proc_ask": "输入进程名称 (例如 notepad.exe)",
        "proc_not_found": "未找到进程或无法访问！",
        "proc_ops": (
            "[1] 冻结 / 挂起进程 (Suspend)\n"
            "[2] 恢复进程运行 (Resume)\n"
            "[3] 修改 CPU 优先级\n"
            "[4] 修改 CPU 核心亲和性\n"
            "[5] 窗口行为 (标题 / 透明度 / 禁用输入 / 隐藏 / 置顶)\n"
            "[6] 结束进程树\n"
            "[0] 返回"
        ),
        "exe_title": "EXE 静态分析器 (PE 头、熵值与字符串)",
        "exe_note": "提示：编译后的 .exe 包含机器码而非加密源码。本工具解析 PE 头、架构、标记、哈希并提取可读字符串。",
        "exe_pick": "正在打开文件管理器选择 .exe 文件...",
        "exe_saved": "EXE 分析报告已保存并打开：",
        "pwd_title": "WinFictio — 应用密码保护",
        "pwd_prompt": "应用 «{name}» 受密码保护。\n请输入密码：",
        "pwd_wrong": "密码错误！请重试。",
    },
    "uk": {
        "loading_data": "Завантаження даних",
        "press_space": "[ Натисніть ПРОБІЛ щоб продовжити ]",
        "subtitle": "Багряний системний комбайн Windows  |  By Colabichas",
        "rights": "Права",
        "admin": "АДМІН",
        "user": "КОРИСТУВАЧ (обмежено)",
        "col_tools": "Інструменти та Медіа",
        "col_sys": "Система та Утиліти",
        "m1": "Фейкові вікна помилок",
        "m2": "Вимкнути ПК",
        "m3": "Завантажити HTML файл",
        "m4": "Логер процесу (окреме CMD)",
        "m5": "Закріпити фото / відео",
        "m6": "Блокування сайтів (GUI)",
        "m7": "Змінити курсор (GUI)",
        "m8": "Змінити дату на ПК",
        "m9": "Скинути дату на поточну",
        "m10": "Блокування програм / Пароль",
        "m11": "Усі характеристики системи (HTML)",
        "m12": "Зашифрувати текст",
        "m13": "Розшифрувати текст",
        "m14": "Повністю видалити OneDrive",
        "m15": "Версія Windows",
        "m16": "Змінити DNS (список + вручну)",
        "m17": "Зміна процесу (зомбі / поведінка)",
        "m18": "EXE-інспектор (PE / рядки)",
        "m19": "Мова програми (Language)",
        "m20": "Перезапуск від імені адміністратора",
        "m21": "Конвертер фото (GUI)",
        "m22": "Конвертер звуку + Теги (GUI)",
        "m23": "Змінити якість фото (GUI)",
        "m24": "Прибрати фон / Піпетка (GUI)",
        "m25": "Конвертер валют (за курсом)",
        "m26": "Калькулятор (дроби / стовпчик) [\\]",
        "exit_hint": "[0] Вихід",
        "prompt_action": "WinFictio > Обери дію",
        "press_enter": "Натисни Enter для повернення в меню...",
        "need_admin": "Для цієї дії потрібні права адміністратора!",
        "invalid_choice": "Невірний пункт меню.",
        "bye": "Вихід з WinFictio. Фоновий захист програм продовжує роботу!",
        "cancelled": "Операцію скасовано.",
        "done": "Успішно виконано!",
        "error": "Помилка",
        "lang_title": "Вибір мови (зберігається автоматично)",
        "lang_saved": "Мову змінено та збережено!",
        "proc_title": "Керування процесом — Заморозка та поведінка",
        "proc_ask": "Введи ім'я процесу (наприклад, notepad.exe)",
        "proc_not_found": "Процес не знайдено або недоступний!",
        "proc_ops": (
            "[1] Зомбувати / Заморозити процес (Suspend)\n"
            "[2] Оживити / Розморозити процес (Resume)\n"
            "[3] Змінити пріоритет CPU\n"
            "[4] Змінити прив'язку до ядер CPU\n"
            "[5] Поведінка вікна (Заголовок / Прозорість / Блок вводу / Приховати / Поверх)\n"
            "[6] Завершити дерево процесів\n"
            "[0] Назад"
        ),
        "exe_title": "EXE-інспектор (PE-заголовки, ентропія та рядки)",
        "exe_note": "Примітка: .exe містить машинний код, а не зашифрований вихідний код. Інструмент розбирає PE-заголовки, архітектуру, хеші та рядки.",
        "exe_pick": "Відкривається провідник для вибору .exe файлу...",
        "exe_saved": "Звіт аналізу EXE збережено та відкрито:",
        "pwd_title": "WinFictio — Захист програми",
        "pwd_prompt": "Програма «{name}» захищена паролем.\nВведіть пароль:",
        "pwd_wrong": "Невірний пароль! Спробуйте ще раз.",
    },
    "kk": {
        "loading_data": "Деректер жүктелуде",
        "press_space": "[ Жалғастыру үшін БОС ОРЫН (SPACE) басыңыз ]",
        "subtitle": "Алқызыл Windows жүйелік құралы  |  By Colabichas",
        "rights": "Құқықтар",
        "admin": "АДМИН",
        "user": "ҚОЛДАНУШЫ (шектеулі)",
        "col_tools": "Құралдар мен Медиа",
        "col_sys": "Жүйе және Утилиталар",
        "m1": "Жалған қате терезелері",
        "m2": "Компьютерді өшіру",
        "m3": "HTML файлды жүктеу",
        "m4": "Процесс логгері (жаңа CMD)",
        "m5": "Фото / видеоны бекіту",
        "m6": "Сайттарды бұғаттау (GUI)",
        "m7": "Курсорды өзгерту (GUI)",
        "m8": "Жүйе күнін өзгерту",
        "m9": "Күнді қалпына келтіру",
        "m10": "Қосымшаны бұғаттау / Құпиясөз",
        "m11": "Жүйенің толық сипаттамасы (HTML)",
        "m12": "Мәтінді шифрлау",
        "m13": "Мәтінді шифрдан шығару",
        "m14": "OneDrive-ты толық жою",
        "m15": "Windows нұсқасы",
        "m16": "DNS ауыстыру (тізім + қолмен)",
        "m17": "Процесті басқару (қатыру / мінез-құлық)",
        "m18": "EXE-инспектор (PE / жолдар)",
        "m19": "Бағдарлама тілі (Language)",
        "m20": "Администратор ретінде қайта қосу",
        "m21": "Фото конвертері (GUI)",
        "m22": "Аудио конвертері + Тегтер (GUI)",
        "m23": "Фото сапасын өзгерту (GUI)",
        "m24": "Фонды өшіру / Пипетка (GUI)",
        "m25": "Валюта конвертері (бағам)",
        "m26": "Калькулятор (бөлшек / баған) [\\]",
        "exit_hint": "[0] Шығу",
        "prompt_action": "WinFictio > Әрекетті таңдаңыз",
        "press_enter": "Мәзірге оралу үшін Enter басыңыз...",
        "need_admin": "Бұл әрекет үшін администратор құқықтары қажет!",
        "invalid_choice": "Қате таңдау.",
        "bye": "WinFictio жабылуда. Фондық қорғау жұмысын жалғастырады!",
        "cancelled": "Әрекет тоқтатылды.",
        "done": "Сәтті орындалды!",
        "error": "Қате",
        "lang_title": "Тілді таңдау (автоматты сақталады)",
        "lang_saved": "Тіл өзгертілді және сақталды!",
        "proc_title": "Процесті басқару — Қатыру және мінез-құлық",
        "proc_ask": "Процесс атауын енгізіңіз (мысалы, notepad.exe)",
        "proc_not_found": "Процесс табылмады немесе қолжетімсіз!",
        "proc_ops": (
            "[1] Процесті қатыру / зомби күйі (Suspend)\n"
            "[2] Процесті қайта қосу (Resume)\n"
            "[3] CPU басымдығын өзгерту\n"
            "[4] CPU ядроларына байлау (Affinity)\n"
            "[5] Терезе мінез-құлқы (Тақырып / Мөлдірлік / Енгізуді бұғаттау / Жасыру / Үстінде)\n"
            "[6] Процесс ағашын тоқтату\n"
            "[0] Артқа"
        ),
        "exe_title": "EXE-инспектор (PE тақырыптары, энтропия және жолдар)",
        "exe_note": "Ескерту: .exe файлдары машиналық кодтан тұрады. Құрал PE тақырыптарын, архитектураны, хэштерді және жолдарды талдайды.",
        "exe_pick": ".exe файлын таңдау үшін шолғыш ашылуда...",
        "exe_saved": "EXE талдау есебі сақталды және ашылды:",
        "pwd_title": "WinFictio — Қосымшаны қорғау",
        "pwd_prompt": "«{name}» қосымшасы құпиясөзбен қорғалған.\nҚұпиясөзді енгізіңіз:",
        "pwd_wrong": "Құпиясөз қате! Қайта көріңіз.",
    },
}

console = Console()


def load_json(path: Path, default):
    if path.exists():
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            return default
    return default


def save_json(path: Path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def get_lang() -> str:
    cfg = load_json(CONFIG_FILE, {"lang": "en"})
    lang = cfg.get("lang", "en")
    return lang if lang in TRANSLATIONS else "en"


def set_lang(lang_code: str):
    cfg = load_json(CONFIG_FILE, {})
    cfg["lang"] = lang_code
    save_json(CONFIG_FILE, cfg)


def t(key: str) -> str:
    lang = get_lang()
    return TRANSLATIONS.get(lang, TRANSLATIONS["en"]).get(key, TRANSLATIONS["en"].get(key, key))


def get_pythonw() -> str:
    """Возвращает pythonw.exe (без привязки к окну консоли) для фоновых воркеров."""
    if getattr(sys, "frozen", False):
        return sys.executable
    exe = Path(sys.executable)
    pw = exe.with_name("pythonw.exe")
    return str(pw) if pw.exists() else str(exe)


def is_admin() -> bool:
    try:
        return bool(ctypes.windll.shell32.IsUserAnAdmin())
    except Exception:
        return False


def relaunch_as_admin():
    params = " ".join(f'"{arg}"' for arg in sys.argv)
    ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, params, None, 1)
    sys.exit(0)


def run_cmd(cmd, shell=True):
    return subprocess.run(cmd, shell=shell, capture_output=True, text=True, encoding="utf-8", errors="ignore")


def run_ps(ps_script: str) -> str:
    res = subprocess.run(
        ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", ps_script],
        capture_output=True, text=True, encoding="utf-8", errors="ignore",
    )
    return res.stdout.strip()


def pause():
    console.print(f"\n[{C_DIM}]{t('press_enter')}[/{C_DIM}]")
    input()


def crimson_header(title_text: str):
    os.system("cls")
    frames = ["▌", "▛", "▀", "▜", "▐", "▟", "▄", "▙"]
    with Live(console=console, refresh_per_second=30, transient=True) as live:
        for i in range(6):
            ch = frames[i % len(frames)]
            live.update(
                Panel(
                    Align.center(f"[bold {C_PRIMARY}]{ch}  {title_text}  {ch}[/bold {C_PRIMARY}]"),
                    border_style=C_CRIMSON, box=box.HEAVY,
                )
            )
            time.sleep(0.025)
    console.print(
        Panel(
            Align.center(f"[bold {C_PRIMARY}]◆  {title_text}  ◆[/bold {C_PRIMARY}]"),
            border_style=C_PRIMARY, box=box.DOUBLE,
        )
    )


def get_ffmpeg_exe() -> str | None:
    exe = shutil.which("ffmpeg")
    if exe:
        return exe
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        return None


class POINT(ctypes.Structure):
    _fields_ = [("x", ctypes.c_long), ("y", ctypes.c_long)]


class RECT(ctypes.Structure):
    _fields_ = [("left", ctypes.c_long), ("top", ctypes.c_long), ("right", ctypes.c_long), ("bottom", ctypes.c_long)]


def get_cursor_offset_normalized():
    user32 = ctypes.windll.user32
    kernel32 = ctypes.windll.kernel32
    pt = POINT()
    if not user32.GetCursorPos(ctypes.byref(pt)):
        return 0.0, 0.0

    rect = RECT()
    hwnd = kernel32.GetConsoleWindow()
    valid_rect = False
    if hwnd and user32.GetWindowRect(hwnd, ctypes.byref(rect)):
        if (rect.right - rect.left) > 80 and (rect.bottom - rect.top) > 80:
            valid_rect = True
    if not valid_rect:
        fg = user32.GetForegroundWindow()
        if fg and user32.GetWindowRect(fg, ctypes.byref(rect)):
            if (rect.right - rect.left) > 80 and (rect.bottom - rect.top) > 80:
                valid_rect = True

    if valid_rect:
        cx, cy = (rect.left + rect.right) / 2.0, (rect.top + rect.bottom) / 2.0
        half_w, half_h = max(220.0, (rect.right - rect.left) / 2.0), max(160.0, (rect.bottom - rect.top) / 2.0)
    else:
        sw, sh = user32.GetSystemMetrics(0) or 1920, user32.GetSystemMetrics(1) or 1080
        cx, cy, half_w, half_h = sw / 2.0, sh / 2.0, sw / 2.0, sh / 2.0

    return max(-1.0, min(1.0, (pt.x - cx) / half_w)), max(-1.0, min(1.0, (pt.y - cy) / half_h))


def build_eye_text(dx: float, dy: float, openness: float) -> Text:
    rows, cols = 9, 43
    cx, cy = (cols - 1) / 2.0, (rows - 1) / 2.0
    txt = Text()
    px, py = dx * 0.44, dy * 0.34

    for r in range(rows):
        for c in range(cols):
            nx, ny = (c - cx) / 19.5, (r - cy) / 3.9
            if abs(nx) > 1.0:
                txt.append(" ")
                continue
            lid_y = (1.0 - nx * nx) * openness
            if openness <= 0.08:
                if r == 4 and abs(nx) <= 0.96:
                    txt.append("━", style=f"bold {C_PRIMARY}")
                elif r == 5 and abs(nx) <= 0.65:
                    txt.append("─", style=C_DEEP)
                else:
                    txt.append(" ")
                continue
            if abs(ny) > lid_y + 0.16:
                txt.append(" ")
            elif abs(ny) >= lid_y - 0.17:
                if abs(nx) > 0.88:
                    ch = "◆"
                elif ny < 0:
                    ch = "▀" if abs(nx) < 0.55 else ("╱" if nx < 0 else "╲")
                else:
                    ch = "▄" if abs(nx) < 0.55 else ("╲" if nx < 0 else "╱")
                txt.append(ch, style=f"bold {C_PRIMARY}")
            else:
                dist_sq = ((nx - px) * 2.15) ** 2 + ((ny - py) * 1.12) ** 2
                glint_sq = ((nx - (px - 0.08)) * 2.4) ** 2 + ((ny - (py - 0.15)) * 1.4) ** 2
                if glint_sq < 0.028 and dist_sq < 0.25:
                    txt.append("✦", style="bold #FFFFFF")
                elif dist_sq < 0.095:
                    txt.append("█", style="bold #0A0002")
                elif dist_sq < 0.23:
                    txt.append("▓", style=f"bold {C_PRIMARY}")
                elif dist_sq < 0.36:
                    txt.append("▒", style=C_CRIMSON)
                elif dist_sq < 0.44:
                    txt.append("░", style=C_DEEP)
                else:
                    txt.append("░", style="#6B2230" if abs(nx) > 0.72 else "#E8C5CC")
        if r < rows - 1:
            txt.append("\n")
    return txt


def compute_stuttered_progress(elapsed: float) -> float:
    keyframes = [
        (0.00, 0.00), (0.65, 0.15), (1.25, 0.15), (2.15, 0.43), (2.85, 0.43),
        (3.85, 0.71), (4.55, 0.71), (5.25, 0.90), (5.65, 0.90), (6.00, 1.00),
    ]
    if elapsed >= 6.0:
        return 1.0
    for i in range(len(keyframes) - 1):
        t0, p0 = keyframes[i]
        t1, p1 = keyframes[i + 1]
        if t0 <= elapsed <= t1:
            return p1 if t1 == t0 else p0 + (p1 - p0) * ((elapsed - t0) / (t1 - t0))
    return 1.0


def run_splash_screen():
    os.system("cls")
    start_time = time.perf_counter()
    next_blink = start_time + 1.6
    blink_duration = 0.24
    blink_start = -1.0
    bar_width = 60
    buffer_flushed = False

    with Live(console=console, refresh_per_second=24, screen=True) as live:
        while True:
            now = time.perf_counter()
            elapsed = now - start_time
            progress = compute_stuttered_progress(elapsed)
            dx, dy = get_cursor_offset_normalized()

            if blink_start < 0 and now >= next_blink:
                blink_start = now
            openness = 1.0
            if blink_start >= 0:
                bt = (now - blink_start) / blink_duration
                if bt >= 1.0:
                    blink_start = -1.0
                    next_blink = now + 2.1 + (secrets.randbelow(14) / 10.0)
                else:
                    openness = abs(math.cos(bt * math.pi))

            eye_art = build_eye_text(dx, dy, openness)
            filled = int(round(progress * bar_width))
            empty = bar_width - filled
            bar_str = f"[{C_PRIMARY}]{'=' * filled}[/{C_PRIMARY}][{C_DEEP}]{' ' * empty}[/{C_DEEP}]"
            pct = int(progress * 100)
            pulse_color = C_PRIMARY if int(now * 3.5) % 2 == 0 else C_SOFT
            title_line = f"[bold {C_PRIMARY}]W I N F I C T I O[/bold {C_PRIMARY}]  [{C_SOFT}]By Colabichas[/{C_SOFT}]"

            if progress < 1.0:
                dots = "." * (int(now * 3) % 4)
                status_line = f"[{C_SOFT}]{t('loading_data')}{dots:<3}[/{C_SOFT}]  [bold {C_PRIMARY}]{pct:3d}%[/bold {C_PRIMARY}]"
                bottom_line = f"[{C_CRIMSON}][[/][bold]{bar_str}[/bold][{C_CRIMSON}]][/]"
                while msvcrt.kbhit():
                    msvcrt.getch()
            else:
                if not buffer_flushed:
                    while msvcrt.kbhit():
                        msvcrt.getch()
                    buffer_flushed = True
                status_line = f"[bold {C_PRIMARY}]100% — READY[/bold {C_PRIMARY}]"
                bottom_line = (
                    f"[{C_CRIMSON}][[/][bold {C_PRIMARY}]{'=' * bar_width}[/bold {C_PRIMARY}][{C_CRIMSON}]][/]\n\n"
                    f"[bold {pulse_color}]{t('press_space')}[/bold {pulse_color}]"
                )

            content = Table.grid(expand=True)
            content.add_column(justify="center")
            for row in ("", eye_art, "", title_line, "", status_line, bottom_line, ""):
                content.add_row(row)

            live.update(
                Panel(
                    Align.center(content, vertical="middle"),
                    border_style=C_PRIMARY, box=box.DOUBLE,
                    title=f"[bold {C_PRIMARY}]◆ {APP_NAME} ◆[/bold {C_PRIMARY}]",
                    subtitle=f"[{C_DIM}]CRIMSON EDITION[/{C_DIM}]",
                )
            )

            if progress >= 1.0 and msvcrt.kbhit():
                if msvcrt.getch() == b" ":
                    break
            time.sleep(0.035)


def worker_ask_password(app_name: str, expected_hash: str):
    """Изолированное алое окно ввода пароля (exit 0 = верно, exit 1 = отмена)."""
    import tkinter as tk

    result = [1]
    root = tk.Tk()
    root.title(t("pwd_title"))
    root.configure(bg="#140609")
    root.resizable(False, False)
    root.attributes("-topmost", True)

    w, h = 390, 210
    sw, sh = root.winfo_screenwidth(), root.winfo_screenheight()
    root.geometry(f"{w}x{h}+{(sw - w) // 2}+{(sh - h) // 2}")

    tk.Label(
        root, text=f"🔒 {t('pwd_title')}", bg="#140609", fg="#FF1E42", font=("Segoe UI", 12, "bold")
    ).pack(pady=(14, 4))

    tk.Label(
        root, text=t("pwd_prompt").format(name=app_name), bg="#140609", fg="#FFF0F3",
        font=("Segoe UI", 9), justify="center",
    ).pack(pady=(2, 10))

    pwd_var = tk.StringVar()
    entry = tk.Entry(
        root, textvariable=pwd_var, show="*", bg="#2A0C14", fg="#FFF0F3",
        insertbackground="#FF1E42", font=("Segoe UI", 11), relief="flat", justify="center",
    )
    entry.pack(fill="x", padx=36, ipady=6)

    err_lbl = tk.Label(root, text="", bg="#140609", fg="#FF4D6D", font=("Segoe UI", 9, "bold"))
    err_lbl.pack(pady=(6, 4))

    def verify(_=None):
        pwd = pwd_var.get()
        if hashlib.sha256(pwd.encode("utf-8")).hexdigest() == expected_hash:
            result[0] = 0
            root.destroy()
        else:
            winsound.MessageBeep(winsound.MB_ICONHAND)
            err_lbl.config(text=t("pwd_wrong"))
            pwd_var.set("")
            entry.focus_force()

    def cancel(_=None):
        result[0] = 1
        root.destroy()

    btns = tk.Frame(root, bg="#140609")
    btns.pack(pady=(4, 10))
    tk.Button(
        btns, text="Unlock", bg="#FF1E42", fg="#FFFFFF", activebackground="#DC143C",
        font=("Segoe UI", 9, "bold"), relief="flat", width=12, pady=4, command=verify,
    ).pack(side="left", padx=6)
    tk.Button(
        btns, text="Cancel", bg="#361019", fg="#FFF0F3", activebackground="#4A1522",
        font=("Segoe UI", 9), relief="flat", width=12, pady=4, command=cancel,
    ).pack(side="left", padx=6)

    root.protocol("WM_DELETE_WINDOW", cancel)
    root.bind("<Return>", verify)
    root.bind("<Escape>", cancel)
    root.after(60, lambda: (root.lift(), root.focus_force(), entry.focus_force()))
    root.mainloop()
    sys.exit(result[0])


def _log_guard(msg: str):
    try:
        ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(GUARD_LOG_FILE, "a", encoding="utf-8") as f:
            f.write(f"[{ts}] {msg}\n")
    except Exception:
        pass


def worker_app_guard():
    """
    Независимый фоновый страж приложений (v3):
    - Работает через pythonw.exe даже после закрытия WinFictio / CMD.
    - Вызывает изолированный диалог --ask-pwd (никогда не зависает после 1-го раза).
    - Разблокирует все процессы приложения до его полного закрытия (> 1.5 сек).
    """
    unlocked_apps = {}   # app_key -> last_seen_ts
    LOCK_GRACE_SECONDS = 1.5
    script_path = os.path.abspath(__file__)
    pyw = get_pythonw()

    _log_guard(f"App Guard v3 started (PID {os.getpid()})")

    while True:
        try:
            rules = load_json(BLOCKED_APPS_FILE, [])
            if not rules:
                unlocked_apps.clear()
                time.sleep(1.5)
                continue

            now = time.time()
            rules_by_path, rules_by_name = {}, {}
            for r in rules:
                norm = Path(r["path"]).resolve().as_posix().lower()
                name = Path(r["path"]).name.lower()
                rules_by_path[norm] = (norm, r)
                rules_by_name[name] = (norm, r)

            matched_by_key = {}
            for proc in psutil.process_iter(["pid", "name", "exe"]):
                try:
                    if proc.info["pid"] == os.getpid():
                        continue
                    exe = proc.info.get("exe") or ""
                    pname = (proc.info.get("name") or "").lower()
                    hit = rules_by_path.get(Path(exe).resolve().as_posix().lower()) if exe else None
                    if hit is None:
                        hit = rules_by_name.get(pname)
                    if hit:
                        app_key, rule = hit
                        matched_by_key.setdefault(app_key, (rule, []))[1].append(proc)
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    continue

            # Если все процессы приложения закрыты > 1.5 сек — снова ставим замок!
            for app_key in list(unlocked_apps.keys()):
                if app_key in matched_by_key:
                    unlocked_apps[app_key] = now
                elif now - unlocked_apps[app_key] > LOCK_GRACE_SECONDS:
                    del unlocked_apps[app_key]
                    _log_guard(f"Re-locked app after exit: {app_key}")

            for app_key, (rule, procs) in matched_by_key.items():
                if app_key in unlocked_apps:
                    continue

                if rule["mode"] == "block":
                    for p in procs:
                        try:
                            p.terminate()
                        except (psutil.NoSuchProcess, psutil.AccessDenied):
                            pass
                    winsound.MessageBeep(winsound.MB_ICONHAND)
                elif rule["mode"] == "password":
                    app_name = Path(rule["path"]).name
                    suspended = []
                    for p in procs:
                        try:
                            p.suspend()
                            suspended.append(p)
                        except (psutil.NoSuchProcess, psutil.AccessDenied):
                            pass

                    # Запускаем изолированный диалог пароля
                    cmd = [pyw, script_path, "--ask-pwd", app_name, rule["password_hash"]]
                    if getattr(sys, "frozen", False):
                        cmd = [sys.executable, "--ask-pwd", app_name, rule["password_hash"]]
                    dlg = subprocess.run(cmd, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))

                    # Собираем актуальный список всех процессов этого приложения
                    all_target = list(suspended)
                    seen_pids = {p.pid for p in all_target}
                    for p in psutil.process_iter(["pid", "name", "exe"]):
                        try:
                            if p.pid in seen_pids:
                                continue
                            exe = p.info.get("exe") or ""
                            pname = (p.info.get("name") or "").lower()
                            if (exe and Path(exe).resolve().as_posix().lower() == app_key) or (pname == app_name.lower()):
                                all_target.append(p)
                        except (psutil.NoSuchProcess, psutil.AccessDenied):
                            continue

                    if dlg.returncode == 0:
                        unlocked_apps[app_key] = time.time()
                        _log_guard(f"Unlocked app: {app_name}")
                        for p in all_target:
                            try:
                                p.resume()
                            except (psutil.NoSuchProcess, psutil.AccessDenied):
                                pass
                    else:
                        _log_guard(f"Blocked app (wrong/cancelled pwd): {app_name}")
                        for p in all_target:
                            try:
                                p.terminate()
                            except (psutil.NoSuchProcess, psutil.AccessDenied):
                                pass

            time.sleep(0.35)
        except Exception as exc:
            _log_guard(f"Loop error: {exc}")
            time.sleep(1.0)


def get_guard_pid() -> int | None:
    for p in psutil.process_iter(["pid", "cmdline"]):
        try:
            cmd = p.info.get("cmdline") or []
            if "--app-guard-v3" in cmd:
                return p.info["pid"]
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
    return None


def ensure_app_guard_running(force_restart: bool = False):
    """Запускает независимый фоновый страж v3 через pythonw.exe (переживает закрытие CMD)."""
    for p in psutil.process_iter(["pid", "cmdline"]):
        try:
            cmd = p.info.get("cmdline") or []
            if any(flag in cmd for flag in ("--app-guard", "--app-guard-v2")) or (force_restart and "--app-guard-v3" in cmd):
                p.terminate()
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    if not force_restart and get_guard_pid() is not None:
        return

    pyw = get_pythonw()
    cmd = [sys.executable, "--app-guard-v3"] if getattr(sys, "frozen", False) else [pyw, os.path.abspath(__file__), "--app-guard-v3"]
    flags = (
        getattr(subprocess, "CREATE_NO_WINDOW", 0)
        | getattr(subprocess, "DETACHED_PROCESS", 0)
        | getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0)
    )
    subprocess.Popen(
        cmd,
        cwd=str(Path.cwd()),
        stdin=subprocess.DEVNULL,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        close_fds=True,
        creationflags=flags,
    )


def is_guard_autostart_enabled() -> bool:
    try:
        key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Run", 0, winreg.KEY_READ)
        winreg.QueryValueEx(key, "WinFictioAppGuard")
        winreg.CloseKey(key)
        return True
    except Exception:
        return False


def set_guard_autostart(enable: bool):
    key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Run", 0, winreg.KEY_SET_VALUE)
    try:
        if enable:
            pyw = get_pythonw()
            if getattr(sys, "frozen", False):
                val = f'"{sys.executable}" --app-guard-v3'
            else:
                val = f'"{pyw}" "{os.path.abspath(__file__)}" --app-guard-v3'
            winreg.SetValueEx(key, "WinFictioAppGuard", 0, winreg.REG_SZ, val)
        else:
            try:
                winreg.DeleteValue(key, "WinFictioAppGuard")
            except FileNotFoundError:
                pass
    finally:
        winreg.CloseKey(key)


def worker_fake_error(payload_json: str):
    import tkinter as tk
    data = json.loads(payload_json)
    if float(data.get("wait_seconds", 0)) > 0:
        time.sleep(float(data["wait_seconds"]))

    title, text, buttons, count = data["title"], data["text"], data["buttons"], int(data["count"])
    root = tk.Tk()
    root.withdraw()
    open_windows = [count]

    def close_one(win):
        win.destroy()
        open_windows[0] -= 1
        if open_windows[0] <= 0:
            root.destroy()

    for i in range(count):
        winsound.MessageBeep(winsound.MB_ICONHAND)
        win = tk.Toplevel(root)
        win.title(title)
        win.resizable(False, False)
        win.attributes("-topmost", True)
        win.configure(bg="#F0F0F0")
        win.geometry(f"+{320 + (i % 10) * 32}+{220 + (i % 10) * 32}")
        win.protocol("WM_DELETE_WINDOW", lambda w=win: close_one(w))

        top_frame = tk.Frame(win, bg="#FFFFFF", padx=20, pady=20)
        top_frame.pack(fill="both", expand=True)
        icon = tk.Canvas(top_frame, width=38, height=38, bg="#FFFFFF", highlightthickness=0)
        icon.create_oval(3, 3, 35, 35, fill="#D92626", outline="#A81818", width=2)
        icon.create_line(12, 12, 26, 26, fill="#FFFFFF", width=3)
        icon.create_line(26, 12, 12, 26, fill="#FFFFFF", width=3)
        icon.pack(side="left", padx=(0, 16), anchor="n")

        tk.Label(top_frame, text=text, bg="#FFFFFF", fg="#111111", font=("Segoe UI", 10), justify="left", wraplength=360).pack(side="left", anchor="w")
        btn_frame = tk.Frame(win, bg="#F0F0F0", padx=14, pady=10)
        btn_frame.pack(fill="x")
        for btn_text in reversed(buttons):
            tk.Button(
                btn_frame, text=btn_text, width=max(10, len(btn_text) + 2), font=("Segoe UI", 9),
                relief="groove", bg="#E1E1E1", command=lambda w=win: close_one(w),
            ).pack(side="right", padx=5)
    root.mainloop()


def worker_process_logger(proc_name: str):
    os.system("chcp 65001 >nul")
    os.system(f"title WinFictio Logger — {proc_name}")
    log_console = Console()
    stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    log_file = LOGS_DIR / f"log_{re.sub(r'[^a-zA-Z0-9._-]', '_', proc_name)}_{stamp}.txt"

    def write_log(tag: str, message: str, style: str = C_TEXT):
        ts = datetime.datetime.now().strftime("%H:%M:%S")
        log_console.print(f"[{C_DIM}]{ts}[/{C_DIM}] [{style}][{tag}][/{style}] {message}")
        with open(log_file, "a", encoding="utf-8") as f:
            f.write(f"[{ts}] [{tag}] {message}\n")

    user32 = ctypes.windll.user32

    def get_windows_for_pids(pids: set):
        titles = []
        @ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)
        def enum_cb(hwnd, _):
            if user32.IsWindowVisible(hwnd):
                pid = ctypes.c_ulong()
                user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
                if pid.value in pids:
                    length = user32.GetWindowTextLengthW(hwnd)
                    if length > 0:
                        buf = ctypes.create_unicode_buffer(length + 1)
                        user32.GetWindowTextW(hwnd, buf, length + 1)
                        titles.append((pid.value, buf.value))
            return True
        user32.EnumWindows(enum_cb, 0)
        return titles

    log_console.print(Panel.fit(f"[bold {C_PRIMARY}]WinFictio Process Logger[/bold {C_PRIMARY}]\nTarget: [{C_SOFT}]{proc_name}[/{C_SOFT}]\nLog: {log_file}", border_style=C_PRIMARY))
    seen_windows, seen_files, seen_conns, seen_children = set(), set(), set(), set()
    target_lower = proc_name.lower()

    try:
        while True:
            matched = [p for p in psutil.process_iter(["pid", "name"]) if (p.info["name"] or "").lower() in (target_lower, f"{target_lower}.exe")]
            if not matched:
                write_log("WARN", f"Process '{proc_name}' exited or inaccessible...", f"bold {C_PRIMARY}")
                time.sleep(2)
                continue
            pids = {p.pid for p in matched}
            cur_w = set(get_windows_for_pids(pids))
            for pid, title in cur_w - seen_windows:
                write_log("WINDOW+", f"PID {pid} -> «{title}»", C_SOFT)
            for pid, title in seen_windows - cur_w:
                write_log("WINDOW-", f"PID {pid} -> Closed: «{title}»", C_DIM)
            seen_windows = cur_w

            cur_f, cur_c, cur_ch = set(), set(), set()
            cpu, ram = 0.0, 0.0
            for p in matched:
                try:
                    cpu += p.cpu_percent(interval=None)
                    ram += p.memory_info().rss / (1024 * 1024)
                    for f in p.open_files():
                        cur_f.add((p.pid, f.path))
                    for c in p.net_connections(kind="inet"):
                        cur_c.add((p.pid, c.status, f"{c.raddr.ip}:{c.raddr.port}" if c.raddr else "LISTEN"))
                    for ch in p.children():
                        cur_ch.add((ch.pid, ch.name()))
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    pass

            for pid, fp in cur_f - seen_files:
                write_log("FILE", f"PID {pid}: {fp}", "#FFB3C1")
            for pid, st, ra in cur_c - seen_conns:
                write_log("NET", f"PID {pid} [{st}] -> {ra}", C_PRIMARY)
            for cpid, cname in cur_ch - seen_children:
                write_log("CHILD", f"Spawned: {cname} (PID {cpid})", "bold white")
            seen_files, seen_conns, seen_children = cur_f, cur_c, cur_ch
            write_log("STAT", f"Count: {len(matched)} | CPU: {cpu:.1f}% | RAM: {ram:.1f} MB", C_CRIMSON)
            time.sleep(1.5)
    except KeyboardInterrupt:
        input("\nPress Enter to close...")


def worker_pin_media(file_path: str):
    import tkinter as tk
    from PIL import Image, ImageTk

    ext = Path(file_path).suffix.lower()
    is_video = ext in {".mp4", ".avi", ".mov", ".mkv", ".webm", ".wmv"}
    root = tk.Tk()
    root.overrideredirect(True)
    root.attributes("-topmost", True)
    root.configure(bg="black")

    state = {"w": 420, "h": 300, "x": 150, "y": 150, "anchored": False, "drag_mode": None,
             "start_x": 0, "start_y": 0, "orig_w": 420, "orig_h": 300, "orig_x": 150, "orig_y": 150,
             "img_pil": None, "tk_img": None, "cap": None}

    if is_video:
        import cv2
        cap = cv2.VideoCapture(file_path)
        if not cap.isOpened():
            root.destroy()
            return
        state["cap"] = cap
        vw, vh = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)) or 480, int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)) or 300
        sc = min(560 / vw, 420 / vh, 1.0)
        state["w"], state["h"] = max(120, int(vw * sc)), max(90, int(vh * sc))
    else:
        img = Image.open(file_path)
        state["img_pil"] = img
        sc = min(560 / img.width, 420 / img.height, 1.0)
        state["w"], state["h"] = max(80, int(img.width * sc)), max(80, int(img.height * sc))

    root.geometry(f"{state['w']}x{state['h']}+{state['x']}+{state['y']}")
    lbl = tk.Label(root, bg="black", bd=0, highlightthickness=0)
    lbl.pack(fill="both", expand=True)
    grip = tk.Label(root, text="◢", fg=C_PRIMARY, bg="black", cursor="size_nw_se", font=("Segoe UI", 9))
    grip.place(relx=1.0, rely=1.0, anchor="se")

    def render_image():
        if state["img_pil"] is not None:
            state["tk_img"] = ImageTk.PhotoImage(state["img_pil"].resize((max(40, state["w"]), max(40, state["h"])), Image.LANCZOS))
            lbl.config(image=state["tk_img"])

    def update_video():
        if state["cap"] is not None:
            import cv2
            ret, frame = state["cap"].read()
            if not ret:
                state["cap"].set(cv2.CAP_PROP_POS_FRAMES, 0)
                ret, frame = state["cap"].read()
            if ret:
                frame = cv2.resize(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB), (max(40, state["w"]), max(40, state["h"])))
                state["tk_img"] = ImageTk.PhotoImage(Image.fromarray(frame))
                lbl.config(image=state["tk_img"])
            root.after(33, update_video)

    def get_hwnd():
        return ctypes.windll.user32.GetParent(root.winfo_id()) or root.winfo_id()

    def set_anchor(enable: bool):
        hwnd = get_hwnd()
        st = ctypes.windll.user32.GetWindowLongW(hwnd, -20)
        if enable:
            ctypes.windll.user32.SetWindowLongW(hwnd, -20, st | 0x00080000 | 0x00000020)
            ctypes.windll.user32.SetLayeredWindowAttributes(hwnd, 0, 255, 2)
            grip.place_forget()
            state["anchored"] = True
        else:
            ctypes.windll.user32.SetWindowLongW(hwnd, -20, st & ~0x00000020)
            grip.place(relx=1.0, rely=1.0, anchor="se")
            state["anchored"] = False

    def set_layer(front: bool):
        root.attributes("-topmost", front)
        if not front:
            ctypes.windll.user32.SetWindowPos(get_hwnd(), 1, 0, 0, 0, 0, 0x0001 | 0x0002 | 0x0010)

    last_hk = [0.0]

    def poll_hotkey():
        u32 = ctypes.windll.user32
        if (u32.GetAsyncKeyState(0x11) & 0x8000) and (u32.GetAsyncKeyState(0x10) & 0x8000) and (u32.GetAsyncKeyState(0x41) & 0x8000):
            if time.time() - last_hk[0] > 0.6:
                last_hk[0] = time.time()
                set_anchor(not state["anchored"])
        root.after(100, poll_hotkey)

    def on_press(event, force_resize=False):
        if state["anchored"]:
            return
        state.update(start_x=event.x_root, start_y=event.y_root, orig_w=state["w"], orig_h=state["h"],
                     orig_x=root.winfo_x(), orig_y=root.winfo_y(),
                     drag_mode="resize" if (force_resize or (event.x >= state["w"] - 22 and event.y >= state["h"] - 22)) else "move")

    def on_motion(event):
        if state["anchored"] or not state["drag_mode"]:
            return
        dx, dy = event.x_root - state["start_x"], event.y_root - state["start_y"]
        if state["drag_mode"] == "move":
            root.geometry(f"{state['w']}x{state['h']}+{state['orig_x'] + dx}+{state['orig_y'] + dy}")
        else:
            state["w"], state["h"] = max(80, state["orig_w"] + dx), max(60, state["orig_h"] + dy)
            root.geometry(f"{state['w']}x{state['h']}+{state['orig_x']}+{state['orig_y']}")
            if not is_video:
                render_image()

    def on_wheel(event):
        if state["anchored"]:
            return
        f = 1.08 if event.delta > 0 else 0.92
        state["w"], state["h"] = max(80, int(state["w"] * f)), max(60, int(state["h"] * f))
        root.geometry(f"{state['w']}x{state['h']}+{root.winfo_x()}+{root.winfo_y()}")
        if not is_video:
            render_image()

    menu = tk.Menu(root, tearoff=0, bg="#1A090D", fg="#FFF0F3", activebackground="#DC143C")
    menu.add_command(label="⚓ Anchor / Lock [Ctrl+Shift+A]", command=lambda: set_anchor(True))
    menu.add_separator()
    menu.add_command(label="⬆️ Foreground", command=lambda: set_layer(True))
    menu.add_command(label="⬇️ Background", command=lambda: set_layer(False))
    menu.add_separator()
    menu.add_command(label="❌ Close", command=root.destroy)

    lbl.bind("<ButtonPress-1>", lambda e: on_press(e, False))
    lbl.bind("<B1-Motion>", on_motion)
    lbl.bind("<ButtonRelease-1>", lambda _: state.update(drag_mode=None))
    lbl.bind("<MouseWheel>", on_wheel)
    lbl.bind("<Button-3>", lambda e: None if state["anchored"] else menu.tk_popup(e.x_root, e.y_root))
    grip.bind("<ButtonPress-1>", lambda e: on_press(e, True))
    grip.bind("<B1-Motion>", on_motion)
    grip.bind("<ButtonRelease-1>", lambda _: state.update(drag_mode=None))

    update_video() if is_video else render_image()
    root.after(150, poll_hotkey)
    root.mainloop()
    if state["cap"] is not None:
        state["cap"].release()


# ==============================================================================
# ФУНКЦИИ 1–20 (СУЩЕСТВУЮЩИЕ + УЛУЧШЕННЫЙ APP BLOCKER)
# ==============================================================================
def feature_fake_errors():
    crimson_header(f"1. {t('m1')}")
    title = Prompt.ask("Window title", default="Windows Critical Error")
    text = Prompt.ask("Error message", default="Fatal memory exception at 0x00007FF8.")
    btn_count = max(1, min(5, int(Prompt.ask("Number of buttons (1-5)", default="2"))))
    buttons = [Prompt.ask(f"Button #{i+1} text", default="OK" if i == 0 else "Cancel") for i in range(btn_count)]
    win_count = max(1, int(Prompt.ask("Number of windows", default="1")))
    when = Prompt.ask("Time to trigger (HH:MM or HH:MM:SS, or 0 for now)", default="0").strip()

    wait_seconds = 0.0
    if when != "0":
        now = datetime.datetime.now()
        fmt = "%H:%M:%S" if len(when.split(":")) == 3 else "%H:%M"
        try:
            target = datetime.datetime.combine(now.date(), datetime.datetime.strptime(when, fmt).time())
            if target <= now:
                target += datetime.timedelta(days=1)
            wait_seconds = (target - now).total_seconds()
        except ValueError:
            pass

    payload = json.dumps({"title": title, "text": text, "buttons": buttons, "count": win_count, "wait_seconds": wait_seconds}, ensure_ascii=False)
    subprocess.Popen([get_pythonw(), os.path.abspath(__file__), "--fake-error", payload], creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    console.print(f"[bold {C_PRIMARY}]✓ {t('done')}[/bold {C_PRIMARY}]")
    pause()


def feature_shutdown():
    crimson_header(f"2. {t('m2')}")
    if Confirm.ask(f"[bold {C_PRIMARY}]Are you sure you want to shut down this PC right now?[/bold {C_PRIMARY}]", default=False):
        os.system("shutdown /s /t 0")
    else:
        console.print(f"[{C_SOFT}]{t('cancelled')}[/{C_SOFT}]")
        pause()


def feature_download_html():
    crimson_header(f"3. {t('m3')}")
    url = Prompt.ask("Enter URL").strip()
    if not url:
        return
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
    try:
        with console.status(f"[{C_SOFT}]Downloading HTML...[/{C_SOFT}]", spinner="dots12", spinner_style=f"bold {C_PRIMARY}"):
            resp = requests.get(url, headers={"User-Agent": "Mozilla/5.0 WinFictio/3.0"}, timeout=15)
            resp.raise_for_status()
            resp.encoding = resp.apparent_encoding or "utf-8"
            clean_name = re.sub(r"[^a-zA-Z0-9._-]", "_", re.sub(r"https?://", "", url))[:50]
            out_file = DATA_DIR / f"{clean_name}_{datetime.datetime.now().strftime('%H%M%S')}.html"
            out_file.write_text(resp.text, encoding="utf-8", errors="ignore")
        console.print(f"[bold {C_PRIMARY}]✓ Saved:[/bold {C_PRIMARY}] {out_file}")
        os.startfile(str(DATA_DIR))
    except Exception as e:
        console.print(f"[bold {C_PRIMARY}]✗ {t('error')}:[/bold {C_PRIMARY}] {e}")
    pause()


def feature_process_logger():
    crimson_header(f"4. {t('m4')}")
    proc_name = Prompt.ask(t("proc_ask")).strip()
    if not proc_name:
        return
    tl = proc_name.lower()
    if not any((p.info["name"] or "").lower() in (tl, f"{tl}.exe") for p in psutil.process_iter(["name"])):
        console.print(f"[bold {C_PRIMARY}]✗ {t('proc_not_found')}[/bold {C_PRIMARY}]")
        pause()
        return
    subprocess.Popen([sys.executable, os.path.abspath(__file__), "--logger", proc_name], creationflags=subprocess.CREATE_NEW_CONSOLE)
    console.print(f"[bold {C_PRIMARY}]✓ {t('done')}[/bold {C_PRIMARY}]")
    pause()


def feature_pin_media():
    import tkinter as tk
    from tkinter import filedialog
    crimson_header(f"5. {t('m5')}")
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)
    path = filedialog.askopenfilename(title="WinFictio — Select Photo or Video", filetypes=[("Media", "*.png *.jpg *.jpeg *.bmp *.gif *.webp *.mp4 *.avi *.mov *.mkv *.webm"), ("All", "*.*")])
    root.destroy()
    if not path:
        pause()
        return
    subprocess.Popen([get_pythonw(), os.path.abspath(__file__), "--pin-media", path], creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    console.print(Panel("• LMB: Move | ◢ or Wheel: Resize | RMB: Menu | Ctrl+Shift+A: Toggle Anchor", title="Overlay Controls", border_style=C_PRIMARY))
    pause()


def normalize_domain(raw: str) -> str:
    d = re.sub(r"^https?://", "", raw.strip().lower()).split("/")[0].split("?")[0].split(":")[0]
    return d[4:] if d.startswith("www.") else d


def apply_hosts_block(domains: list):
    content = re.sub(re.compile(rf"{re.escape(HOSTS_START)}.*?{re.escape(HOSTS_END)}\n?", re.S), "", HOSTS_PATH.read_text(encoding="utf-8", errors="ignore")).rstrip()
    if domains:
        lines = [HOSTS_START]
        for dom in domains:
            for pref in ("", "www.", "m.", "mobile.", "api.", "app.", "cdn.", "static.", "auth.", "login."):
                lines.append(f"0.0.0.0 {pref}{dom}")
                lines.append(f"::1 {pref}{dom}")
        lines.append(HOSTS_END)
        content = content + "\n\n" + "\n".join(lines) + "\n"
    else:
        content += "\n"
    HOSTS_PATH.write_text(content, encoding="utf-8")
    run_cmd("ipconfig /flushdns")


def feature_site_blocker():
    import tkinter as tk
    from tkinter import messagebox
    crimson_header(f"6. {t('m6')}")
    if not is_admin():
        console.print(f"[bold {C_PRIMARY}]✗ {t('need_admin')}[/bold {C_PRIMARY}]")
        pause()
        return

    root = tk.Tk()
    root.title(f"WinFictio — {t('m6')}")
    root.geometry("760x460")
    root.configure(bg="#140609")

    left_f = tk.Frame(root, bg="#210A10", padx=12, pady=12)
    left_f.pack(side="left", fill="both", expand=True, padx=(12, 6), pady=12)
    right_f = tk.Frame(root, bg="#210A10", padx=16, pady=16, width=280)
    right_f.pack(side="right", fill="y", padx=(6, 12), pady=12)
    right_f.pack_propagate(False)

    tk.Label(left_f, text="Blocked Websites", bg="#210A10", fg="#FFF0F3", font=("Segoe UI", 12, "bold")).pack(anchor="w", pady=(0, 10))
    canvas = tk.Canvas(left_f, bg="#140609", highlightthickness=0)
    sb = tk.Scrollbar(left_f, orient="vertical", command=canvas.yview)
    cont = tk.Frame(canvas, bg="#140609")
    cont.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
    canvas.create_window((0, 0), window=cont, anchor="nw")
    canvas.configure(yscrollcommand=sb.set)
    canvas.pack(side="left", fill="both", expand=True)
    sb.pack(side="right", fill="y")

    def refresh():
        for w in cont.winfo_children():
            w.destroy()
        sites = load_json(BLOCKED_SITES_FILE, [])
        if not sites:
            tk.Label(cont, text="Empty list", bg="#140609", fg="#8E5A65", font=("Segoe UI", 10)).pack(pady=20, padx=10)
            return
        for dom in sites:
            row = tk.Frame(cont, bg="#361019", padx=10, pady=6)
            row.pack(fill="x", pady=4, padx=4)
            tk.Label(row, text=dom, bg="#361019", fg="#FFF0F3", font=("Segoe UI", 10, "bold"), width=24, anchor="w").pack(side="left")
            tk.Button(row, text="Unblock", bg="#2ECC71", fg="#092913", font=("Segoe UI", 9, "bold"), relief="flat", padx=10, command=lambda d=dom: unblock(d)).pack(side="right")

    def unblock(dom):
        sites = [s for s in load_json(BLOCKED_SITES_FILE, []) if s != dom]
        save_json(BLOCKED_SITES_FILE, sites)
        try:
            apply_hosts_block(sites)
            run_cmd(f'netsh advfirewall firewall delete rule name="WinFictio_SiteBlock_{dom}"')
        except Exception as e:
            messagebox.showerror("Error", str(e))
        refresh()

    def block():
        dom = normalize_domain(entry.get())
        if not dom or "." not in dom:
            return
        sites = load_json(BLOCKED_SITES_FILE, [])
        if dom not in sites:
            sites.append(dom)
            save_json(BLOCKED_SITES_FILE, sites)
            try:
                ips = {info[4][0] for info in socket.getaddrinfo(dom, None)}
                if ips:
                    rn = f"WinFictio_SiteBlock_{dom}"
                    run_cmd(f'netsh advfirewall firewall delete rule name="{rn}"')
                    run_cmd(f'netsh advfirewall firewall add rule name="{rn}" dir=out action=block remoteip={",".join(ips)} enable=yes')
            except Exception:
                pass
            apply_hosts_block(sites)
        entry.delete(0, tk.END)
        refresh()

    tk.Label(right_f, text="Block Website", bg="#210A10", fg="#FF8FA3", font=("Segoe UI", 12, "bold")).pack(anchor="w", pady=(0, 12))
    entry = tk.Entry(right_f, bg="#361019", fg="#FFF0F3", insertbackground="#FF1E42", font=("Segoe UI", 10), relief="flat")
    entry.pack(fill="x", pady=(6, 14), ipady=6)
    tk.Button(right_f, text="OK — Block Locally", bg="#FF1E42", fg="#FFFFFF", font=("Segoe UI", 10, "bold"), relief="flat", pady=8, command=block).pack(fill="x")
    refresh()
    root.mainloop()


def feature_change_cursor():
    import tkinter as tk
    from tkinter import filedialog, messagebox
    crimson_header(f"7. {t('m7')}")
    SLOTS = [("Arrow", "Normal Select"), ("Hand", "Link Select"), ("IBeam", "Text Select"), ("Wait", "Busy"), ("AppStarting", "Working")]
    root = tk.Tk()
    root.title(f"WinFictio — {t('m7')}")
    root.geometry("560x380")
    root.configure(bg="#140609")
    tk.Label(root, text="Windows Cursor Changer", bg="#140609", fg="#FF8FA3", font=("Segoe UI", 13, "bold")).pack(pady=(14, 10))

    def set_cur(reg_name, lbl):
        path = filedialog.askopenfilename(filetypes=[("Cursor", "*.cur *.ani"), ("All", "*.*")])
        if not path:
            return
        try:
            k = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Control Panel\Cursors", 0, winreg.KEY_SET_VALUE)
            winreg.SetValueEx(k, reg_name, 0, winreg.REG_EXPAND_SZ, path)
            winreg.CloseKey(k)
            ctypes.windll.user32.SystemParametersInfoW(0x0057, 0, None, 0x03)
            lbl.config(text=Path(path).name, fg="#FF8FA3")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def reset_cur():
        k = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Control Panel\Cursors", 0, winreg.KEY_SET_VALUE)
        for rn, _ in SLOTS:
            winreg.SetValueEx(k, rn, 0, winreg.REG_EXPAND_SZ, "")
        winreg.CloseKey(k)
        ctypes.windll.user32.SystemParametersInfoW(0x0057, 0, None, 0x03)
        messagebox.showinfo("WinFictio", "Cursors reset!")

    cont = tk.Frame(root, bg="#140609", padx=18)
    cont.pack(fill="both", expand=True)
    for rn, desc in SLOTS:
        row = tk.Frame(cont, bg="#210A10", padx=10, pady=6)
        row.pack(fill="x", pady=4)
        tk.Label(row, text=desc, bg="#210A10", fg="#FFF0F3", width=18, anchor="w").pack(side="left")
        st = tk.Label(row, text="Default", bg="#210A10", fg="#8E5A65")
        st.pack(side="left", padx=8)
        tk.Button(row, text="Select .cur/.ani", bg="#FF1E42", fg="#FFFFFF", relief="flat", font=("Segoe UI", 9, "bold"), command=lambda r=rn, l=st: set_cur(r, l)).pack(side="right")

    bot = tk.Frame(root, bg="#140609", pady=12)
    bot.pack(fill="x", padx=18)
    tk.Button(bot, text="System Pointers", bg="#361019", fg="#FFF0F3", relief="flat", padx=12, pady=6, command=lambda: subprocess.Popen("control main.cpl,,1", shell=True)).pack(side="left")
    tk.Button(bot, text="Reset Defaults", bg="#8B0020", fg="#FFFFFF", relief="flat", padx=12, pady=6, command=reset_cur).pack(side="right")
    root.mainloop()


def feature_change_date():
    crimson_header(f"8. {t('m8')}")
    if not is_admin():
        console.print(f"[bold {C_PRIMARY}]✗ {t('need_admin')}[/bold {C_PRIMARY}]")
        pause()
        return
    date_str = Prompt.ask("Enter new date (DD.MM.YYYY, e.g. 12.12.2012)").strip()
    try:
        dt = datetime.datetime.strptime(date_str, "%d.%m.%Y")
        now = datetime.datetime.now()
        run_ps(f"Set-Date -Date (Get-Date -Year {dt.year} -Month {dt.month} -Day {dt.day} -Hour {now.hour} -Minute {now.minute} -Second {now.second})")
        console.print(f"[bold {C_PRIMARY}]✓ Date changed to {date_str}![/bold {C_PRIMARY}]")
    except Exception as e:
        console.print(f"[bold {C_PRIMARY}]✗ {e}[/bold {C_PRIMARY}]")
    pause()


def feature_reset_date():
    crimson_header(f"9. {t('m9')}")
    if not is_admin():
        console.print(f"[bold {C_PRIMARY}]✗ {t('need_admin')}[/bold {C_PRIMARY}]")
        pause()
        return
    synced = False
    with console.status(f"[{C_SOFT}]Synchronizing time...[/{C_SOFT}]", spinner="dots12", spinner_style=f"bold {C_PRIMARY}"):
        for url in ("http://example.com", "http://neverssl.com", "http://google.com"):
            try:
                with urllib.request.urlopen(urllib.request.Request(url, method="HEAD"), timeout=6) as resp:
                    hdr = resp.headers.get("Date")
                    if hdr:
                        dt = parsedate_to_datetime(hdr).astimezone()
                        run_ps(f"Set-Date -Date (Get-Date -Year {dt.year} -Month {dt.month} -Day {dt.day} -Hour {dt.hour} -Minute {dt.minute} -Second {dt.second})")
                        synced = dt.strftime("%d.%m.%Y %H:%M:%S")
                        break
            except Exception:
                continue
        run_cmd("net start w32time")
        run_cmd("w32tm /resync /force")
    console.print(f"[bold {C_PRIMARY}]✓ Restored: {synced or 'w32tm synced'}[/bold {C_PRIMARY}]")
    pause()


def feature_app_blocker():
    import tkinter as tk
    from tkinter import filedialog, messagebox

    crimson_header(f"10. {t('m10')}")
    root = tk.Tk()
    root.title(f"WinFictio — {t('m10')}")
    root.geometry("840x520")
    root.configure(bg="#140609")

    left_f = tk.Frame(root, bg="#210A10", padx=12, pady=12)
    left_f.pack(side="left", fill="both", expand=True, padx=(12, 6), pady=12)
    right_f = tk.Frame(root, bg="#210A10", padx=16, pady=16, width=320)
    right_f.pack(side="right", fill="y", padx=(6, 12), pady=12)
    right_f.pack_propagate(False)

    tk.Label(left_f, text="Protected / Blocked Apps", bg="#210A10", fg="#FFF0F3", font=("Segoe UI", 12, "bold")).pack(anchor="w", pady=(0, 8))

    status_var = tk.StringVar()
    status_lbl = tk.Label(left_f, textvariable=status_var, bg="#210A10", fg="#2ECC71", font=("Segoe UI", 9, "bold"))
    status_lbl.pack(anchor="w", pady=(0, 8))

    canvas = tk.Canvas(left_f, bg="#140609", highlightthickness=0)
    sb = tk.Scrollbar(left_f, orient="vertical", command=canvas.yview)
    cont = tk.Frame(canvas, bg="#140609")
    cont.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
    canvas.create_window((0, 0), window=cont, anchor="nw")
    canvas.configure(yscrollcommand=sb.set)
    canvas.pack(side="left", fill="both", expand=True)
    sb.pack(side="right", fill="y")

    selected_path = tk.StringVar()
    mode_var = tk.StringVar(value="password")
    autostart_var = tk.BooleanVar(value=is_guard_autostart_enabled())

    def update_guard_status():
        pid = get_guard_pid()
        if pid:
            status_var.set(f"● Background Guard v3: RUNNING (PID {pid}) — stays active when CMD closes")
            status_lbl.config(fg="#2ECC71")
        else:
            status_var.set("○ Background Guard v3: STOPPED")
            status_lbl.config(fg="#FF8FA3")

    def refresh():
        for w in cont.winfo_children():
            w.destroy()
        apps = load_json(BLOCKED_APPS_FILE, [])
        if not apps:
            tk.Label(cont, text="Empty list", bg="#140609", fg="#8E5A65", font=("Segoe UI", 10)).pack(pady=20, padx=10)
        else:
            for idx, item in enumerate(apps):
                row = tk.Frame(cont, bg="#361019", padx=10, pady=6)
                row.pack(fill="x", pady=4, padx=4)
                tag = "[PWD]" if item["mode"] == "password" else "[BLOCK]"
                tk.Label(row, text=tag, bg="#361019", fg="#FFB3C1" if item["mode"] == "password" else "#FF1E42", font=("Segoe UI", 9, "bold")).pack(side="left", padx=(0, 6))
                tk.Label(row, text=Path(item["path"]).name, bg="#361019", fg="#FFF0F3", font=("Segoe UI", 10), width=19, anchor="w").pack(side="left")
                tk.Button(row, text="Unblock", bg="#2ECC71", fg="#092913", font=("Segoe UI", 9, "bold"), relief="flat", padx=8, command=lambda i=idx: remove_app(i)).pack(side="right")
        update_guard_status()

    def remove_app(idx):
        apps = load_json(BLOCKED_APPS_FILE, [])
        if 0 <= idx < len(apps):
            apps.pop(idx)
            save_json(BLOCKED_APPS_FILE, apps)
            refresh()

    def browse_exe():
        path = filedialog.askopenfilename(title="Select .exe", filetypes=[("Applications", "*.exe"), ("All", "*.*")])
        if path:
            selected_path.set(path)

    def add_app():
        path = selected_path.get().strip()
        if not path or not Path(path).exists():
            messagebox.showwarning("WinFictio", "Select an existing .exe file first.")
            return
        mode = mode_var.get()
        pwd_hash = ""
        if mode == "password":
            pwd = pwd_entry.get()
            if not pwd:
                messagebox.showwarning("WinFictio", "Enter a password.")
                return
            pwd_hash = hashlib.sha256(pwd.encode("utf-8")).hexdigest()
        apps = [a for a in load_json(BLOCKED_APPS_FILE, []) if a["path"].lower() != path.lower()]
        apps.append({"path": path, "mode": mode, "password_hash": pwd_hash})
        save_json(BLOCKED_APPS_FILE, apps)
        ensure_app_guard_running()
        selected_path.set("")
        pwd_entry.delete(0, tk.END)
        root.after(300, refresh)

    def toggle_autostart():
        try:
            set_guard_autostart(autostart_var.get())
        except Exception as e:
            messagebox.showerror("Error", str(e))

    tk.Label(right_f, text="Add Application", bg="#210A10", fg="#FF8FA3", font=("Segoe UI", 12, "bold")).pack(anchor="w", pady=(0, 8))
    tk.Button(right_f, text="📂 Browse .exe", bg="#361019", fg="#FFF0F3", font=("Segoe UI", 9, "bold"), relief="flat", pady=6, command=browse_exe).pack(fill="x", pady=(0, 8))
    tk.Entry(right_f, textvariable=selected_path, bg="#361019", fg="#FFF0F3", font=("Segoe UI", 9), relief="flat", state="readonly", readonlybackground="#361019").pack(fill="x", ipady=5, pady=(0, 10))
    tk.Radiobutton(right_f, text="Block completely", variable=mode_var, value="block", bg="#210A10", fg="#FFF0F3", selectcolor="#361019", activebackground="#210A10").pack(anchor="w")
    tk.Radiobutton(right_f, text="Require password (Persistent)", variable=mode_var, value="password", bg="#210A10", fg="#FFF0F3", selectcolor="#361019", activebackground="#210A10").pack(anchor="w", pady=(4, 8))
    tk.Label(right_f, text="Password:", bg="#210A10", fg="#E6B8C2", font=("Segoe UI", 8)).pack(anchor="w")
    pwd_entry = tk.Entry(right_f, show="*", bg="#361019", fg="#FFF0F3", insertbackground="#FF1E42", font=("Segoe UI", 10), relief="flat")
    pwd_entry.pack(fill="x", ipady=5, pady=(4, 12))
    tk.Button(right_f, text="OK — Apply Protection", bg="#FF1E42", fg="#FFFFFF", font=("Segoe UI", 10, "bold"), relief="flat", pady=8, command=add_app).pack(fill="x")

    tk.Checkbutton(
        right_f, text="Autostart Guard with Windows", variable=autostart_var,
        bg="#210A10", fg="#FFF0F3", selectcolor="#361019", activebackground="#210A10",
        command=toggle_autostart,
    ).pack(anchor="w", pady=(14, 6))

    tk.Button(
        right_f, text="↻ Restart Background Guard", bg="#361019", fg="#FF8FA3",
        font=("Segoe UI", 9), relief="flat", pady=5,
        command=lambda: (ensure_app_guard_running(force_restart=True), root.after(400, update_guard_status)),
    ).pack(fill="x")

    refresh()
    root.mainloop()


def feature_system_specs():
    crimson_header(f"11. {t('m11')}")
    ps_query = r"""
    $os = Get-CimInstance Win32_OperatingSystem
    $cpu = Get-CimInstance Win32_Processor | Select-Object -First 1
    $mb = Get-CimInstance Win32_BaseBoard | Select-Object -First 1
    $bios = Get-CimInstance Win32_BIOS | Select-Object -First 1
    $gpus = @(Get-CimInstance Win32_VideoController | ForEach-Object { @{ Name=$_.Name; Driver=$_.DriverVersion; VRAM_GB=[math]::Round($_.AdapterRAM/1GB, 2) } })
    $rams = @(Get-CimInstance Win32_PhysicalMemory | ForEach-Object { @{ Manufacturer=$_.Manufacturer; Capacity_GB=[math]::Round($_.Capacity/1GB, 2); Speed=$_.Speed } })
    $disks = @(Get-CimInstance Win32_DiskDrive | ForEach-Object { @{ Model=$_.Model; Size_GB=[math]::Round($_.Size/1GB, 2); Interface=$_.InterfaceType } })
    @{ OS="$($os.Caption) ($($os.Version), Build $($os.BuildNumber))"; Arch=$os.OSArchitecture; CPU=$cpu.Name; CPU_Cores=$cpu.NumberOfCores; CPU_Threads=$cpu.NumberOfLogicalProcessors; CPU_MaxClock="$($cpu.MaxClockSpeed) MHz"; Motherboard="$($mb.Manufacturer) $($mb.Product)"; BIOS="$($bios.Manufacturer) $($bios.SMBIOSBIOSVersion)"; GPUs=$gpus; RAMs=$rams; Disks=$disks } | ConvertTo-Json -Depth 4
    """
    with console.status(f"[{C_SOFT}]Scanning hardware...[/{C_SOFT}]", spinner="dots12", spinner_style=f"bold {C_PRIMARY}"):
        try:
            info = json.loads(run_ps(ps_query))
        except Exception:
            info = {"OS": platform.platform(), "CPU": platform.processor(), "GPUs": [], "RAMs": [], "Disks": []}
        vm = psutil.virtual_memory()
        parts_html = "".join(f"<tr><td>{p.device}</td><td>{p.fstype}</td><td>{psutil.disk_usage(p.mountpoint).used/1e9:.1f} / {psutil.disk_usage(p.mountpoint).total/1e9:.1f} GB ({psutil.disk_usage(p.mountpoint).percent}%)</td></tr>" for p in psutil.disk_partitions() if os.path.exists(p.mountpoint))
        gpu_html = "".join(f"<li><b>{g.get('Name')}</b> — VRAM: {g.get('VRAM_GB')} GB | Driver: {g.get('Driver')}</li>" for g in info.get("GPUs", [])) or "<li>N/A</li>"
        ram_html = "".join(f"<li>{r.get('Manufacturer', 'RAM')} — <b>{r.get('Capacity_GB')} GB</b> @ {r.get('Speed')} MHz</li>" for r in info.get("RAMs", [])) or "<li>N/A</li>"
        disk_html = "".join(f"<li><b>{d.get('Model')}</b> — {d.get('Size_GB')} GB ({d.get('Interface')})</li>" for d in info.get("Disks", [])) or "<li>N/A</li>"
        net_html = "".join(f"<tr><td>{iface}</td><td>{', '.join(a.address for a in addrs if a.family == socket.AF_INET)}</td></tr>" for iface, addrs in psutil.net_if_addrs().items() if any(a.family == socket.AF_INET for a in addrs))
        out_path = DATA_DIR / "system_specs.html"
        out_path.write_text(f"""<!DOCTYPE html><html><head><meta charset="UTF-8"><title>WinFictio — Specs</title>
<style>body{{font-family:'Segoe UI',sans-serif;background:#120508;color:#fff0f3;padding:30px;margin:0}}.wrap{{max-width:960px;margin:0 auto}}h1{{color:#ff1e42;border-bottom:2px solid #4a1220;padding-bottom:10px}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(420px,1fr));gap:18px}}.card{{background:#1f090e;border:1px solid #4a1220;border-radius:12px;padding:18px}}.card h2{{margin-top:0;color:#ff8fa3;font-size:18px}}table{{width:100%;border-collapse:collapse}}td,th{{text-align:left;padding:6px 8px;border-bottom:1px solid #3b0e18;font-size:14px}}th{{color:#ff4d6d}}</style></head>
<body><div class="wrap"><h1>WinFictio — Full Hardware Report</h1><div class="grid">
<div class="card"><h2>System</h2><table><tr><th>OS</th><td>{info.get('OS')}</td></tr><tr><th>Board</th><td>{info.get('Motherboard')}</td></tr><tr><th>BIOS</th><td>{info.get('BIOS')}</td></tr></table></div>
<div class="card"><h2>CPU</h2><table><tr><th>Model</th><td>{info.get('CPU')}</td></tr><tr><th>Cores/Threads</th><td>{info.get('CPU_Cores')} / {info.get('CPU_Threads')}</td></tr><tr><th>Max Clock</th><td>{info.get('CPU_MaxClock')}</td></tr></table></div>
<div class="card"><h2>GPU</h2><ul>{gpu_html}</ul></div>
<div class="card"><h2>RAM ({vm.total/(1024**3):.2f} GB)</h2><ul>{ram_html}</ul></div>
<div class="card"><h2>Drives</h2><ul>{disk_html}</ul></div>
<div class="card"><h2>Partitions</h2><table><tr><th>Drive</th><th>FS</th><th>Used</th></tr>{parts_html}</table></div>
<div class="card" style="grid-column:1/-1"><h2>Network</h2><table><tr><th>Adapter</th><th>IPv4</th></tr>{net_html}</table></div>
</div></div></body></html>""", encoding="utf-8")
    console.print(f"[bold {C_PRIMARY}]✓ {out_path}[/bold {C_PRIMARY}]")
    webbrowser.open(out_path.resolve().as_uri())
    pause()


def _stream_keystream(key: bytes, salt: bytes, length: int) -> bytes:
    out, counter = bytearray(), 0
    while len(out) < length:
        out.extend(hashlib.sha256(key + salt + counter.to_bytes(4, "big")).digest())
        counter += 1
    return bytes(out[:length])


def feature_crypto(decrypt: bool = False):
    crimson_header(f"{'13. ' + t('m13') if decrypt else '12. ' + t('m12')}")
    console.print(f"[{C_SOFT}][1][/{C_SOFT}] PBKDF2 + HMAC  [{C_SOFT}][2][/{C_SOFT}] Base64  [{C_SOFT}][3][/{C_SOFT}] Caesar  [{C_SOFT}][4][/{C_SOFT}] XOR-HEX  [{C_SOFT}][5][/{C_SOFT}] ROT13")
    method = Prompt.ask("Method", choices=["1", "2", "3", "4", "5"], default="1")
    text = Prompt.ask("Ciphertext" if decrypt else "Plaintext")
    key = Prompt.ask("Key/Password") if method in ("1", "4") else (Prompt.ask("Shift", default="3") if method == "3" else "")
    try:
        if not decrypt:
            if method == "1":
                salt = secrets.token_bytes(16)
                dk = hashlib.pbkdf2_hmac("sha256", key.encode(), salt, 100_000, dklen=32)
                raw = text.encode()
                ct = bytes(a ^ b for a, b in zip(raw, _stream_keystream(dk, salt, len(raw))))
                res = base64.urlsafe_b64encode(salt + hmac.new(dk, salt + ct, hashlib.sha256).digest()[:16] + ct).decode()
            elif method == "2":
                res = base64.b64encode(text.encode()).decode()
            elif method == "3":
                res = "".join(chr((ord(c) + int(key)) % 0x110000) for c in text)
            elif method == "4":
                kb = (key or "winfictio").encode()
                res = bytes(b ^ kb[i % len(kb)] for i, b in enumerate(text.encode())).hex()
            else:
                res = codecs.encode(text, "rot_13")
        else:
            if method == "1":
                blob = base64.urlsafe_b64decode(text.encode())
                salt, tag, ct = blob[:16], blob[16:32], blob[32:]
                dk = hashlib.pbkdf2_hmac("sha256", key.encode(), salt, 100_000, dklen=32)
                if not hmac.compare_digest(tag, hmac.new(dk, salt + ct, hashlib.sha256).digest()[:16]):
                    raise ValueError("Wrong key or corrupted data!")
                res = bytes(a ^ b for a, b in zip(ct, _stream_keystream(dk, salt, len(ct)))).decode()
            elif method == "2":
                res = base64.b64decode(text.encode()).decode()
            elif method == "3":
                res = "".join(chr((ord(c) - int(key)) % 0x110000) for c in text)
            elif method == "4":
                kb = (key or "winfictio").encode()
                res = bytes(b ^ kb[i % len(kb)] for i, b in enumerate(bytes.fromhex(text))).decode()
            else:
                res = codecs.decode(text, "rot_13")
        console.print(Panel(f"[bold white]{res}[/bold white]", title="Result", border_style=C_PRIMARY))
    except Exception as e:
        console.print(f"[bold {C_PRIMARY}]✗ {e}[/bold {C_PRIMARY}]")
    pause()


def feature_remove_onedrive():
    crimson_header(f"14. {t('m14')}")
    if not is_admin():
        console.print(f"[bold {C_PRIMARY}]✗ {t('need_admin')}[/bold {C_PRIMARY}]")
        pause()
        return
    if not Confirm.ask("Uninstall OneDrive and clean up leftover folders?", default=False):
        return
    with console.status(f"[{C_SOFT}]Removing OneDrive...[/{C_SOFT}]", spinner="dots12", spinner_style=f"bold {C_PRIMARY}"):
        run_cmd("taskkill /f /im OneDrive.exe")
        for exe in (Path(os.environ.get("SystemRoot", r"C:\Windows")) / "System32" / "OneDriveSetup.exe", Path(os.environ.get("SystemRoot", r"C:\Windows")) / "SysWOW64" / "OneDriveSetup.exe"):
            if exe.exists():
                run_cmd(f'"{exe}" /uninstall')
        for f in (Path(os.environ.get("USERPROFILE", "")) / "OneDrive", Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft" / "OneDrive", Path(os.environ.get("PROGRAMDATA", "")) / "Microsoft OneDrive", Path("C:/OneDriveTemp")):
            if f.exists():
                shutil.rmtree(f, ignore_errors=True)
        for rp in (r"HKCR\CLSID\{018D5C66-4533-4307-9B53-224DE2ED1FE6}", r"HKCR\Wow6432Node\CLSID\{018D5C66-4533-4307-9B53-224DE2ED1FE6}"):
            run_cmd(f'reg add "{rp}" /v System.IsPinnedToNameSpaceTree /t REG_DWORD /d 0 /f')
    console.print(f"[bold {C_PRIMARY}]✓ OneDrive removed![/bold {C_PRIMARY}]")
    pause()


def feature_windows_version():
    crimson_header(f"15. {t('m15')}")
    info = {}
    try:
        k = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows NT\CurrentVersion")
        for f in ("ProductName", "DisplayVersion", "CurrentBuild", "UBR", "EditionID", "ReleaseId"):
            try:
                info[f] = winreg.QueryValueEx(k, f)[0]
            except FileNotFoundError:
                pass
        winreg.CloseKey(k)
    except Exception:
        pass
    build = int(info.get("CurrentBuild", 0) or 0)
    prod = info.get("ProductName", platform.system())
    if build >= 22000 and "Windows 10" in prod:
        prod = prod.replace("Windows 10", "Windows 11")
    tbl = Table(box=box.ROUNDED, border_style=C_PRIMARY)
    tbl.add_column("Property", style=f"bold {C_SOFT}")
    tbl.add_column("Value", style="white")
    for k_, v_ in (("OS", prod), ("Version", info.get("DisplayVersion", info.get("ReleaseId", "N/A"))), ("Build", f"{build}.{info.get('UBR', '0')}"), ("Edition", info.get("EditionID", "N/A")), ("Arch", platform.machine())):
        tbl.add_row(k_, str(v_))
    console.print(tbl)
    pause()


def feature_change_dns():
    crimson_header(f"16. {t('m16')}")
    if not is_admin():
        console.print(f"[bold {C_PRIMARY}]✗ {t('need_admin')}[/bold {C_PRIMARY}]")
        pause()
        return
    ps_out = run_ps("Get-NetAdapter | Where-Object {$_.Status -eq 'Up' -and $_.InterfaceDescription -notlike '*Loopback*'} | Select-Object -ExpandProperty Name")
    adapters = [l.strip() for l in ps_out.splitlines() if l.strip()]
    if not adapters:
        adapter = Prompt.ask("Enter network adapter name")
    elif len(adapters) == 1:
        adapter = adapters[0]
    else:
        for i, ad in enumerate(adapters, 1):
            console.print(f"  [{C_PRIMARY}]{i}.[/{C_PRIMARY}] {ad}")
        adapter = adapters[max(0, min(len(adapters) - 1, int(Prompt.ask("Adapter", default="1")) - 1))]

    tbl = Table(box=box.SIMPLE_HEAVY, border_style=C_PRIMARY)
    tbl.add_column("#", style=f"bold {C_PRIMARY}", width=4)
    tbl.add_column("DNS Profile", style="white")
    tbl.add_column("Primary", style=C_SOFT)
    tbl.add_column("Secondary", style=C_DIM)
    for i, (n, d1, d2) in enumerate(DNS_PRESETS, 1):
        tbl.add_row(str(i), n, d1, d2)
    tbl.add_row("15", f"[bold {C_SOFT}]Custom DNS[/bold {C_SOFT}]", "Manual", "Manual")
    tbl.add_row("16", f"[bold {C_PRIMARY}]RESET TO AUTO (DHCP)[/bold {C_PRIMARY}]", "Auto", "Auto")
    tbl.add_row("0", f"[{C_DIM}]Back[/{C_DIM}]", "-", "-")
    console.print(tbl)
    ch = Prompt.ask("Select [0-16]", default="0").strip()
    if ch == "0":
        return
    with console.status(f"[{C_SOFT}]Applying DNS...[/{C_SOFT}]", spinner="dots12", spinner_style=f"bold {C_PRIMARY}"):
        run_cmd(f'netsh interface ipv4 delete dns name="{adapter}" all')
        if ch == "16":
            res = run_cmd(f'netsh interface ipv4 set dns name="{adapter}" source=dhcp')
        else:
            if ch == "15":
                d1, d2 = Prompt.ask("Primary DNS").strip(), Prompt.ask("Secondary DNS", default="").strip()
            elif ch.isdigit() and 1 <= int(ch) <= len(DNS_PRESETS):
                _, d1, d2 = DNS_PRESETS[int(ch) - 1]
            else:
                return
            res = run_cmd(f'netsh interface ipv4 set dns name="{adapter}" static {d1} validate=no')
            if res.returncode == 0 and d2:
                run_cmd(f'netsh interface ipv4 add dns name="{adapter}" {d2} index=2 validate=no')
        run_cmd("ipconfig /flushdns")
    console.print(f"[bold {C_PRIMARY}]✓ {t('done')}[/bold {C_PRIMARY}]" if res.returncode == 0 else f"[bold {C_PRIMARY}]✗ {res.stderr}[/bold {C_PRIMARY}]")
    pause()


def get_hwnds_for_pids(pids: set) -> list:
    user32, hwnds = ctypes.windll.user32, []
    @ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)
    def cb(hwnd, _):
        pid = ctypes.c_ulong()
        user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
        if pid.value in pids and (user32.GetWindowTextLengthW(hwnd) > 0 or user32.IsWindowVisible(hwnd)):
            hwnds.append(hwnd)
        return True
    user32.EnumWindows(cb, 0)
    return hwnds


def feature_process_controller():
    crimson_header(f"17. {t('proc_title')}")
    proc_name = Prompt.ask(t("proc_ask")).strip()
    if not proc_name:
        return
    tl = proc_name.lower()
    while True:
        targets = [p for p in psutil.process_iter(["pid", "name", "status"]) if (p.info["name"] or "").lower() in (tl, f"{tl}.exe")]
        if not targets:
            console.print(f"[bold {C_PRIMARY}]✗ {t('proc_not_found')}[/bold {C_PRIMARY}]")
            pause()
            return
        console.print(Panel(t("proc_ops"), title=f"Target: {proc_name} ({len(targets)} proc)", border_style=C_CRIMSON))
        act = Prompt.ask("Select", choices=["0", "1", "2", "3", "4", "5", "6"], default="0")
        if act == "0":
            break
        elif act == "1":
            for p in targets:
                try: p.suspend()
                except Exception: pass
        elif act == "2":
            for p in targets:
                try: p.resume()
                except Exception: pass
        elif act == "3":
            pmap = {"1": psutil.IDLE_PRIORITY_CLASS, "2": psutil.BELOW_NORMAL_PRIORITY_CLASS, "3": psutil.NORMAL_PRIORITY_CLASS, "4": psutil.ABOVE_NORMAL_PRIORITY_CLASS, "5": psutil.HIGH_PRIORITY_CLASS}
            pr = Prompt.ask("[1]IDLE [2]BELOW [3]NORMAL [4]ABOVE [5]HIGH", choices=list(pmap), default="3")
            for p in targets:
                try: p.nice(pmap[pr])
                except Exception: pass
        elif act == "4":
            cores = [int(x) for x in Prompt.ask("Cores (e.g. 0,1)", default="0").split(",") if x.strip().isdigit()]
            for p in targets:
                try: p.cpu_affinity(cores)
                except Exception: pass
        elif act == "5":
            u32, hwnds = ctypes.windll.user32, get_hwnds_for_pids({p.pid for p in targets})
            wa = Prompt.ask("[1]Title [2]Opacity [3]Lock [4]Unlock [5]Hide [6]Show [7]Topmost", choices=["1", "2", "3", "4", "5", "6", "7"], default="1")
            if wa == "1":
                nt = Prompt.ask("New title", default="WinFictio")
                for h in hwnds: u32.SetWindowTextW(h, nt)
            elif wa == "2":
                alpha = int(255 * max(20, min(100, int(Prompt.ask("Opacity %", default="60")))) / 100)
                for h in hwnds:
                    u32.SetWindowLongW(h, -20, u32.GetWindowLongW(h, -20) | 0x00080000)
                    u32.SetLayeredWindowAttributes(h, 0, alpha, 2)
            elif wa == "3":
                for h in hwnds: u32.EnableWindow(h, False)
            elif wa == "4":
                for h in hwnds: u32.EnableWindow(h, True)
            elif wa == "5":
                for h in hwnds: u32.ShowWindow(h, 0)
            elif wa == "6":
                for h in hwnds: u32.ShowWindow(h, 5)
            elif wa == "7":
                fl = -1 if Confirm.ask("Always on top?", default=True) else -2
                for h in hwnds: u32.SetWindowPos(h, fl, 0, 0, 0, 0, 0x0003)
        elif act == "6":
            for p in targets:
                try:
                    for ch in p.children(recursive=True): ch.terminate()
                    p.terminate()
                except Exception: pass
            break
        console.print(f"[bold {C_PRIMARY}]✓ {t('done')}[/bold {C_PRIMARY}]")


def feature_exe_inspector():
    import tkinter as tk
    from tkinter import filedialog
    crimson_header(f"18. {t('exe_title')}")
    console.print(Panel(t("exe_note"), border_style=C_DEEP))
    root = tk.Tk(); root.withdraw(); root.attributes("-topmost", True)
    path = filedialog.askopenfilename(title="Select .exe/.dll", filetypes=[("Executable", "*.exe *.dll"), ("All", "*.*")])
    root.destroy()
    if not path:
        pause(); return
    fpath = Path(path)
    with console.status(f"[{C_SOFT}]Analyzing PE...[/{C_SOFT}]", spinner="dots12", spinner_style=f"bold {C_PRIMARY}"):
        data = fpath.read_bytes()
        md5, sha1, sha256 = hashlib.md5(data).hexdigest(), hashlib.sha1(data).hexdigest(), hashlib.sha256(data).hexdigest()
        pe = {"arch": "Unknown", "subsystem": "Unknown", "timestamp": "N/A", "entry_point": "N/A", "sections": [], "markers": []}
        if len(data) >= 0x40 and data[:2] == b"MZ":
            off = struct.unpack_from("<I", data, 0x3C)[0]
            if off + 24 < len(data) and data[off:off+4] == b"PE\x00\x00":
                mach, nsec, ts, _, _, opt_sz, _ = struct.unpack_from("<HHIIIHH", data, off + 4)
                pe["arch"] = {0x014C: "x86", 0x8664: "x64", 0xAA64: "ARM64"}.get(mach, hex(mach))
                try: pe["timestamp"] = datetime.datetime.fromtimestamp(ts, tz=datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
                except Exception: pass
                os_ = off + 24
                if os_ + 72 <= len(data):
                    mag, ep, sub = struct.unpack_from("<H", data, os_)[0], struct.unpack_from("<I", data, os_+16)[0], struct.unpack_from("<H", data, os_+68)[0]
                    pe["entry_point"] = f"0x{ep:08X} ({'PE32+' if mag == 0x20B else 'PE32'})"
                    pe["subsystem"] = {1: "Driver", 2: "Windows GUI", 3: "Windows Console"}.get(sub, str(sub))
                for i in range(min(nsec, 64)):
                    so = os_ + opt_sz + i * 40
                    if so + 40 > len(data): break
                    rn, vs, _, rs, rp = struct.unpack_from("<8sIIII", data, so)
                    chunk = data[rp:rp+rs] if rp+rs <= len(data) else b""
                    counts = [0]*256
                    for b in chunk: counts[b] += 1
                    ent = -sum((c/len(chunk))*math.log2(c/len(chunk)) for c in counts if c) if chunk else 0.0
                    pe["sections"].append((rn.split(b"\x00", 1)[0].decode("ascii", "replace"), vs, rs, round(ent, 2)))
        for needle, lbl in ((b"MEI\x0c\x0b\x0a\x0b\x0e", "PyInstaller"), (b"UPX!", "UPX"), (b"BSJB", ".NET"), (b"Inno Setup", "Inno Setup"), (b"NullsoftInst", "NSIS")):
            if needle in data: pe["markers"].append(lbl)
        strs = list(dict.fromkeys([m.decode("ascii", "ignore") for m in re.findall(rb"[ -~]{6,120}", data)] + [m.decode("utf-16le", "ignore") for m in re.findall(rb"(?:[ -~]\x00){6,120}", data)]))
        out_html = DATA_DIR / f"exe_{re.sub(r'[^a-zA-Z0-9._-]', '_', fpath.stem)}_{datetime.datetime.now().strftime('%H%M%S')}.html"
        sec_rows = "".join(f"<tr><td>{html_lib.escape(n)}</td><td>{vs}</td><td>{rs}</td><td>{e}</td></tr>" for n, vs, rs, e in pe["sections"])
        out_html.write_text(f"""<!DOCTYPE html><html><head><meta charset="UTF-8"><title>WinFictio EXE Report</title>
<style>body{{font-family:'Segoe UI',sans-serif;background:#120508;color:#fff0f3;padding:28px}}h1{{color:#ff1e42}}.card{{background:#1f090e;border:1px solid #4a1220;border-radius:12px;padding:16px;margin-bottom:14px}}table{{width:100%;border-collapse:collapse}}th,td{{text-align:left;padding:6px;border-bottom:1px solid #3b0e18;font-size:13px}}th{{color:#ff4d6d}}pre{{background:#120508;padding:12px;max-height:320px;overflow:auto;font-size:12px}}</style></head>
<body><h1>EXE Report: {html_lib.escape(fpath.name)}</h1>
<div class="card"><table><tr><th>Arch</th><td>{pe['arch']}</td></tr><tr><th>Subsystem</th><td>{pe['subsystem']}</td></tr><tr><th>Entry</th><td>{pe['entry_point']}</td></tr><tr><th>Compiled</th><td>{pe['timestamp']}</td></tr><tr><th>Markers</th><td>{', '.join(pe['markers']) or 'None'}</td></tr><tr><th>MD5</th><td>{md5}</td></tr><tr><th>SHA-256</th><td>{sha256}</td></tr></table></div>
<div class="card"><h2>Sections</h2><table><tr><th>Name</th><th>VSize</th><th>RSize</th><th>Entropy</th></tr>{sec_rows}</table></div>
<div class="card"><h2>Strings (first 200 of {len(strs)})</h2><pre>{html_lib.escape(chr(10).join(strs[:200]))}</pre></div></body></html>""", encoding="utf-8")
    console.print(f"[bold {C_PRIMARY}]✓ {t('exe_saved')}[/bold {C_PRIMARY}] {out_html}")
    webbrowser.open(out_html.resolve().as_uri())
    pause()


def feature_language_settings():
    crimson_header(f"19. {t('lang_title')}")
    cur = get_lang()
    codes = ["en", "ru", "zh", "uk", "kk"]
    tbl = Table(box=box.ROUNDED, border_style=C_PRIMARY)
    tbl.add_column("#", style=f"bold {C_PRIMARY}", width=4)
    tbl.add_column("Language", style="white")
    tbl.add_column("Status", style=C_SOFT)
    for i, c in enumerate(codes, 1):
        tbl.add_row(str(i), LANG_NAMES[c], "● ACTIVE" if c == cur else "")
    console.print(tbl)
    ch = Prompt.ask("Select [1-5]", choices=["1", "2", "3", "4", "5"], default=str(codes.index(cur) + 1))
    set_lang(codes[int(ch) - 1])
    console.print(f"[bold {C_PRIMARY}]✓ {t('lang_saved')}[/bold {C_PRIMARY}]")
    time.sleep(0.7)


# ==============================================================================
# НОВАЯ ФУНКЦИЯ #21: КОНВЕРТЕР ФОТО (GUI)
# ==============================================================================
def feature_image_converter():
    import tkinter as tk
    from tkinter import filedialog, messagebox
    from PIL import Image, ImageTk

    crimson_header(f"21. {t('m21')}")
    root = tk.Tk()
    root.title(f"WinFictio — {t('m21')}")
    root.geometry("620x480")
    root.configure(bg="#140609")
    root.resizable(False, False)

    state = {"path": None, "img": None, "tk_img": None}
    fmt_var = tk.StringVar(value="PNG")

    tk.Label(root, text="Photo Format Converter", bg="#140609", fg="#FF1E42", font=("Segoe UI", 14, "bold")).pack(pady=(12, 6))

    preview_frame = tk.Frame(root, bg="#1F090E", width=420, height=240, highlightbackground="#4A1220", highlightthickness=1)
    preview_frame.pack(pady=6)
    preview_frame.pack_propagate(False)
    preview_lbl = tk.Label(preview_frame, text="No image selected", bg="#1F090E", fg="#8E5A65", font=("Segoe UI", 10))
    preview_lbl.pack(expand=True)

    info_lbl = tk.Label(root, text="", bg="#140609", fg="#FF8FA3", font=("Segoe UI", 9))
    info_lbl.pack(pady=4)

    def pick_image():
        path = filedialog.askopenfilename(
            title="Select Photo",
            filetypes=[("Images", "*.png *.jpg *.jpeg *.webp *.bmp *.gif *.ico *.tiff *.tif"), ("All files", "*.*")],
        )
        if not path:
            return
        try:
            img = Image.open(path)
            state["path"], state["img"] = path, img
            thumb = img.copy()
            thumb.thumbnail((400, 225), Image.LANCZOS)
            state["tk_img"] = ImageTk.PhotoImage(thumb)
            preview_lbl.config(image=state["tk_img"], text="")
            info_lbl.config(text=f"{Path(path).name}  |  {img.width}×{img.height}  |  Mode: {img.mode}")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def convert_and_save():
        if state["img"] is None:
            messagebox.showwarning("WinFictio", "Select an image first!")
            return
        target_fmt = fmt_var.get()
        ext_map = {"JPEG": ".jpg", "PNG": ".png", "WEBP": ".webp", "BMP": ".bmp", "GIF": ".gif", "ICO": ".ico", "TIFF": ".tiff", "PDF": ".pdf"}
        ext = ext_map[target_fmt]
        save_path = filedialog.asksaveasfilename(
            title="Save Converted Image",
            initialfile=f"{Path(state['path']).stem}_converted{ext}",
            defaultextension=ext,
            filetypes=[(f"{target_fmt} file", f"*{ext}"), ("All files", "*.*")],
        )
        if not save_path:
            return
        try:
            out_img = state["img"].copy()
            if target_fmt in ("JPEG", "BMP", "PDF") and out_img.mode in ("RGBA", "LA", "P"):
                bg = Image.new("RGB", out_img.size, (255, 255, 255))
                if out_img.mode == "P":
                    out_img = out_img.convert("RGBA")
                if out_img.mode in ("RGBA", "LA"):
                    bg.paste(out_img, mask=out_img.split()[-1])
                    out_img = bg
                else:
                    out_img = out_img.convert("RGB")
            elif target_fmt == "ICO":
                out_img = out_img.convert("RGBA")
                out_img.save(save_path, format="ICO", sizes=[(256, 256), (128, 128), (64, 64), (32, 32), (16, 16)])
                messagebox.showinfo("WinFictio", f"Converted successfully:\n{save_path}")
                return

            save_kwargs = {"quality": 95} if target_fmt in ("JPEG", "WEBP") else {}
            out_img.save(save_path, format=target_fmt, **save_kwargs)
            messagebox.showinfo("WinFictio", f"Converted successfully:\n{save_path}")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    controls = tk.Frame(root, bg="#140609")
    controls.pack(pady=10)
    tk.Button(controls, text="📂 Select Photo", bg="#361019", fg="#FFF0F3", font=("Segoe UI", 10, "bold"), relief="flat", padx=14, pady=6, command=pick_image).pack(side="left", padx=8)
    tk.Label(controls, text="Target Format:", bg="#140609", fg="#FFF0F3", font=("Segoe UI", 10)).pack(side="left", padx=(10, 4))
    om = tk.OptionMenu(controls, fmt_var, "PNG", "JPEG", "WEBP", "BMP", "GIF", "ICO", "TIFF", "PDF")
    om.config(bg="#361019", fg="#FF8FA3", activebackground="#4A1220", highlightthickness=0, relief="flat", font=("Segoe UI", 10, "bold"))
    om["menu"].config(bg="#210A10", fg="#FFF0F3")
    om.pack(side="left", padx=6)

    tk.Button(
        root, text="⚡ Convert & Choose Save Location", bg="#FF1E42", fg="#FFFFFF",
        activebackground="#DC143C", font=("Segoe UI", 11, "bold"), relief="flat", padx=24, pady=10,
        command=convert_and_save,
    ).pack(pady=10)

    root.mainloop()


# ==============================================================================
# НОВАЯ ФУНКЦИЯ #22: КОНВЕРТЕР ЗВУКА + АУДИОДОРОЖКА + МЕТАДАННЫЕ / ОБЛОЖКА
# ==============================================================================
def feature_audio_converter():
    import tkinter as tk
    from tkinter import filedialog, messagebox
    from PIL import Image, ImageTk

    crimson_header(f"22. {t('m22')}")
    ffmpeg = get_ffmpeg_exe()
    if not ffmpeg:
        console.print(f"[bold {C_PRIMARY}]✗ FFmpeg not found! Run: pip install imageio-ffmpeg mutagen[/bold {C_PRIMARY}]")
        pause()
        return

    root = tk.Tk()
    root.title(f"WinFictio — {t('m22')}")
    root.geometry("760x580")
    root.configure(bg="#140609")
    root.resizable(False, False)

    state = {"audio_path": None, "cover_bytes": None, "cover_mime": "image/jpeg", "cover_tk": None}
    fmt_var = tk.StringVar(value="mp3")
    title_var = tk.StringVar()
    artist_var = tk.StringVar()

    tk.Label(root, text="Audio Converter & Track Studio", bg="#140609", fg="#FF1E42", font=("Segoe UI", 14, "bold")).pack(pady=(10, 4))
    file_lbl = tk.Label(root, text="No audio file loaded", bg="#140609", fg="#8E5A65", font=("Segoe UI", 9))
    file_lbl.pack()

    # Красивая алая аудиодорожка (Waveform Canvas)
    wf_canvas = tk.Canvas(root, width=700, height=130, bg="#1A070C", highlightbackground="#4A1220", highlightthickness=1)
    wf_canvas.pack(pady=10)
    wf_canvas.create_text(350, 65, text="Select an audio file to render waveform", fill="#8E5A65", font=("Segoe UI", 10))

    def draw_waveform(audio_path: str):
        wf_canvas.delete("all")
        try:
            proc = subprocess.run(
                [ffmpeg, "-i", audio_path, "-f", "s16le", "-ac", "1", "-ar", "4000", "-"],
                capture_output=True, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
            )
            raw = proc.stdout
            if len(raw) < 200:
                wf_canvas.create_text(350, 65, text="Could not decode waveform", fill="#FF8FA3")
                return
            import numpy as np
            samples = np.frombuffer(raw, dtype=np.int16).astype(np.float32)
            bars = 115
            chunk = max(1, len(samples) // bars)
            peaks = [float(np.max(np.abs(samples[i * chunk:(i + 1) * chunk]))) for i in range(bars)]
            mx = max(peaks) or 1.0

            wf_canvas.create_line(0, 65, 700, 65, fill="#3D0E1B")
            step_x = 680 / bars
            for i, pk in enumerate(peaks):
                norm = pk / mx
                h = max(3, int(norm * 54))
                x = 12 + i * step_x
                # Градиент алых оттенков от интенсивности
                color = "#FF1E42" if norm > 0.65 else ("#DC143C" if norm > 0.35 else "#990F2B")
                wf_canvas.create_rectangle(x, 65 - h, x + step_x - 2, 65, fill=color, outline="")
                wf_canvas.create_rectangle(x, 65, x + step_x - 2, 65 + int(h * 0.7), fill="#5E0B1E", outline="")
        except Exception as e:
            wf_canvas.create_text(350, 65, text=f"Waveform preview unavailable: {e}", fill="#FF8FA3")

    # Панель метаданных + обложки
    meta_frame = tk.Frame(root, bg="#210A10", padx=16, pady=14)
    meta_frame.pack(fill="x", padx=30, pady=4)

    cover_box = tk.Frame(meta_frame, bg="#140609", width=130, height=130, highlightbackground="#FF1E42", highlightthickness=1)
    cover_box.pack(side="left", padx=(0, 16))
    cover_box.pack_propagate(False)
    cover_lbl = tk.Label(cover_box, text="No Cover", bg="#140609", fg="#8E5A65", font=("Segoe UI", 9))
    cover_lbl.pack(expand=True)

    fields = tk.Frame(meta_frame, bg="#210A10")
    fields.pack(side="left", fill="both", expand=True)

    tk.Label(fields, text="Track Title (Название):", bg="#210A10", fg="#FF8FA3", font=("Segoe UI", 9)).pack(anchor="w")
    tk.Entry(fields, textvariable=title_var, bg="#361019", fg="#FFF0F3", insertbackground="#FF1E42", font=("Segoe UI", 10), relief="flat").pack(fill="x", ipady=5, pady=(2, 8))

    tk.Label(fields, text="Artist (Автор):", bg="#210A10", fg="#FF8FA3", font=("Segoe UI", 9)).pack(anchor="w")
    tk.Entry(fields, textvariable=artist_var, bg="#361019", fg="#FFF0F3", insertbackground="#FF1E42", font=("Segoe UI", 10), relief="flat").pack(fill="x", ipady=5, pady=(2, 10))

    def show_cover_bytes(raw_bytes: bytes):
        try:
            im = Image.open(io.BytesIO(raw_bytes))
            im.thumbnail((126, 126), Image.LANCZOS)
            state["cover_tk"] = ImageTk.PhotoImage(im)
            cover_lbl.config(image=state["cover_tk"], text="")
        except Exception:
            pass

    def pick_cover():
        p = filedialog.askopenfilename(title="Select Cover Art", filetypes=[("Images", "*.jpg *.jpeg *.png *.webp"), ("All", "*.*")])
        if not p:
            return
        im = Image.open(p).convert("RGB")
        buf = io.BytesIO()
        im.save(buf, format="JPEG", quality=92)
        state["cover_bytes"] = buf.getvalue()
        state["cover_mime"] = "image/jpeg"
        show_cover_bytes(state["cover_bytes"])

    def load_existing_tags(path: str):
        title_var.set(Path(path).stem)
        artist_var.set("")
        state["cover_bytes"] = None
        cover_lbl.config(image="", text="No Cover")
        try:
            import mutagen
            audio = mutagen.File(path)
            if audio and audio.tags:
                tags = audio.tags
                # Пробуем универсально считать название/автора/обложку
                for tk_key in ("TIT2", "title", "\xa9nam"):
                    if tk_key in tags:
                        val = tags[tk_key]
                        title_var.set(str(val[0] if isinstance(val, list) else val))
                        break
                for ak_key in ("TPE1", "artist", "\xa9ART"):
                    if ak_key in tags:
                        val = tags[ak_key]
                        artist_var.set(str(val[0] if isinstance(val, list) else val))
                        break
                # Обложка ID3 (MP3)
                for k in list(tags.keys()):
                    if str(k).startswith("APIC"):
                        state["cover_bytes"] = tags[k].data
                        show_cover_bytes(state["cover_bytes"])
                        break
                if state["cover_bytes"] is None and "covr" in tags and tags["covr"]:
                    state["cover_bytes"] = bytes(tags["covr"][0])
                    show_cover_bytes(state["cover_bytes"])
                if state["cover_bytes"] is None and hasattr(audio, "pictures") and audio.pictures:
                    state["cover_bytes"] = audio.pictures[0].data
                    show_cover_bytes(state["cover_bytes"])
        except Exception:
            pass

    def pick_audio():
        p = filedialog.askopenfilename(
            title="Select Audio / Music",
            filetypes=[("Audio", "*.mp3 *.wav *.ogg *.flac *.m4a *.aac *.wma *.opus"), ("All", "*.*")],
        )
        if not p:
            return
        state["audio_path"] = p
        file_lbl.config(text=f"Loaded: {Path(p).name}", fg="#FFF0F3")
        load_existing_tags(p)
        draw_waveform(p)

    def convert_audio():
        if not state["audio_path"]:
            messagebox.showwarning("WinFictio", "Select an audio file first!")
            return
        fmt = fmt_var.get()
        save_path = filedialog.asksaveasfilename(
            title="Save Converted Audio",
            initialfile=f"{title_var.get().strip() or Path(state['audio_path']).stem}.{fmt}",
            defaultextension=f".{fmt}",
            filetypes=[(f"{fmt.upper()} Audio", f"*.{fmt}")],
        )
        if not save_path:
            return

        codec_args = {
            "mp3": ["-c:a", "libmp3lame", "-b:a", "320k"],
            "wav": ["-c:a", "pcm_s16le"],
            "ogg": ["-c:a", "libvorbis", "-q:a", "6"],
            "flac": ["-c:a", "flac"],
            "m4a": ["-c:a", "aac", "-b:a", "256k"],
            "aac": ["-c:a", "aac", "-b:a", "256k"],
        }[fmt]

        cmd = [
            ffmpeg, "-y", "-i", state["audio_path"], "-vn", *codec_args,
            "-metadata", f"title={title_var.get().strip()}",
            "-metadata", f"artist={artist_var.get().strip()}",
            save_path,
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        if res.returncode != 0:
            messagebox.showerror("FFmpeg Error", res.stderr[-500:])
            return

        # Записываем обложку и теги через mutagen (для mp3/flac/m4a)
        try:
            if fmt == "mp3":
                from mutagen.id3 import ID3, TIT2, TPE1, APIC, ID3NoHeaderError
                try:
                    tags = ID3(save_path)
                except ID3NoHeaderError:
                    tags = ID3()
                tags.add(TIT2(encoding=3, text=title_var.get().strip()))
                tags.add(TPE1(encoding=3, text=artist_var.get().strip()))
                if state["cover_bytes"]:
                    tags.delall("APIC")
                    tags.add(APIC(encoding=3, mime="image/jpeg", type=3, desc="Cover", data=state["cover_bytes"]))
                tags.save(save_path, v2_version=3)
            elif fmt == "flac" and state["cover_bytes"]:
                from mutagen.flac import FLAC, Picture
                fl = FLAC(save_path)
                fl["title"] = title_var.get().strip()
                fl["artist"] = artist_var.get().strip()
                pic = Picture()
                pic.data = state["cover_bytes"]
                pic.type = 3
                pic.mime = "image/jpeg"
                fl.clear_pictures()
                fl.add_picture(pic)
                fl.save()
            elif fmt == "m4a" and state["cover_bytes"]:
                from mutagen.mp4 import MP4, MP4Cover
                mp = MP4(save_path)
                mp["\xa9nam"] = [title_var.get().strip()]
                mp["\xa9ART"] = [artist_var.get().strip()]
                mp["covr"] = [MP4Cover(state["cover_bytes"], imageformat=MP4Cover.FORMAT_JPEG)]
                mp.save()
        except Exception:
            pass

        messagebox.showinfo("WinFictio", f"Audio converted & tags saved!\n{save_path}")

    tk.Button(fields, text="🖼 Change Cover Art", bg="#361019", fg="#FF8FA3", font=("Segoe UI", 9, "bold"), relief="flat", padx=12, pady=5, command=pick_cover).pack(anchor="w")

    bot = tk.Frame(root, bg="#140609")
    bot.pack(pady=14)
    tk.Button(bot, text="🎵 Select Audio", bg="#361019", fg="#FFF0F3", font=("Segoe UI", 10, "bold"), relief="flat", padx=14, pady=8, command=pick_audio).pack(side="left", padx=8)
    tk.Label(bot, text="Format:", bg="#140609", fg="#FFF0F3", font=("Segoe UI", 10)).pack(side="left", padx=(10, 4))
    om = tk.OptionMenu(bot, fmt_var, "mp3", "wav", "ogg", "flac", "m4a", "aac")
    om.config(bg="#361019", fg="#FF8FA3", highlightthickness=0, relief="flat", font=("Segoe UI", 10, "bold"))
    om["menu"].config(bg="#210A10", fg="#FFF0F3")
    om.pack(side="left", padx=6)
    tk.Button(bot, text="⚡ Convert & Save", bg="#FF1E42", fg="#FFFFFF", font=("Segoe UI", 10, "bold"), relief="flat", padx=20, pady=8, command=convert_audio).pack(side="left", padx=10)

    root.mainloop()


# ==============================================================================
# НОВАЯ ФУНКЦИЯ #23: ИЗМЕНЕНИЕ КАЧЕСТВА ФОТО (ОТ ХУДШЕГО ДО МАКСИМАЛЬНОГО)
# ==============================================================================
def feature_photo_quality():
    import tkinter as tk
    from tkinter import filedialog, messagebox
    from PIL import Image, ImageTk, ImageEnhance, ImageFilter

    crimson_header(f"23. {t('m23')}")
    root = tk.Tk()
    root.title(f"WinFictio — {t('m23')}")
    root.geometry("700x560")
    root.configure(bg="#140609")
    root.resizable(False, False)

    state = {"path": None, "orig": None, "result": None, "tk_img": None}
    q_var = tk.IntVar(value=50)

    tk.Label(root, text="Photo Quality Transformer (1% Worst ↔ 100% Ultra)", bg="#140609", fg="#FF1E42", font=("Segoe UI", 13, "bold")).pack(pady=(10, 4))

    pv_frame = tk.Frame(root, bg="#1F090E", width=520, height=280, highlightbackground="#4A1220", highlightthickness=1)
    pv_frame.pack(pady=6)
    pv_frame.pack_propagate(False)
    pv_lbl = tk.Label(pv_frame, text="Select a photo to preview quality", bg="#1F090E", fg="#8E5A65", font=("Segoe UI", 10))
    pv_lbl.pack(expand=True)

    size_lbl = tk.Label(root, text="", bg="#140609", fg="#FF8FA3", font=("Segoe UI", 9, "bold"))
    size_lbl.pack(pady=4)

    def apply_quality(_=None):
        if state["orig"] is None:
            return
        q = q_var.get()
        im = state["orig"].convert("RGB")
        w, h = im.size
        buf = io.BytesIO()

        if q <= 15:
            # Настоящее «самое худшее» шакальное качество: даунскейл + жёсткий JPEG
            scale = max(0.08, q / 25.0)
            small = im.resize((max(16, int(w * scale)), max(16, int(h * scale))), Image.BILINEAR)
            crunchy = small.resize((w, h), Image.NEAREST)
            crunchy.save(buf, format="JPEG", quality=max(1, q), subsampling=2)
            out = Image.open(io.BytesIO(buf.getvalue()))
        elif q >= 95:
            # Максимальное качество: лёгкий апскейл/резкость + макс. JPEG без субдискретизации
            enhanced = im.filter(ImageFilter.UnsharpMask(radius=1.2, percent=135, threshold=2))
            enhanced = ImageEnhance.Contrast(enhanced).enhance(1.06)
            enhanced.save(buf, format="JPEG", quality=100, subsampling=0)
            out = enhanced
        else:
            im.save(buf, format="JPEG", quality=q)
            out = Image.open(io.BytesIO(buf.getvalue()))

        state["result"] = out
        kb = len(buf.getvalue()) / 1024.0
        size_lbl.config(text=f"Quality: {q}%  |  Resolution: {w}×{h}  |  Estimated Size: {kb:.1f} KB")
        disp = out.copy()
        disp.thumbnail((500, 265), Image.LANCZOS)
        state["tk_img"] = ImageTk.PhotoImage(disp)
        pv_lbl.config(image=state["tk_img"], text="")

    def pick_photo():
        p = filedialog.askopenfilename(title="Select Photo", filetypes=[("Images", "*.png *.jpg *.jpeg *.webp *.bmp"), ("All", "*.*")])
        if not p:
            return
        state["path"] = p
        state["orig"] = Image.open(p)
        apply_quality()

    def save_photo():
        if state["result"] is None:
            messagebox.showwarning("WinFictio", "Select a photo first!")
            return
        q = q_var.get()
        ext = ".png" if q == 100 else ".jpg"
        sp = filedialog.asksaveasfilename(
            title="Save Photo",
            initialfile=f"{Path(state['path']).stem}_q{q}{ext}",
            defaultextension=ext,
            filetypes=[("JPEG", "*.jpg"), ("PNG Lossless", "*.png")],
        )
        if not sp:
            return
        if sp.lower().endswith(".png"):
            state["result"].save(sp, format="PNG")
        else:
            state["result"].save(sp, format="JPEG", quality=max(1, q), subsampling=0 if q >= 95 else 2)
        messagebox.showinfo("WinFictio", f"Saved:\n{sp}")

    slider_f = tk.Frame(root, bg="#140609")
    slider_f.pack(fill="x", padx=60, pady=6)
    tk.Scale(
        slider_f, from_=1, to=100, orient="horizontal", variable=q_var,
        bg="#140609", fg="#FFF0F3", troughcolor="#361019", activebackground="#FF1E42",
        highlightthickness=0, command=lambda _: apply_quality(),
    ).pack(fill="x")

    presets = tk.Frame(root, bg="#140609")
    presets.pack(pady=4)
    for label, val in (("💀 Worst (1%)", 1), ("Low (15%)", 15), ("Medium (50%)", 50), ("High (85%)", 85), ("✨ Ultra (100%)", 100)):
        tk.Button(
            presets, text=label, bg="#2A0C14", fg="#FF8FA3", relief="flat",
            font=("Segoe UI", 8, "bold"), padx=8, pady=4,
            command=lambda v=val: (q_var.set(v), apply_quality()),
        ).pack(side="left", padx=4)

    btns = tk.Frame(root, bg="#140609")
    btns.pack(pady=12)
    tk.Button(btns, text="📂 Select Photo", bg="#361019", fg="#FFF0F3", font=("Segoe UI", 10, "bold"), relief="flat", padx=16, pady=8, command=pick_photo).pack(side="left", padx=10)
    tk.Button(btns, text="💾 Save Result", bg="#FF1E42", fg="#FFFFFF", font=("Segoe UI", 10, "bold"), relief="flat", padx=20, pady=8, command=save_photo).pack(side="left", padx=10)

    root.mainloop()


# ==============================================================================
# НОВАЯ ФУНКЦИЯ #24: УДАЛЕНИЕ ФОНА ЧЕРЕЗ ПИПЕТКУ (НАСТРАИВАЕМЫЙ ДОПУСК / СГЛАЖИВАНИЕ)
# ==============================================================================
def feature_bg_remover():
    import tkinter as tk
    from tkinter import filedialog, messagebox
    import numpy as np
    import cv2
    from PIL import Image, ImageTk

    crimson_header(f"24. {t('m24')}")
    root = tk.Tk()
    root.title(f"WinFictio — {t('m24')}")
    root.geometry("900x610")
    root.configure(bg="#140609")

    state = {
        "path": None, "orig": None, "current": None, "history": [],
        "tk_img": None, "scale": 1.0, "ox": 0, "oy": 0,
        "last_click": None, "picked_rgb": None,
    }
    tol_var = tk.IntVar(value=35)
    feather_var = tk.IntVar(value=2)
    mode_var = tk.StringVar(value="flood")

    left_f = tk.Frame(root, bg="#1A070C", padx=8, pady=8)
    left_f.pack(side="left", fill="both", expand=True, padx=(10, 6), pady=10)
    right_f = tk.Frame(root, bg="#210A10", padx=14, pady=14, width=260)
    right_f.pack(side="right", fill="y", padx=(6, 10), pady=10)
    right_f.pack_propagate(False)

    canvas = tk.Canvas(left_f, bg="#140609", cursor="crosshair", highlightthickness=1, highlightbackground="#4A1220")
    canvas.pack(fill="both", expand=True)

    def make_checkerboard(w: int, h: int, sq: int = 12) -> Image.Image:
        y, x = np.indices((h, w))
        grid = ((x // sq) + (y // sq)) % 2
        arr = np.where(grid[..., None] == 0, 210, 160).astype(np.uint8)
        return Image.fromarray(np.repeat(arr, 3, axis=2), mode="RGB")

    def render_canvas():
        if state["current"] is None:
            return
        canvas.update_idletasks()
        cw, ch = max(300, canvas.winfo_width()), max(300, canvas.winfo_height())
        im = state["current"]
        sc = min((cw - 20) / im.width, (ch - 20) / im.height, 1.0)
        dw, dh = max(1, int(im.width * sc)), max(1, int(im.height * sc))
        state["scale"] = sc
        state["ox"], state["oy"] = (cw - dw) // 2, (ch - dh) // 2

        bg = make_checkerboard(dw, dh)
        fg = im.resize((dw, dh), Image.LANCZOS)
        bg.paste(fg, (0, 0), fg)
        state["tk_img"] = ImageTk.PhotoImage(bg)
        canvas.delete("all")
        canvas.create_image(state["ox"], state["oy"], anchor="nw", image=state["tk_img"])

    def remove_at(px: int, py: int, save_undo: bool = True):
        if state["current"] is None:
            return
        base_img = state["current"] if save_undo else (state["history"][-1] if state["history"] else state["current"])
        if save_undo:
            state["history"].append(state["current"].copy())
            if len(state["history"]) > 15:
                state["history"].pop(0)

        arr = np.array(base_img, dtype=np.uint8)
        rgb = arr[:, :, :3].astype(np.int16)
        target = rgb[py, px]
        state["picked_rgb"] = tuple(int(v) for v in target)
        hex_c = f"#{target[0]:02X}{target[1]:02X}{target[2]:02X}"
        swatch.config(bg=hex_c, text=hex_c)

        dist = np.sqrt(np.sum((rgb - target) ** 2, axis=2))
        tol = float(tol_var.get())
        match = (dist <= tol).astype(np.uint8)

        if mode_var.get() == "flood":
            # Только связанная область от точки клика
            _, labels = cv2.connectedComponents(match, connectivity=8)
            seed_label = labels[py, px]
            mask_remove = (labels == seed_label).astype(np.uint8) * 255 if seed_label != 0 else np.zeros_like(match)
        else:
            mask_remove = match * 255

        feather = int(feather_var.get())
        if feather > 0:
            k = feather * 2 + 1
            mask_remove = cv2.GaussianBlur(mask_remove, (k, k), 0)

        new_alpha = np.clip(arr[:, :, 3].astype(np.int16) - mask_remove.astype(np.int16), 0, 255).astype(np.uint8)
        arr[:, :, 3] = new_alpha
        state["current"] = Image.fromarray(arr, mode="RGBA")
        render_canvas()

    def on_canvas_click(event):
        if state["current"] is None:
            return
        px = int((event.x - state["ox"]) / state["scale"])
        py = int((event.y - state["oy"]) / state["scale"])
        if 0 <= px < state["current"].width and 0 <= py < state["current"].height:
            state["last_click"] = (px, py)
            remove_at(px, py, save_undo=True)

    def reapply_last(_=None):
        if state["last_click"] is not None and state["history"]:
            px, py = state["last_click"]
            remove_at(px, py, save_undo=False)

    def pick_image():
        p = filedialog.askopenfilename(title="Select Photo", filetypes=[("Images", "*.png *.jpg *.jpeg *.webp *.bmp"), ("All", "*.*")])
        if not p:
            return
        im = Image.open(p).convert("RGBA")
        state["path"], state["orig"], state["current"] = p, im.copy(), im
        state["history"].clear()
        state["last_click"] = None
        render_canvas()

    def undo():
        if state["history"]:
            state["current"] = state["history"].pop()
            state["last_click"] = None
            render_canvas()

    def reset_img():
        if state["orig"] is not None:
            state["current"] = state["orig"].copy()
            state["history"].clear()
            state["last_click"] = None
            render_canvas()

    def save_png():
        if state["current"] is None:
            messagebox.showwarning("WinFictio", "Load a photo first!")
            return
        sp = filedialog.asksaveasfilename(
            title="Save Transparent PNG",
            initialfile=f"{Path(state['path']).stem}_nobg.png",
            defaultextension=".png",
            filetypes=[("PNG Transparent", "*.png")],
        )
        if sp:
            state["current"].save(sp, format="PNG")
            messagebox.showinfo("WinFictio", f"Saved transparent PNG:\n{sp}")

    canvas.bind("<Button-1>", on_canvas_click)

    tk.Label(right_f, text="Eyedropper BG Remover", bg="#210A10", fg="#FF1E42", font=("Segoe UI", 12, "bold")).pack(anchor="w", pady=(0, 8))
    tk.Button(right_f, text="📂 Load Photo", bg="#361019", fg="#FFF0F3", font=("Segoe UI", 10, "bold"), relief="flat", pady=6, command=pick_image).pack(fill="x", pady=(0, 10))
    tk.Label(right_f, text="Click anywhere on the image\nto sample & remove that color.", bg="#210A10", fg="#E6B8C2", font=("Segoe UI", 8), justify="left").pack(anchor="w", pady=(0, 10))

    swatch = tk.Label(right_f, text="No color picked", bg="#140609", fg="#FFF0F3", font=("Segoe UI", 9, "bold"), pady=6)
    swatch.pack(fill="x", pady=(0, 10))

    tk.Label(right_f, text="Mode:", bg="#210A10", fg="#FF8FA3", font=("Segoe UI", 9, "bold")).pack(anchor="w")
    tk.Radiobutton(right_f, text="Connected Area (Flood Fill)", variable=mode_var, value="flood", bg="#210A10", fg="#FFF0F3", selectcolor="#361019", activebackground="#210A10", command=reapply_last).pack(anchor="w")
    tk.Radiobutton(right_f, text="All Similar Pixels (Global)", variable=mode_var, value="global", bg="#210A10", fg="#FFF0F3", selectcolor="#361019", activebackground="#210A10", command=reapply_last).pack(anchor="w", pady=(0, 10))

    tk.Label(right_f, text="Color Tolerance (Допуск):", bg="#210A10", fg="#FF8FA3", font=("Segoe UI", 9)).pack(anchor="w")
    tk.Scale(right_f, from_=1, to=150, orient="horizontal", variable=tol_var, bg="#210A10", fg="#FFF0F3", troughcolor="#361019", highlightthickness=0, command=reapply_last).pack(fill="x", pady=(0, 8))

    tk.Label(right_f, text="Edge Softness (Сглаживание):", bg="#210A10", fg="#FF8FA3", font=("Segoe UI", 9)).pack(anchor="w")
    tk.Scale(right_f, from_=0, to=12, orient="horizontal", variable=feather_var, bg="#210A10", fg="#FFF0F3", troughcolor="#361019", highlightthickness=0, command=reapply_last).pack(fill="x", pady=(0, 14))

    row_b = tk.Frame(right_f, bg="#210A10")
    row_b.pack(fill="x", pady=(0, 10))
    tk.Button(row_b, text="↶ Undo", bg="#361019", fg="#FFF0F3", relief="flat", pady=6, command=undo).pack(side="left", fill="x", expand=True, padx=(0, 4))
    tk.Button(row_b, text="↻ Reset", bg="#361019", fg="#FF8FA3", relief="flat", pady=6, command=reset_img).pack(side="right", fill="x", expand=True, padx=(4, 0))

    tk.Button(right_f, text="💾 Save PNG (No BG)", bg="#FF1E42", fg="#FFFFFF", font=("Segoe UI", 10, "bold"), relief="flat", pady=9, command=save_png).pack(fill="x")

    root.mainloop()


# ==============================================================================
# НОВАЯ ФУНКЦИЯ #25: КОНВЕРТЕР ВАЛЮТ ПО ЖИВОМУ КУРСУ (GUI)
# ==============================================================================
def feature_currency_converter():
    import tkinter as tk
    from tkinter import ttk, messagebox

    crimson_header(f"25. {t('m25')}")
    fallback = {"USD": 1.0, "EUR": 0.92, "RUB": 92.0, "UAH": 41.5, "KZT": 510.0, "CNY": 7.25, "GBP": 0.79, "BGN": 1.80, "TRY": 35.0, "BYN": 3.28, "PLN": 4.05, "JPY": 154.0}
    rates_data = {"rates": fallback, "updated": "Offline fallback"}

    def fetch_rates():
        for url in ("https://open.er-api.com/v6/latest/USD", "https://api.exchangerate-api.com/v4/latest/USD"):
            try:
                r = requests.get(url, timeout=8)
                r.raise_for_status()
                j = r.json()
                if "rates" in j:
                    rates_data["rates"] = j["rates"]
                    rates_data["updated"] = j.get("time_last_update_utc", datetime.datetime.now().strftime("%Y-%m-%d %H:%M"))
                    save_json(RATES_CACHE_FILE, rates_data)
                    return True
            except Exception:
                continue
        cached = load_json(RATES_CACHE_FILE, None)
        if cached and "rates" in cached:
            rates_data.update(cached)
        return False

    with console.status(f"[{C_SOFT}]Fetching live exchange rates...[/{C_SOFT}]", spinner="dots12", spinner_style=f"bold {C_PRIMARY}"):
        fetch_rates()

    popular = ["USD", "EUR", "RUB", "UAH", "KZT", "CNY", "BGN", "GBP", "TRY", "BYN", "PLN", "JPY", "CHF", "CAD", "AUD", "KRW"]
    all_codes = popular + sorted([c for c in rates_data["rates"].keys() if c not in popular])

    root = tk.Tk()
    root.title(f"WinFictio — {t('m25')}")
    root.geometry("560x430")
    root.configure(bg="#140609")
    root.resizable(False, False)

    tk.Label(root, text="Live Currency Converter", bg="#140609", fg="#FF1E42", font=("Segoe UI", 15, "bold")).pack(pady=(14, 2))
    upd_lbl = tk.Label(root, text=f"Updated: {rates_data['updated']}", bg="#140609", fg="#8E5A65", font=("Segoe UI", 8))
    upd_lbl.pack(pady=(0, 12))

    card = tk.Frame(root, bg="#210A10", padx=20, pady=18)
    card.pack(fill="x", padx=28)

    amt_var = tk.StringVar(value="100")
    from_var = tk.StringVar(value="USD")
    to_var = tk.StringVar(value="RUB")

    tk.Label(card, text="Amount:", bg="#210A10", fg="#FF8FA3", font=("Segoe UI", 9, "bold")).pack(anchor="w")
    amt_entry = tk.Entry(card, textvariable=amt_var, bg="#361019", fg="#FFF0F3", insertbackground="#FF1E42", font=("Segoe UI", 14, "bold"), relief="flat")
    amt_entry.pack(fill="x", ipady=6, pady=(4, 14))

    sel_row = tk.Frame(card, bg="#210A10")
    sel_row.pack(fill="x", pady=4)
    cb_from = ttk.Combobox(sel_row, textvariable=from_var, values=all_codes, width=12, font=("Segoe UI", 11, "bold"), state="readonly")
    cb_from.pack(side="left")

    def swap():
        a, b = from_var.get(), to_var.get()
        from_var.set(b)
        to_var.set(a)
        calc()

    tk.Button(sel_row, text="⇄", bg="#FF1E42", fg="#FFFFFF", font=("Segoe UI", 12, "bold"), relief="flat", width=4, command=swap).pack(side="left", padx=18)
    cb_to = ttk.Combobox(sel_row, textvariable=to_var, values=all_codes, width=12, font=("Segoe UI", 11, "bold"), state="readonly")
    cb_to.pack(side="left")

    res_lbl = tk.Label(card, text="—", bg="#210A10", fg="#FFF0F3", font=("Segoe UI", 20, "bold"))
    res_lbl.pack(pady=(18, 4))
    rate_lbl = tk.Label(card, text="", bg="#210A10", fg="#FF8FA3", font=("Segoe UI", 9))
    rate_lbl.pack()

    def calc(*_):
        try:
            val = float(amt_var.get().replace(",", ".").strip() or "0")
            rf = rates_data["rates"][from_var.get()]
            rt = rates_data["rates"][to_var.get()]
            converted = val * (rt / rf)
            unit = rt / rf
            res_lbl.config(text=f"{converted:,.4f} {to_var.get()}".rstrip("0").rstrip(".") if "." in f"{converted:,.4f}" else f"{converted:,.2f} {to_var.get()}")
            rate_lbl.config(text=f"1 {from_var.get()} = {unit:.6f} {to_var.get()}")
        except Exception:
            res_lbl.config(text="Invalid number")

    def refresh_online():
        ok = fetch_rates()
        upd_lbl.config(text=f"Updated: {rates_data['updated']}")
        calc()
        if not ok:
            messagebox.showwarning("WinFictio", "No internet — using cached rates.")

    amt_var.trace_add("write", calc)
    cb_from.bind("<<ComboboxSelected>>", calc)
    cb_to.bind("<<ComboboxSelected>>", calc)

    tk.Button(root, text="↻ Refresh Live Rates", bg="#361019", fg="#FF8FA3", font=("Segoe UI", 9, "bold"), relief="flat", padx=16, pady=7, command=refresh_online).pack(pady=16)
    calc()
    root.mainloop()


# ==============================================================================
# НОВАЯ ФУНКЦИЯ #26: КАЛЬКУЛЯТОР (ВСЕ ЗНАКИ / ДРОБИ / СТОЛБИК / ВЫХОД ПО \)
# ==============================================================================
def safe_eval_math(expr: str) -> float:
    expr = expr.replace("×", "*").replace("÷", "/").replace("^", "**").replace("π", "pi").replace("√", "sqrt")
    # Обрабатываем факториал вида 5! -> factorial(5)
    expr = re.sub(r"(\d+)\!", r"factorial(\1)", expr)

    allowed_funcs = {
        "sin": lambda x: math.sin(math.radians(x)),
        "cos": lambda x: math.cos(math.radians(x)),
        "tan": lambda x: math.tan(math.radians(x)),
        "sqrt": math.sqrt, "log": math.log10, "ln": math.log,
        "abs": abs, "factorial": math.factorial, "round": round,
    }
    allowed_names = {"pi": math.pi, "e": math.e}
    ops = {
        ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
        ast.Div: operator.truediv, ast.Pow: operator.pow, ast.Mod: operator.mod,
        ast.USub: operator.neg, ast.UAdd: operator.pos,
    }

    def _eval(node):
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.Name) and node.id in allowed_names:
            return allowed_names[node.id]
        if isinstance(node, ast.UnaryOp) and type(node.op) in ops:
            return ops[type(node.op)](_eval(node.operand))
        if isinstance(node, ast.BinOp) and type(node.op) in ops:
            return ops[type(node.op)](_eval(node.left), _eval(node.right))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in allowed_funcs:
            return allowed_funcs[node.func.id](*[_eval(a) for a in node.args])
        raise ValueError("Unsupported expression")

    return _eval(ast.parse(expr, mode="eval").body)


def format_column_solution(a_raw: str, op: str, b_raw: str) -> str:
    """Генерирует школьное решение в столбик (+, -, *, ÷ уголком)."""
    a_s = a_raw.strip().replace(",", ".")
    b_s = b_raw.strip().replace(",", ".")
    try:
        da, db = Decimal(a_s), Decimal(b_s)
    except InvalidOperation:
        return "Error: enter valid numbers (e.g. 1256 and 12)."

    if op == "+":
        res = da + db
        # Выравниваем по десятичной точке
        sa, sb, sr = str(da), str(db), str(res)
        dec_len = max((len(x.split(".")[1]) if "." in x else 0) for x in (sa, sb, sr))
        if dec_len > 0:
            fmt = lambda x: f"{x:.{dec_len}f}"
            sa, sb, sr = fmt(da), fmt(db), fmt(res)
        w = max(len(sa), len(sb), len(sr)) + 2
        # Вычисляем переносы для целых положительных
        carry_line = ""
        if da >= 0 and db >= 0 and "." not in sa and "." not in sb:
            carry = 0
            carries = [" "] * w
            ra, rb = sa.rjust(w), sb.rjust(w)
            for idx in range(w - 1, 0, -1):
                da_c = int(ra[idx]) if ra[idx].isdigit() else 0
                db_c = int(rb[idx]) if rb[idx].isdigit() else 0
                s = da_c + db_c + carry
                carry = s // 10
                if carry and idx - 1 >= 0:
                    carries[idx - 1] = "1"
            if any(c != " " for c in carries):
                carry_line = "".join(carries) + "\n"
        return f"{carry_line}  {sa.rjust(w - 2)}\n+ {sb.rjust(w - 2)}\n{'─' * w}\n  {sr.rjust(w - 2)}"

    if op == "-":
        neg_prefix = ""
        if da < db and da >= 0 and db >= 0:
            da, db = db, da
            neg_prefix = "(a < b ⇒ вычитаем b - a и ставим знак «−»)\n\n"
        res = da - db
        sa, sb, sr = str(da), str(db), str(res)
        dec_len = max((len(x.split(".")[1]) if "." in x else 0) for x in (sa, sb, sr))
        if dec_len > 0:
            fmt = lambda x: f"{x:.{dec_len}f}"
            sa, sb, sr = fmt(da), fmt(db), fmt(res)
        w = max(len(sa), len(sb), len(sr)) + 2
        final_sign = f"Ответ: -{sr}" if neg_prefix else ""
        return f"{neg_prefix}  {sa.rjust(w - 2)}\n- {sb.rjust(w - 2)}\n{'─' * w}\n  {sr.rjust(w - 2)}" + (f"\n\n{final_sign}" if final_sign else "")

    if op == "*":
        sign = "-" if (da < 0) ^ (db < 0) else ""
        da_abs, db_abs = abs(da), abs(db)
        dec_a = len(str(da_abs).split(".")[1]) if "." in str(da_abs) else 0
        dec_b = len(str(db_abs).split(".")[1]) if "." in str(db_abs) else 0
        ia = int(str(da_abs).replace(".", ""))
        ib = int(str(db_abs).replace(".", ""))
        prod_int = ia * ib
        prod_final = da * db

        sa, sb = str(da_abs), str(db_abs)
        sp_final = str(prod_final)
        digits_b = str(ib)
        partials = []
        for shift, ch in enumerate(reversed(digits_b)):
            d = int(ch)
            partials.append((str(ia * d), shift))

        w = max(len(sa), len(sb), len(str(prod_int)), len(sp_final)) + 3
        lines = [f"  {sa.rjust(w - 2)}", f"× {sb.rjust(w - 2)}", "─" * w]
        if len(partials) > 1:
            for idx, (val, sh) in enumerate(partials):
                pref = "+ " if idx == len(partials) - 1 else "  "
                lines.append(pref + (val + " " * sh).rjust(w - 2))
            lines.append("─" * w)
        lines.append(f"  {(sign + str(abs(prod_final))).rjust(w - 2)}")
        if dec_a + dec_b > 0:
            lines.append(f"\n(Знаков после запятой: {dec_a} + {dec_b} = {dec_a + dec_b})")
        return "\n".join(lines)

    if op == "/":
        if db == 0:
            return "Error: Division by zero!"
        # Деление уголком для целых чисел (или переносим запятую при дробных)
        scale = max((len(x.split(".")[1]) if "." in x else 0) for x in (str(abs(da)), str(abs(db))))
        mul = 10 ** scale
        sign = "-" if (da < 0) ^ (db < 0) else ""
        dividend = int(abs(da) * mul)
        divisor = int(abs(db) * mul)
        s_div = str(dividend)
        s_dvs = str(divisor)

        q_int, rem_final = divmod(dividend, divisor)
        q_str = f"{sign}{q_int}" + (f" (ост. {rem_final})" if rem_final else "")

        left_col = max(len(s_div) + 2, 8)
        left_lines = [f" {s_div}"]
        cur = 0
        started = False

        for i, ch in enumerate(s_div):
            cur = cur * 10 + int(ch)
            if cur >= divisor:
                started = True
                q_digit = cur // divisor
                sub = q_digit * divisor
                if len(left_lines) > 1:
                    left_lines.append(str(cur).rjust(i + 2))
                left_lines.append(("-" + str(sub)).rjust(i + 2))
                bar_len = max(len(str(cur)), len(str(sub)))
                left_lines.append(("─" * bar_len).rjust(i + 2))
                cur -= sub
            elif started and i == len(s_div) - 1:
                pass

        if started:
            left_lines.append(str(cur).rjust(len(s_div) + 1))
        else:
            left_lines.append(("-0").rjust(len(s_div) + 1))
            left_lines.append(("─" * len(s_div)).rjust(len(s_div) + 1))
            left_lines.append(s_div.rjust(len(s_div) + 1))

        while len(left_lines) < 3:
            left_lines.append("")

        right_lines = [f" {s_dvs}", "─" * (max(len(s_dvs), len(q_str)) + 2), f" {q_str}"]
        out = []
        for idx, ll in enumerate(left_lines):
            if idx < 3:
                out.append(f"{ll.ljust(left_col)}│{right_lines[idx]}")
            else:
                out.append(ll)
        if scale > 0:
            out.append(f"\n(Запятая перенесена на {scale} зн. -> {dividend} ÷ {divisor})")
        if rem_final:
            out.append(f"Десятичный ответ: {sign}{float(dividend / divisor):.6f}".rstrip("0").rstrip("."))
        return "\n".join(out)

    return "Unknown operator"


def parse_fraction_input(raw: str) -> Fraction:
    s = raw.strip().replace(",", ".")
    if " " in s and "/" in s:
        whole_s, frac_s = s.split(None, 1)
        w = int(whole_s)
        f = Fraction(frac_s)
        return Fraction(w, 1) - f if w < 0 else Fraction(w, 1) + f
    return Fraction(s)


def feature_calculator():
    import tkinter as tk

    crimson_header(f"26. {t('m26')}")
    root = tk.Tk()
    root.title("WinFictio — Crimson Calculator  [ Press \\ to close ]")
    root.geometry("540x600")
    root.configure(bg="#140609")
    root.resizable(False, False)

    # Глобальное закрытие по клавише \ (на любой раскладке: char=='\\' или keycode==220)
    def on_key_close(event):
        if event.char == "\\" or event.keycode == 220:
            root.destroy()
            return "break"

    root.bind_all("<KeyPress>", on_key_close)

    # Верхняя панель режимов
    top = tk.Frame(root, bg="#1F090E", pady=8, padx=10)
    top.pack(fill="x")
    tk.Label(top, text="WinFictio Calc", bg="#1F090E", fg="#FF1E42", font=("Segoe UI", 12, "bold")).pack(side="left")
    tk.Label(top, text="[ \\ ] Close", bg="#1F090E", fg="#8E5A65", font=("Segoe UI", 9, "bold")).pack(side="right")

    tab_bar = tk.Frame(root, bg="#140609", pady=6)
    tab_bar.pack(fill="x", padx=12)

    body = tk.Frame(root, bg="#140609")
    body.pack(fill="both", expand=True, padx=12, pady=(0, 12))

    # --- 1. ИНЖЕНЕРНЫЙ / СТАНДАРТНЫЙ РЕЖИМ (ВСЕ ЗНАКИ) ---
    f_std = tk.Frame(body, bg="#140609")
    expr_var = tk.StringVar()
    std_entry = tk.Entry(f_std, textvariable=expr_var, bg="#210A10", fg="#FFF0F3", insertbackground="#FF1E42", font=("Consolas", 18, "bold"), relief="flat", justify="right")
    std_entry.pack(fill="x", ipady=12, pady=(4, 4))
    std_res = tk.Label(f_std, text="0", bg="#140609", fg="#FF8FA3", font=("Consolas", 14, "bold"), anchor="e")
    std_res.pack(fill="x", pady=(0, 8))

    def std_press(val):
        if val == "C":
            expr_var.set("")
            std_res.config(text="0")
        elif val == "⌫":
            expr_var.set(expr_var.get()[:-1])
        elif val == "=":
            try:
                ans = safe_eval_math(expr_var.get())
                txt = str(int(ans)) if isinstance(ans, float) and ans.is_integer() else f"{ans:.10g}"
                std_res.config(text=f"= {txt}")
                expr_var.set(txt)
            except Exception as e:
                std_res.config(text=f"Err: {e}")
        else:
            expr_var.set(expr_var.get() + val)

    btn_rows = [
        ["sin(", "cos(", "tan(", "log(", "ln("],
        ["√(", "^", "!", "π", "e"],
        ["(", ")", "%", "abs(", "C"],
        ["7", "8", "9", "÷", "⌫"],
        ["4", "5", "6", "×", "1/("],
        ["1", "2", "3", "-", "+"],
        ["0", ".", "00", "=", ""],
    ]
    grid_f = tk.Frame(f_std, bg="#140609")
    grid_f.pack(fill="both", expand=True)
    for r, row in enumerate(btn_rows):
        grid_f.rowconfigure(r, weight=1)
        for c, lbl in enumerate(row):
            grid_f.columnconfigure(c, weight=1)
            if not lbl:
                continue
            bg = "#FF1E42" if lbl == "=" else ("#4A1220" if lbl in ("C", "⌫") else ("#2A0C14" if lbl.isdigit() or lbl in (".", "00") else "#1E080E"))
            fg = "#FFFFFF" if lbl == "=" else ("#FF8FA3" if not lbl.isdigit() else "#FFF0F3")
            tk.Button(grid_f, text=lbl, bg=bg, fg=fg, activebackground="#DC143C", font=("Segoe UI", 11, "bold"), relief="flat", command=lambda v=lbl: std_press(v)).grid(row=r, column=c, sticky="nsew", padx=3, pady=3)

    # --- 2. РЕЖИМ ДРОБЕЙ ---
    f_frac = tk.Frame(body, bg="#140609")
    tk.Label(f_frac, text="Fraction Calculator (e.g. 1/3, 2 1/4, 0.5)", bg="#140609", fg="#FF8FA3", font=("Segoe UI", 10, "bold")).pack(pady=(6, 10))
    fr_row = tk.Frame(f_frac, bg="#210A10", padx=12, pady=12)
    fr_row.pack(fill="x")
    fr_a = tk.Entry(fr_row, bg="#361019", fg="#FFF0F3", insertbackground="#FF1E42", font=("Consolas", 14, "bold"), relief="flat", width=11, justify="center")
    fr_a.insert(0, "1/3")
    fr_a.pack(side="left", ipady=6)
    fr_op = tk.StringVar(value="+")
    om_f = tk.OptionMenu(fr_row, fr_op, "+", "-", "×", "÷")
    om_f.config(bg="#FF1E42", fg="#FFFFFF", highlightthickness=0, relief="flat", font=("Segoe UI", 12, "bold"))
    om_f["menu"].config(bg="#210A10", fg="#FFF0F3")
    om_f.pack(side="left", padx=12)
    fr_b = tk.Entry(fr_row, bg="#361019", fg="#FFF0F3", insertbackground="#FF1E42", font=("Consolas", 14, "bold"), relief="flat", width=11, justify="center")
    fr_b.insert(0, "1/6")
    fr_b.pack(side="left", ipady=6)

    fr_out = tk.Text(f_frac, bg="#1A070C", fg="#FFF0F3", font=("Consolas", 12), relief="flat", padx=14, pady=12, height=14)
    fr_out.pack(fill="both", expand=True, pady=12)

    def calc_fractions():
        fr_out.delete("1.0", tk.END)
        try:
            a, b, op = parse_fraction_input(fr_a.get()), parse_fraction_input(fr_b.get()), fr_op.get()
            steps = [f"A = {a.numerator}/{a.denominator}   |   B = {b.numerator}/{b.denominator}\n"]
            if op in ("+", "-"):
                lcm = math.lcm(a.denominator, b.denominator)
                na, nb = a.numerator * (lcm // a.denominator), b.numerator * (lcm // b.denominator)
                res = a + b if op == "+" else a - b
                steps.append(f"Общий знаменатель (НОК): {lcm}")
                steps.append(f"= ({na} {op} {nb}) / {lcm} = {na + nb if op == '+' else na - nb}/{lcm}")
            elif op == "×":
                res = a * b
                steps.append(f"= ({a.numerator} × {b.numerator}) / ({a.denominator} × {b.denominator}) = {a.numerator*b.numerator}/{a.denominator*b.denominator}")
            else:
                res = a / b
                steps.append(f"Переворачиваем вторую дробь: {a.numerator}/{a.denominator} × {b.denominator}/{b.numerator}")
                steps.append(f"= {a.numerator*b.denominator}/{a.denominator*b.numerator}")

            steps.append(f"\nСокращённая дробь:  {res.numerator}/{res.denominator}" if res.denominator != 1 else f"\nЦелое число:  {res.numerator}")
            if abs(res.numerator) > res.denominator and res.denominator != 1:
                w = int(res.numerator / res.denominator)
                rem = abs(res.numerator) - abs(w) * res.denominator
                steps.append(f"Смешанное число:    {w} {rem}/{res.denominator}")
            steps.append(f"Десятичная форма:   {float(res):.8f}".rstrip("0").rstrip("."))
            fr_out.insert("1.0", "\n".join(steps))
        except Exception as e:
            fr_out.insert("1.0", f"Error: {e}")

    tk.Button(fr_row, text="=", bg="#FF1E42", fg="#FFFFFF", font=("Segoe UI", 12, "bold"), relief="flat", width=5, command=calc_fractions).pack(side="right")

    # --- 3. РЕЖИМ РЕШЕНИЯ В СТОЛБИК ---
    f_col = tk.Frame(body, bg="#140609")
    tk.Label(f_col, text="Column Arithmetic (Решение в столбик)", bg="#140609", fg="#FF8FA3", font=("Segoe UI", 10, "bold")).pack(pady=(6, 10))
    cl_row = tk.Frame(f_col, bg="#210A10", padx=12, pady=12)
    cl_row.pack(fill="x")
    cl_a = tk.Entry(cl_row, bg="#361019", fg="#FFF0F3", insertbackground="#FF1E42", font=("Consolas", 14, "bold"), relief="flat", width=11, justify="center")
    cl_a.insert(0, "1256")
    cl_a.pack(side="left", ipady=6)
    cl_op = tk.StringVar(value="/")
    om_c = tk.OptionMenu(cl_row, cl_op, "+", "-", "*", "/")
    om_c.config(bg="#FF1E42", fg="#FFFFFF", highlightthickness=0, relief="flat", font=("Segoe UI", 12, "bold"))
    om_c["menu"].config(bg="#210A10", fg="#FFF0F3")
    om_c.pack(side="left", padx=12)
    cl_b = tk.Entry(cl_row, bg="#361019", fg="#FFF0F3", insertbackground="#FF1E42", font=("Consolas", 14, "bold"), relief="flat", width=11, justify="center")
    cl_b.insert(0, "12")
    cl_b.pack(side="left", ipady=6)

    cl_out = tk.Text(f_col, bg="#1A070C", fg="#FFD6DE", font=("Consolas", 13), relief="flat", padx=18, pady=14)
    cl_out.pack(fill="both", expand=True, pady=12)

    def calc_column():
        cl_out.delete("1.0", tk.END)
        cl_out.insert("1.0", format_column_solution(cl_a.get(), cl_op.get(), cl_b.get()))

    tk.Button(cl_row, text="Solve", bg="#FF1E42", fg="#FFFFFF", font=("Segoe UI", 11, "bold"), relief="flat", padx=12, command=calc_column).pack(side="right")

    # Переключение вкладок
    tabs = [("Math / Scientific", f_std), ("Fractions (Дроби)", f_frac), ("Column (В столбик)", f_col)]
    tab_btns = []

    def switch_tab(idx):
        for i, (_, frame) in enumerate(tabs):
            frame.pack_forget()
            tab_btns[i].config(bg="#FF1E42" if i == idx else "#2A0C14", fg="#FFFFFF" if i == idx else "#FF8FA3")
        tabs[idx][1].pack(fill="both", expand=True)

    for i, (label, _) in enumerate(tabs):
        b = tk.Button(tab_bar, text=label, font=("Segoe UI", 9, "bold"), relief="flat", pady=6, command=lambda idx=i: switch_tab(idx))
        b.pack(side="left", fill="x", expand=True, padx=3)
        tab_btns.append(b)

    switch_tab(0)
    calc_fractions()
    calc_column()
    root.mainloop()


# ==============================================================================
# ГЛАВНОЕ АЛОЕ МЕНЮ (26 ФУНКЦИЙ)
# ==============================================================================
BANNER = r"""
 __        ___       _____ _      _   _
 \ \      / (_)_ __ |  ___(_) ___| |_(_) ___
  \ \ /\ / /| | '_ \| |_  | |/ __| __| |/ _ \
   \ V  V / | | | | |  _| | | (__| |_| | (_) |
    \_/\_/  |_|_| |_|_|   |_|\___|\__|_|\___/
"""


def render_menu():
    os.system("cls")
    admin_badge = f"[bold {C_PRIMARY}]{t('admin')}[/bold {C_PRIMARY}]" if is_admin() else f"[{C_SOFT}]{t('user')}[/{C_SOFT}]"
    lang_badge = f"[bold {C_SOFT}]{LANG_NAMES[get_lang()]}[/bold {C_SOFT}]"
    guard_badge = f"[bold #2ECC71]GUARD ON[/bold #2ECC71]" if get_guard_pid() else f"[{C_DIM}]GUARD OFF[/{C_DIM}]"

    console.print(
        Panel(
            Align.center(
                f"[bold {C_PRIMARY}]{BANNER}[/bold {C_PRIMARY}]\n"
                f"[{C_SOFT}]{t('subtitle')}[/{C_SOFT}]\n"
                f"[{C_DIM}]{t('rights')}:[/{C_DIM}] {admin_badge}  |  [{C_DIM}]Lang:[/{C_DIM}] {lang_badge}  |  {guard_badge}"
            ),
            border_style=C_PRIMARY, box=box.DOUBLE,
        )
    )

    grid = Table(box=box.ROUNDED, border_style=C_CRIMSON, expand=True, show_header=True, header_style=f"bold {C_SOFT}")
    grid.add_column("№", style=f"bold {C_PRIMARY}", width=4, justify="center")
    grid.add_column(t("col_tools"), style=C_TEXT)
    grid.add_column("№", style=f"bold {C_PRIMARY}", width=4, justify="center")
    grid.add_column(t("col_sys"), style=C_TEXT)

    for i in range(1, 14):
        grid.add_row(str(i), t(f"m{i}"), str(i + 13), t(f"m{i + 13}"))

    console.print(grid)
    console.print(Align.center(f"[{C_DIM}]{t('exit_hint')}[/{C_DIM}]"))


def main():
    if len(sys.argv) >= 2:
        mode = sys.argv[1]
        if mode == "--fake-error" and len(sys.argv) >= 3:
            worker_fake_error(sys.argv[2]); return
        elif mode == "--logger" and len(sys.argv) >= 3:
            worker_process_logger(sys.argv[2]); return
        elif mode == "--pin-media" and len(sys.argv) >= 3:
            worker_pin_media(sys.argv[2]); return
        elif mode == "--ask-pwd" and len(sys.argv) >= 4:
            worker_ask_password(sys.argv[2], sys.argv[3]); return
        elif mode in ("--app-guard", "--app-guard-v2", "--app-guard-v3"):
            worker_app_guard(); return

    os.system("chcp 65001 >nul")
    os.system(f"title {APP_NAME} By Colabichas")

    if not CONFIG_FILE.exists():
        set_lang("en")

    # Всегда поднимаем независимый фоновый Guard v3, если есть защищённые приложения
    if load_json(BLOCKED_APPS_FILE, []):
        ensure_app_guard_running()

    run_splash_screen()

    actions = {
        "1": feature_fake_errors,
        "2": feature_shutdown,
        "3": feature_download_html,
        "4": feature_process_logger,
        "5": feature_pin_media,
        "6": feature_site_blocker,
        "7": feature_change_cursor,
        "8": feature_change_date,
        "9": feature_reset_date,
        "10": feature_app_blocker,
        "11": feature_system_specs,
        "12": lambda: feature_crypto(decrypt=False),
        "13": lambda: feature_crypto(decrypt=True),
        "14": feature_remove_onedrive,
        "15": feature_windows_version,
        "16": feature_change_dns,
        "17": feature_process_controller,
        "18": feature_exe_inspector,
        "19": feature_language_settings,
        "20": relaunch_as_admin,
        "21": feature_image_converter,
        "22": feature_audio_converter,
        "23": feature_photo_quality,
        "24": feature_bg_remover,
        "25": feature_currency_converter,
        "26": feature_calculator,
    }

    while True:
        render_menu()
        choice = Prompt.ask(f"\n[bold {C_PRIMARY}]{t('prompt_action')}[/bold {C_PRIMARY}]").strip().lower()
        if choice == "0":
            console.print(f"[{C_SOFT}]{t('bye')}[/{C_SOFT}]")
            break
        elif choice in actions:
            try:
                actions[choice]()
            except KeyboardInterrupt:
                console.print(f"\n[{C_SOFT}]{t('cancelled')}[/{C_SOFT}]")
                time.sleep(0.6)
            except Exception as e:
                console.print(f"[bold {C_PRIMARY}]{t('error')}:[/bold {C_PRIMARY}] {e}")
                pause()
        else:
            console.print(f"[{C_PRIMARY}]{t('invalid_choice')}[/{C_PRIMARY}]")
            time.sleep(0.5)


if __name__ == "__main__":
    main()