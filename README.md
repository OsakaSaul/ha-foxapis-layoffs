# FoxAPIs Layoff Watch for Home Assistant

A custom integration: watch an employer name and get a date sensor with the newest matching layoff notice. No key, no account.

## Install

FoxAPIs Layoff Watch is in the HACS default store, so no custom repository is needed.

1. Open HACS, search for **FoxAPIs Layoff Watch** and select it. Or open it directly: [![Open in HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=OsakaSaul&repository=ha-foxapis-layoffs&category=integration)
2. Press Download, then restart Home Assistant.
3. Settings > Devices & services > Add integration > FoxAPIs Layoff Watch, type the employer name.

### If it does not show in the search (older HACS)

HACS > menu > Custom repositories > add `https://github.com/OsakaSaul/ha-foxapis-layoffs`, type Integration, then continue from step 2.

## What the sensor shows

State: the newest notice date among the matches returned. Attributes: the matches with their dates and links, whether more matches exist, and the free lookups left today. If more matches exist, the state is the newest of those returned, which may not be the newest of all.

## Limits

Each company uses one free lookup a day, and one at each restart. The free lookups have a small daily limit per address, so watch only a few companies. When the limit is reached the sensor is unavailable: that is not "no notices". Similar names may be different organizations. State layoff notices cover some US states, not all. No match means no record we hold matched, not that nothing happened.

The company name you type is sent to foxapis.com. More: https://foxapis.com/free/

FoxAPIs proprietary research. Not intended to be the sole basis for hiring, credit or tenancy decisions.

---

Part of the Fox family, made by one developer: [FoxAPIs](https://foxapis.com), [FoxPlug](https://foxplug.com), [GetFoxChat](https://getfoxchat.com) and [MentionFox](https://mentionfox.com). Every product is listed at https://github.com/OsakaSaul/OsakaSaul .
