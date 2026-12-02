import gc
import logging
import random
import time

import config
import runleds
import simpfirefly
import twinkle

logger = logging.getLogger(__name__)


# time.localtime()/gmtime() are UTC
# machine.RTC().datetime(): yr,mon,day,dow,hr,min,sec,microsec
# time.localtime(): yr,mon,day,hr,min,sec,dow, doy
# [3] is hour of day, UTC assumed
# 22h is 16h CST (no UTC) 17h CDT
# 23h is 17h CST          18h CDT
def rjslocaltime(tzoff=-6):
    return time.localtime(time.time() + (tzoff * 3600))


class Holiday:
    def __init__(self, pix, *, date=None, dur=100, nrandom=None, bright=0.1):
        self.pix = pix
        self.dur = dur
        self.nrandom = nrandom
        self.isHoliday = False
        self.bright = bright
        if date is not None:
            self.chkdate(dt=date)

    def setHoliday(self, isHoliday):
        self.isHoliday = isHoliday

    def chkDate(self, dt=None, run=False, bright=None):
        return False

    def run(self):
        pass


class Hanukkah(Holiday):
    def __init__(self, pix, *, dur=100, nrandom=None, bright=0.1):
        self.ffnum = 0
        self.choices = []
        try:
            if "FF" in config._CHRISTMAS_OPT:
                self.ffnum = 20
                ifn = config._CHRISTMAS_OPT.find("FFNUM=")
                if ifn >= 0:
                    ife = ifn + config._CHRISTMAS_OPT[ifn:].find(",")
                    self.ffnum = int(config._CHRISTMAS_OPT[ifn + 6 : ife])
                self.choices.append("FF")
            if "TWIN" in config._CHRISTMAS_OPT:
                self.choices.append("TWINKLE")
            if "STRE" in config._CHRISTMAS_OPT:
                self.choices.append("STREAM")
        except AttributeError:
            self.ffnum = 0
        self.data = runleds.test_dataa(expscale=6, b=0.3, pixlen=len(pix), reverse=True)
        super().__init__(pix, dur=dur, nrandom=nrandom, bright=bright)
        self.twinkdata = twinkle.hanukkah_col

    def chkDate(self, dt=None, run=False, bright=None):
        if dt is None:
            dt = rjslocaltime()
        self.isHoliday = (dt[0] == 2026) and (dt[1] == 12) and (dt[2] == 4)
        if not self.isHoliday:
            self.isHoliday = (
                random.choice((True, False))
                and (dt[0] == 2026)
                and (dt[1] == 12)
                and (4 <= dt[2] < 12)
            )
        if self.isHoliday and run:
            self.run(bright=bright)
        return self.isHoliday

    def run(self, *, choice=None, bright=None):
        if bright is None:
            bright = self.bright
        if choice is None and len(self.choices) > 0:
            choice = random.choice(self.choices)
        if self.ffnum > 0 and choice == "FF":
            logger.warning(f"start christmas firefly {self.dur}")
            simpfirefly.run_flies(
                self.pix,
                num_flashes=self.ffnum,
                dur=self.dur,
                bright=bright,
                colors=simpfirefly._colorsbw,
            )

        elif choice == "STREAM":
            logger.warning(f"start hanukkah full {self.dur}")
            runleds.loop_led_time(
                self.pix,
                self.data,
                tdur_secs=self.dur,
                sclr=True,
                nrandom=self.nrandom,
                bright=bright,
            )
        else:
            logger.warning(f"start hanukkah twinkle {self.dur}")
            twinkle.doTwinkle(self.pix, self.twinkdata, tdur_sec=self.dur)
        gc.collect()


class Christmas(Holiday):
    def __init__(self, pix, *, dur=100, nrandom=None, bright=0.1, sf=None):
        # self.data = cbytes.hls_g_r_b_med if len(pix) > 75 else cbytes.hsv_g_r_b
        self.ffnum = 0
        self.choices = []
        try:
            if "FF" in config._CHRISTMAS_OPT:
                self.ffnum = 20
                ifn = config._CHRISTMAS_OPT.find("FFNUM=")
                if ifn >= 0:
                    ife = ifn + config._CHRISTMAS_OPT[ifn:].find(",")
                    self.ffnum = int(config._CHRISTMAS_OPT[ifn + 6 : ife])
                self.choices.append("FF")
            if "TWIN" in config._CHRISTMAS_OPT:
                self.choices.append("TWINKLE")
            if "STRE" in config._CHRISTMAS_OPT:
                self.choices.append("STREAM")
        except AttributeError:
            self.ffnum = 0
        self.data = (
            runleds.test_datab(
                expscale=15, b=0.25, pixlen=len(pix), ci=0, reverse=False
            )
            + [[1, 0, 0], [0, 0, 0], [0, 1, 0]]
            + runleds.test_datab(
                expscale=15, b=0.25, pixlen=len(pix), ci=1, reverse=False
            )[::-1]
        )

        if sf is not None:
            self.data = runleds.scale_pixels(self.data, sf)
        self.twinkdata = twinkle.christmas_col
        super().__init__(pix, dur=dur, nrandom=nrandom, bright=bright)

    def chkDate(self, dt=None, run=False, bright=None):
        if dt is None:
            dt = rjslocaltime()
        self.isHoliday = dt[1] == 12
        if self.isHoliday and run:
            self.run(bright=bright)
        return self.isHoliday

    def run(self, *, sf=None, bright=None, choice=None):
        if bright is None:
            bright = self.bright
        if choice is None and len(self.choices) > 0:
            choice = random.choice(self.choices)
        if self.ffnum > 0 and choice == "FF":
            logger.warning(f"start christmas firefly {self.dur}")
            simpfirefly.run_flies(
                self.pix,
                num_flashes=self.ffnum,
                dur=self.dur,
                bright=bright,
                colors=simpfirefly._colorsrg,
            )

        elif choice == "STREAM":
            logger.warning(f"start christmas full {self.dur}")
            runleds.loop_led_time(
                self.pix,
                self.data,
                tdur_secs=self.dur,
                sclr=True,
                nrandom=self.nrandom,
                bright=bright,
            )
        else:  # TWINKLE
            logger.warning(f"start christmas twinkle {self.dur}")
            twinkle.doTwinkle(self.pix, self.twinkdata, tdur_sec=self.dur)
        gc.collect()


