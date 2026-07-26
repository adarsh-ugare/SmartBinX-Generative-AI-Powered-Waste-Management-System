# ifixit_scraper.py
"""
Bridge scraper wrapper for SmartBinX database.
Imports lookup_live from scraper_online.py and exposes lookup_ifixit_and_cache.
"""

from scraper_online import lookup_live

def lookup_ifixit_and_cache(model_name: str):
    """
    Looks up a model's material composition from iFixit and caches it in SQLite DB.
    Returns: dict with details if successful, or None if failed/error occurs.
    """
    if not model_name or not model_name.strip():
        return None
    
    try:
        res = lookup_live(model_name.strip(), do_cache=True)
        if isinstance(res, dict) and "error" not in res:
            # If the source is 'template' (i.e. not an authoritative iFixit page fetch),
            # return None so that bulk_populate falls back and inserts it.
            if res.get("source") == "template":
                return None
            return res
    except Exception as e:
        print(f"Error in lookup_ifixit_and_cache for '{model_name}': {e}")
    
    return None
