import os, json

SETTINGS_FILE = "settings.json"
DEFAULT_SETTINGS = {
  "language": "en",
  "resolution": [6400, 480],
  "windowType": 0,
  "masterVolume": 100,
  "soundEffectVolume": 100,
  "musicVolume": 100,
  "player_color": [50, 150, 255],
  "block_color": [255, 50, 50]
}

def load_settings():
    if not os.path.exists(SETTINGS_FILE):
        with open(SETTINGS_FILE, "w") as f:
            json.dump(DEFAULT_SETTINGS, f, indent=4)
        return DEFAULT_SETTINGS.copy()
    else:
        print('settings file exists')
        with open(SETTINGS_FILE, "r") as f:
            return json.load(f)

def save_settings(settings_file):
    with open(SETTINGS_FILE, "w") as f:
        json.dump(settings_file, f, indent=4)
