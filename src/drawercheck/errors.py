"""Expected application errors and their user-facing messages."""

import sqlite3

INVALID_MONEY = (
    "Invalid money value {value!r}. "
    "Use dollars with exactly two decimal places, such as 1250.75."
)
MONEY_OUT_OF_RANGE = (
    "Money value {value!r} is outside the supported range of integer cents."
)
SQLITE_TOO_OLD = (
    "SQLite 3.37.0 or newer is required; found {version}. "
    "Use a Python installation with a newer SQLite."
)
INVALID_ARGUMENTS = "Invalid command: {detail}. Run 'drawercheck --help' for usage."
IMPORT_VALIDATION = "{file_name}: line {line_number}, column {column}: {detail}"
EMPTY_CSV = "The file is empty or has no header."
MISSING_COLUMNS = "Missing required columns: {columns}."
EXTRA_COLUMNS = "Unexpected columns: {columns}."
DUPLICATE_HEADER = "Duplicate header columns: {columns}."
WRONG_ROW_WIDTH = "Expected {expected} columns; found {actual}."
MALFORMED_CSV = "Malformed CSV: {detail}."
INVALID_ENCODING = "Use UTF-8 encoding; this file contains invalid UTF-8 bytes."
REQUIRED_VALUE = "A value is required."
NONNEGATIVE_MONEY = "The amount must be zero or greater."
POSITIVE_MONEY = "The amount must be greater than zero."
INVALID_INTEGER = "Use a whole number that is zero or greater."
INTEGER_OUT_OF_RANGE = "The whole number is too large for SQLite integer storage."
INVALID_DATE = "Use a valid date in YYYY-MM-DD format."
INVALID_TIMESTAMP = "Use a valid local date and time in YYYY-MM-DDTHH:MM:SS format."
UNKNOWN_REFERENCE = (
    "Unknown {column} {value!r}. Add its matching record to the input CSVs."
)
UNKNOWN_DENOMINATION = (
    "Unknown denomination {value!r}. Use an allowed bill or coin value."
)
DUPLICATE_ROW = (
    "Duplicate record for {columns}: first on line {first}, repeated on line {second}."
)
RECORD_EXISTS = (
    "This record already exists. Import new records only, or use a fresh database."
)
RECORD_CONFLICT = "This record conflicts with existing data or a database constraint."
INVALID_DEMO_DAYS = (
    "Demo days must be a positive whole number within the supported date range."
)
EXPERIMENT_OUTPUT_EXISTS = (
    "Weekday experiment output {path} already exists. Choose a new --out directory."
)
FILE_ACCESS_ERROR = "Cannot access {path}: {detail}."
DATABASE_LOCKED = "Database is locked. Close other database commands and try again."
DATABASE_READ_ONLY = "Database is read-only. Choose a writable path with --db."
DATABASE_ERROR = (
    "Cannot use the database: {detail}. Check the path and file permissions."
)

