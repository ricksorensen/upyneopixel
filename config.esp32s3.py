_IP_ADDR = "192.168.1.178"
_LONG_DUR = 600
_TWINK_DUR = 100
_NUM_PIX = 300
_HAN_DUR = 100
_NEOPIN = 1  # XIAO Pin1   C3 GPIO2   S3 GPIO1
_USE_NETWORK = True
_WAIT_NO_CONNECT = 120  # 7200  # 2 hours
_USE_DATE = None  # (2024, 10, 31)  # (2024, 12, 10)
_TEMP_CORRECT = 20
_SWAPRGB = False
_TEMP_PIN = 43  # xiao pin 7: esp32c3 GPIO21 S3 GPIO43
_LDR_TEMT6000 = True
_LDR_PIN = 3  # xiao pin 3: esp32c3 GPIO04    S3 GPIO3
_LDR_DARKUV = 1100000  # 1100000 for dark # microvolt to define on dark level
_LDR_TURNON = 60000
_LDR_TWILIGHT = 70000
_TEMT_DARKUV = 50000
_TEMT_TURNON = 60000
_TEMT_TWILIGHT = 200000
_LDR_REPORT = True
_LDR_LIGHTNING = 2200000

# If True, use LDR to determine on/off
#    False, use TOD to determing on/off
_DAYNIGHT_ON = True
_DEFAULT_BRIGHT = None

_DEEPSLEEP = 0.5  # check every 30 minutes
_DSLEEP_START = 17  # Time to wake from sleep , fractional hour, local STANDARD time
_DSLEEP_STOP = 23
_RANDOM_RATIO = None
_USEBITBANG = False
_DEBUG = False
_LOGLEVEL = 30  # 10 is debug, 20 is info, 30 warn,40 error, 50 critical
_SUFFIX = "178s3"

# effects
# FF: Fireflies
# FFNUM=nfireflies
# RAND: Random colors
# TEMP: show temp
# FWORK: use fireworks
# LIGHTNING: enable lightning effect
_FIRETOP = None
_EVERYDAY_OPT = "FFNUM=15, RAINBOW, FWORK"
_FLOW_DELAY = 0.04
_CHRISTMAS_OPT = "FFNUM=15, TWINKLE, STREAM"

# _EVERYDAY_OPT = "FWORK"

# Halloween
_EYEGAP = 2
_NEYES = 8
_FLYRATE = 1.25  # seconds
_RAINBOW_STEP = 1  # pixels
_RAINBOW_DLY = 0.05  # secs
_RAINBOW_GAP = 5  # pixels
