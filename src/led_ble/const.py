# Re-exported for backwards compatibility. const.py previously defined its own
# CharacteristicMissingError that shadowed the real one in exceptions.py, causing
# an exception-identity mismatch for anyone importing it from here. Re-exporting
# the canonical class keeps `from led_ble.const import CharacteristicMissingError`
# working *and* pointing at the exception the library actually raises.
from .exceptions import CharacteristicMissingError  # noqa: F401

BASE_UUID_FORMAT = "0000{}-0000-1000-8000-00805f9b34fb"

# "ff01" - 0x97 socket - LEDnetWF010097DAB37A, LEDnetWF01001C49D272
# "ffd4" - Triones:B30200000459C - legacy


STATE_COMMAND = b"\xef\x01\x77"


# "ffe5" potentially invalid, try last
POSSIBLE_WRITE_CHARACTERISTIC_UUIDS = [
    BASE_UUID_FORMAT.format(part) for part in ["ff01", "ffd5", "ffd9", "ffe9", "ffe5"]
]
POSSIBLE_READ_CHARACTERISTIC_UUIDS = [
    BASE_UUID_FORMAT.format(part) for part in ["ff02", "ffd0", "ffd4", "ffe0", "ffe4"]
]

# The preset pattern a controller reports while showing a static colour. Writing
# a colour or white level leaves any running effect, so the stored state must
# say so; otherwise ``effect`` keeps naming the old effect and
# ``set_brightness`` re-sends it. The next state notification replaces this
# with whatever the controller reports.
STATIC_PRESET_PATTERN = 0x41