DATABASE_INITIALIZED = "Database initialized: {path}"
DEMO_CREATED = "Demo data only: created {days} days for Demo Store #001 in {path}."
EXPERIMENT_CREATED = (
    "Demo data only: created the control, comparison, and scenario manifest in {path}."
)
FILE_IMPORTED = "{file_name}: imported {rows} rows."
FILE_GENERATED = "{file_name}: generated {rows} rows."
FILE_ALREADY_IMPORTED = "{file_name}: already imported; skipped."
CONFIG_MISSING = "Config {path} not found; using built-in example defaults."
CONFIG_INVALID = "Invalid config {path}. Use a valid UTF-8 TOML file."
CONFIG_NUMBER_OUT_OF_RANGE = (
    "Config {path} contains an out-of-range number. "
    "Check the integer size or exponent against the documented config limits."
)
CONFIG_SECTION = "Invalid config section {section!r}. Use a documented section."
CONFIG_KEY = "Unknown config setting {section}.{name}. Check config.toml."
CONFIG_INTEGER = (
    "Config {name} must be a nonnegative whole number within SQLite's integer range."
)
CONFIG_PERCENT = (
    "Config review_percent_of_cash_sales must be greater than 0 and at most 100, "
    "with at most six decimal places."
)
CONFIG_LAG = "Config max_lag_days must be a whole number from 0 through 31."
UNSAFE_TEXT = "Text contains an unsafe control or formatting character."
INVALID_IDENTIFIER = (
    "IDs and shift codes cannot contain line breaks or tabs, "
    "or start or end with whitespace."
)
CONFIG_THRESHOLDS = (
    "Config must satisfy within_tolerance_cents < warn_cents <= review_cents."
)
CONFIG_HISTORY = "Config repeat_short must satisfy 1 <= min_shifts <= window."
DATABASE_NOT_FOUND = "Database {path} not found. Run 'drawercheck import' first."
DATABASE_NOT_INITIALIZED = (
    "Database is not initialized for DrawerCheck. "
    "Run 'drawercheck import --dir data/demo' with the same --db path first."
)
NO_SHIFTS = "No shifts found. Import shift data before reconciliation."
NO_SHIFTS_IN_RANGE = "No shifts match the requested date range."
INVALID_RANGE_DATE = "Invalid {option} date {value!r}. Use YYYY-MM-DD."
REVERSED_RANGE = "The --from date must be on or before the --to date."
UNKNOWN_SHIFT = "Unknown shift code {shift_code!r}. Check the imported shift codes."
NOT_RECONCILED = "No flags found. Run `drawercheck reconcile` first."
RESULTS_OUTDATED = (
    "Saved results use an earlier review policy. Run 'drawercheck reconcile' again."
)
REPORT_DATE_CONFLICT = "Use --date alone, or use --from and/or --to for a report range."
REPORT_NOT_RECONCILED = NOT_RECONCILED + " First unreconciled date: {date}."
REPORT_OUTPUT_ERROR = (
    "Cannot write report {path}: {detail}. Choose a writable file path."
)
REPORT_DATABASE_OUTPUT = (
    "The report output must not replace the database or its SQLite sidecar files."
)
REPORT_MIXED_POLICIES = "Saved results use different settings. Run 'drawercheck reconcile' for the full range again."
DUPLICATE_DEPOSIT_REVIEW_LEADS = (
    "Saved results contain more than one deposit review lead for {date}. "
    "Run 'drawercheck reconcile' again, then retry the analysis."
)
REPORT_WRITTEN = "{format} report written: {path}"
RECONCILED = (
    "Reconciled {shifts} shifts from {start} to {end}; saved {flags} review flags."
)

WEB_TOO_LARGE = "The upload exceeds a size or file-count limit. Choose exactly seven CSV files, remove extra fields, and keep the whole request at or below 2 MiB."
WEB_MULTIPART = "Choose the seven CSV files and send them together as a file upload."
WEB_FIELDS = (
    "Only the seven CSV files are accepted. Remove extra form fields and URL options."
)
WEB_FILENAME = "Unexpected filename {name!r}. Choose only the seven required CSV filenames, without folder paths."
WEB_DUPLICATE = (
    "File {name!r} was selected more than once. Choose each required file once."
)
WEB_MISSING = "Missing files: {names}. Choose all seven required CSV files."
WEB_DEMO_BODY = "The sample demo does not accept uploaded files or query options. Run it again without attachments."
WEB_SHIFT_LIMIT = "This upload exceeds the 1,000-shift demo limit. Reduce the number of shifts and try again."
IMPORT_ROW_LIMIT = "{file_name} contains more than {limit:,} records."
WEB_ROW_LIMIT = IMPORT_ROW_LIMIT + " Reduce the dataset size and try again."
WEB_INVALID_CSV = "{file_name}: source line {line_number}, field {column}: {detail} Correct the file and upload all seven CSVs again."
WEB_CSV_HEADER = "{file_name}: source line {line_number}, the first row (column names): {detail} Correct the file and upload all seven CSVs again."
WEB_CSV_RECORD = "{file_name}: source line {line_number}: {detail} Correct the file and upload all seven CSVs again."
WEB_UNCLOSED_QUOTE = (
    "A quoted value is never closed. Check its opening and closing quote marks."
)
WEB_MALFORMED_CSV = (
    "The CSV format could not be read. Check the quotes and commas around each value."
)
WEB_LONG_CSV_VALUE = "A value is too long. Shorten it and save the file again."
CSV_VALUE_LENGTH = (
    "This value exceeds {limit} characters. Shorten it and save the file again."
)
CALCULATION_DETAIL_LIMIT = (
    "This run has too many related shift codes to prepare its details."
)
WEB_DETAIL_LIMIT = "This dataset has too many overlapping shifts or multiple closings for the same register and date. Reduce the number of shifts and try again."
WEB_RESPONSE_LIMIT = "These results contain too much detail for the hosted demo. Reduce the number of records or shorten text values and try again."
WEB_EMPTY = "No shift or bank-deposit records were found. Add fictional records to the CSV files and upload them again."
WEB_UNAVAILABLE = "The check could not be completed. Try the demo again or re-upload the seven CSV files."
WEB_BAD_REQUEST = (
    "The request could not be read. Select all seven CSV files and try again."
)
WEB_NOT_FOUND = "This page is unavailable. Start a new check."
WEB_METHOD = "This endpoint does not accept that request method. Start a new check."
WEB_NOTICE = "DEMO DATA ONLY: Use fictional records. Flags highlight records to review, not conclusions about staff. Results are not saved on the server."
WEB_HTTP_ERROR = "The request could not be completed. Start a new check."