class Valentine(Holiday):
    def __init__(self, pix, *, dur=100, nrandom=None, bright=0.1, sf=None):
        self.data = runleds.test_dataa(ci=0, expscale=6, b=0.25, pixlen=len(pix))
        self.twinkdata = twinkle.valentine_col
        super().__init__(pix, dur=dur, nrandom=nrandom, bright=bright)

    def chkDate(self, dt=None, run=False, bright=None):
        if dt is None:
            dt = rjslocaltime()
        self.isHoliday = (dt[1] == 2) and ((14 == dt[2]) or (13 == dt[2]))
        if self.isHoliday and run:
            self.run(bright=bright)
        return self.isHoliday

    def run(self, *, sf=None, bright=None, choice=None):
        if bright is None:
            bright = self.bright
        if choice is None:
            choice = random.choice([True, False])
        if choice:
            logger.warning(f"start valentine full {self.dur}")
            runleds.loop_led_time(
                self.pix,
                self.data,
                tdur_secs=self.dur,
                sclr=True,
                nrandom=self.nrandom,
                bright=bright,
            )
        else:
            logger.warning(f"start valentine twinkle {self.dur}")
            twinkle.doTwinkle(self.pix, self.twinkdata, tdur_sec=self.dur)
        gc.collect()


class SaintPatrick(Holiday):
    def __init__(self, pix, *, dur=100, nrandom=None, bright=0.1, sf=None):
        self.data = runleds.test_dataa(ci=1, expscale=6, b=0.25, pixlen=len(pix))
        self.twinkdata = twinkle.stpat_col
        super().__init__(pix, dur=dur, nrandom=nrandom, bright=bright)

    def chkDate(self, dt=None, run=False, bright=None):
        if dt is None:
            dt = rjslocaltime()
        self.isHoliday = (dt[1] == 3) and ((17 == dt[2]) or (16 == dt[2]))
        if self.isHoliday and run:
            self.run(bright=bright)
        return self.isHoliday

    def run(self, *, sf=None, bright=None, choice=None):
        if bright is None:
            bright = self.bright
        if choice is None:
            choice = random.choice([True, False])
        if choice:
            logger.warning(f"start st pattys full {self.dur}")
            runleds.loop_led_time(
                self.pix,
                self.data,
                tdur_secs=self.dur,
                sclr=True,
                nrandom=self.nrandom,
                bright=bright,
            )
        else:
            logger.warning(f"start st pattys twinkle {self.dur}")
            twinkle.doTwinkle(self.pix, self.twinkdata, tdur_sec=self.dur)
        gc.collect()


class NoDate(Holiday):
    def __init__(self, pix, *, dur=100, nrandom=None, bright=0.1, sf=None):
        self.twinkdata = twinkle.misc_col
        super().__init__(pix, dur=dur, nrandom=nrandom, bright=bright)

    def chkDate(self, dt=None, run=False, bright=None):
        self.isHoliday = (dt is None) or (dt[0] < 2024)
        if self.isHoliday and run:
            self.run()
        return self.isHoliday

    def run(self, *, sf=None, choice=None):
        logger.warning(f"start twinkle NoDate {self.dur}")
        twinkle.doTwinkle(self.pix, self.twinkdata, tdur_sec=self.dur)
        gc.collect()


class Birthday(Holiday):
    bdays = (
        (4, 11),  # Lucas
        (4, 24),  # Jo
        (5, 2),  # Rozzi
        (5, 3),  # Bess
        (6, 4),  # Marnee
        (6, 7),  # Dane
        (6, 24),  # Andrea
        (8, 7),  # Soren
        (8, 16),  # Olie
        (8, 29),  # Max
        (9, 26),  # Mendel
        (12, 18),  # Rick
        (12, 31),  # NYE
    )

    def __init__(self, pix, *, dur=100, nrandom=None, bright=0.1, sf=None):
        self.data = None
        if nrandom is None:
            nrandom = len(pix) // 3
        super().__init__(pix, dur=dur, nrandom=nrandom, bright=bright)

    def chkBday(dt):
        rv = False
        for d in Birthday.bdays:
            if d == dt[1:3]:  # dt is tuple, not list
                return True
        return rv

    def chkDate(self, dt=None, run=False, bright=None):
        if bright is None:
            bright = self.bright
        if dt is None:
            dt = rjslocaltime()
        self.isHoliday = (dt[1:3] == (12, 31)) or Birthday.chkBday(dt)
        if self.isHoliday and run:
            self.run(bright=bright)
        return self.isHoliday

    def run(self, *, sf=None, choice=None, bright=None):
        logger.warning(f"start birthday {self.dur}")
        if bright is None:
            bright = self.bright
        runleds.loop_led_time(
            self.pix,
            self.data,
            tdur_secs=self.dur,
            sclr=True,
            nrandom=self.nrandom,
            bright=bright,
        )
