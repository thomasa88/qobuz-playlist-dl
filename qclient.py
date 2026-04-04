import logging
from qobuz_dl.core import QobuzDL
import json
import os

import config
import qopy

os.makedirs("output", exist_ok=True)

print(f"E-mail: {config.email}")

qobuz = QobuzDL()
# Get app_id and secrets
qobuz.get_tokens()

client = qopy.Client(config.email, config.token,
                      qobuz.app_id, qobuz.secrets)
data = client.get_user_playlists(500)

count = data["playlists"]["total"]
playlists = data["playlists"]["items"]

print("Total count:", count)
print("Playlists ids fetched:", len(playlists))

with open("output/playlists.json", "w") as output:
    playlists_output = []
    for num, playlist in enumerate(playlists, start=1):
        print(f"Fetching {playlist["name"]} ({num}/{count})")
        playlist_pages = client.get_plist_meta(playlist["id"])
        # TODO: Merge paged request so that they don't appear as multiple playlists
        for page_num, page in enumerate(playlist_pages, start=1):
            print(f"Fetched playlist page {page_num}")
            playlists_output.append(page)

    json.dump(playlists_output, output, indent=4)