# Checks made in the browser before sending. The page fills each {placeholder}.
WEB_CLIENT_MISSING = "Add {name} before running the check."
WEB_CLIENT_NEEDED = "Still needed: {names}."
WEB_CLIENT_FIX_FILES = "Fix the files marked Problem, then run the check again."
WEB_CLIENT_UNKNOWN_NAME = (
    "{name} was skipped because it is not one of the seven required CSV files."
)
WEB_CLIENT_RENAME = "{name} was skipped. Rename it to {expected} and add it again."
WEB_CLIENT_TOO_LARGE = (
    "The selected files total {size}, which exceeds the {limit} limit."
)
WEB_CLIENT_NETWORK = (
    "Unable to reach the demo server. Check your connection and try again."
)
WEB_CLIENT_TIMEOUT = (
    "The request timed out before the server responded. Try again in a moment."
)
WEB_CLIENT_DRAWER_REPORT = "Select whether a register report is available."
WEB_CLIENT_DRAWER_DROPS = "Select whether safe drops occurred during this shift."
WEB_CLIENT_DRAWER_ADD_DROP = "Enter each safe drop, or select No safe drops this shift."

# One manually entered drawer (M11). Field messages fill {label} or {what}.
DRAWER_REQUEST = (
    "Submit the drawer from the Close a drawer page as JSON without URL parameters."
)
DRAWER_TOO_LARGE = "The submitted form exceeds the size limit. Shorten long notes or IDs and try again."
DRAWER_SHAPE = "The request contained unexpected, missing, or duplicate fields. Reload the page and submit the drawer again."
DRAWER_FIX = "Review the fields highlighted below before checking again."
DRAWER_REQUIRED = "Enter {label}."
DRAWER_TOO_LONG = "{label} can be at most {limit} characters."
DRAWER_UNSAFE_TEXT = "{label} contains a hidden control character. Retype it."
DRAWER_IDENTIFIER = (
    "{label} cannot start or end with spaces, or contain tabs or line breaks."
)
DRAWER_DATE = "Enter {label} as a valid date (for example, 2026-11-02)."
DRAWER_TIME = "Enter {label} as a valid date and time (for example, 2026-11-02T20:00)."
DRAWER_TIMES_UNAVAILABLE = "Opening and closing times are required to check a drawer in this version. Enter them from the shift slip or register report."
DRAWER_MONEY = "Enter {label} as a two-decimal dollar amount without $ or commas (for example, 1316.40)."
DRAWER_MONEY_LIMIT = "{label} must be {limit} or less."
DRAWER_DROP_POSITIVE = (
    "Each safe drop must be greater than 0.00. Remove any unused drop rows."
)
DRAWER_COUNT = "Enter the {what} count as a whole number (0 if none)."
DRAWER_COUNT_LIMIT = "The count for {what} must be {limit:,} or less."
DRAWER_DROP_LIMIT = "Enter at most {limit} safe drops."
DRAWER_DROPS_UNAVAILABLE = "A safe drop log is required to check a drawer in this version. Confirm the log before selecting No safe drops."
DRAWER_RECOUNT_COUNT = "Recount: enter the {what} count as a whole number (0 if none)."
DRAWER_RECOUNT_LIMIT = "Recount: the count for {what} must be {limit:,} or less."
DRAWER_LABELS = {
    "business_date": "the business date",
    "register_id": "the register",
    "cashier_id": "the cashier ID",
    "opened_at": "the opening time",
    "closed_at": "the closing time",
    "opening_float": "the opening float",
    "cash_sales": "cash sales",
    "cash_refunds": "cash refunds",
    "paid_ins": "paid-ins",
    "paid_outs": "paid-outs",
    "amount": "the safe drop amount",
    "bag_number": "the bag number",
    "verifier_id": "the verifier ID",
    "variance_note": "the note",
}


