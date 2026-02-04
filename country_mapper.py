
COUNTRY_MAP = {
    "de": "de", "deutschland": "de", "germany": "de", "german": "de",
    "fr": "fr", "frankreich": "fr", "france": "fr", "french": "fr",
    "es": "es", "spanien": "es", "spain": "es", "spanish": "es",
    "it": "it", "italien": "it", "italy": "it", "italian": "it",
    "gb": "gb", "uk": "gb", "england": "gb", "britain": "gb", "british": "gb", "englisch": "gb",
    "ch": "ch", "schweiz": "ch", "switzerland": "ch", "swiss": "ch",
    "nl": "nl", "niederlande": "nl", "netherlands": "nl", "dutch": "nl",
    "be": "be", "belgien": "be", "belgium": "be", "belgian": "be",
    "at": "at", "österreich": "at", "austria": "at", "austrian": "at",
    "se": "se", "schweden": "se", "sweden": "se", "swedish": "se",
    "no": "no", "norwegen": "no", "norway": "no", "norwegian": "no",
    "dk": "dk", "dänemark": "dk", "denmark": "dk", "danish": "dk",
    "fi": "fi", "finnland": "fi", "finland": "fi", "finnish": "fi",
    "pl": "pl", "polen": "pl", "poland": "pl", "polish": "pl",
    "cz": "cz", "tschechien": "cz", "czech": "cz", "czechia": "cz",
    "hu": "hu", "ungarn": "hu", "hungary": "hu", "hungarian": "hu",
    "ru": "ru", "russland": "ru", "russia": "ru", "russian": "ru",
    
    "us": "us", "usa": "us", "america": "us", "american": "us", "united states": "us",
    "ca": "ca", "canada": "ca", "canadian": "ca",
    "au": "au", "australien": "au", "australia": "au", "australian": "au",
    "nz": "nz", "neuseeland": "nz", "new zealand": "nz", "kiwi": "nz",
    "br": "br", "brasilien": "br", "brazil": "br", "brazilian": "br",
    "cn": "cn", "china": "cn", "chinese": "cn",
    "jp": "jp", "japan": "jp", "japanese": "jp",
    "in": "in", "india": "in", "indian": "in",
    "za": "za", "südafrika": "za", "south africa": "za", "south african": "za",
    "mx": "mx", "mexiko": "mx", "mexico": "mx", "mexican": "mx",
}

def normalize_country(input_str: str) -> str:
    """
    Wandelt flexible Eingaben in den RandomUser-API-Code um.
    Wenn nicht gefunden, default = 'us'.
    """
    if not input_str:
        return "us"

    key = input_str.strip().lower()
    return COUNTRY_MAP.get(key, "us")