def drawer_count_name(denomination_cents: int) -> str:
    """Name one bill or coin value in plain words for count messages."""
    if denomination_cents >= 100:
        return f"${denomination_cents // 100} bills"
    return f"{denomination_cents}-cent coins"


class WebInputError(Exception):
    """A web request needs correction before the checks can run."""


class DrawerCheckError(Exception):
    """An expected problem that can be explained without a traceback."""


class MoneyValidationError(DrawerCheckError, ValueError):
    """A dollar value cannot be represented as supported integer cents."""


class DatabaseVersionError(DrawerCheckError):
    """The installed SQLite is too old for STRICT tables."""


class UsageError(DrawerCheckError):
    """The command-line arguments are invalid."""


class ConfigError(DrawerCheckError, ValueError):
    """Example policies are malformed or internally inconsistent."""


class ReconciliationError(DrawerCheckError):
    """A calculation or explanation cannot run on the requested data."""


class CalculationLimitError(DrawerCheckError):
    """A caller's limit prevents expanding excessive shift relationships."""


class ImportValidationError(DrawerCheckError):
    """A CSV record is invalid, with its exact source location."""

    def __init__(
        self,
        file_name: str,
        line_number: int,
        column: str,
        detail: str,
        *,
        reason: str | None = None,
    ) -> None:
        """Store source details and build the shared validation message."""
        self.file_name = file_name
        self.line_number = line_number
        self.column = column
        self.detail = detail
        self.reason = reason
        super().__init__(
            IMPORT_VALIDATION.format(
                file_name=file_name,
                line_number=line_number,
                column=column,
                detail=detail,
            )
        )


class ImportRowLimitError(DrawerCheckError):
    """A caller's record limit was exceeded before the database was opened."""

    def __init__(self, file_name: str, limit: int) -> None:
        """Store the limited file and its maximum record count."""
        self.file_name = file_name
        self.limit = limit
        super().__init__(IMPORT_ROW_LIMIT.format(file_name=file_name, limit=limit))


class DrawerRequestError(DrawerCheckError):
    """A manual drawer request has the wrong shape, so no field can be named."""


class DrawerInputError(DrawerCheckError):
    """One or more manually entered drawer fields need correction."""

    def __init__(self, problems: tuple[tuple[str, str], ...]) -> None:
        """Store every (field, message) pair so the page can list them together."""
        self.problems = problems
        super().__init__(DRAWER_FIX)


def web_import_message(error: ImportValidationError) -> str:
    """Translate source locations and parser failures into plain web instructions."""
    details = {
        "unclosed_quote": WEB_UNCLOSED_QUOTE,
        "malformed_csv": WEB_MALFORMED_CSV,
        "long_csv_value": WEB_LONG_CSV_VALUE,
    }
    if error.column == "<header>":
        template = WEB_CSV_HEADER
    elif error.column in ("<row>", "<encoding>"):
        template = WEB_CSV_RECORD
    else:
        template = WEB_INVALID_CSV
    return template.format(
        file_name=error.file_name,
        line_number=error.line_number,
        column=error.column,
        detail=details.get(error.reason, error.detail),
    )


def database_error_message(error: sqlite3.DatabaseError) -> str:
    """Translate expected SQLite failures into plain-English CLI messages."""
    code = getattr(error, "sqlite_errorcode", 0) & 255
    detail = str(error)
    if (
        code in (sqlite3.SQLITE_BUSY, sqlite3.SQLITE_LOCKED)
        or "locked" in detail.lower()
    ):
        return DATABASE_LOCKED
    if (
        code == sqlite3.SQLITE_READONLY
        or "readonly" in detail.lower()
        or "read-only" in detail.lower()
    ):
        return DATABASE_READ_ONLY
    return DATABASE_ERROR.format(detail=detail)
